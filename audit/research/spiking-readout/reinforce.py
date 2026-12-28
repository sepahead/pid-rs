"""Supplementary checks, after collection. This does not rescore an earlier attempt."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from pathlib import Path
import signal
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import collect
import filter_check
import host
import model as m
import recording as r

REVIEW = "62beff191b6065ff9bcc2ac714a885cc9c6b1fa0c18384f95dcdb86e6cfeffa5"


def pins():
    m.need(m.digest(m.HERE/"supplement.json")==REVIEW,"supplement")
    rules = r.read(m.HERE/"supplement.json")
    m.need(m.digest(m.HERE/"evaluation.json")==rules["evaluation"],"evaluation")
    pre = r.read(m.HERE/"evaluation.json")
    m.need(pre["revision"]==rules["revision"]==m.REVISION,"study revision")
    source = collect.programs()
    rows = "".join(f"{h}  {name}\n" for name,h in sorted(source.items(),key=lambda x:(
        0 if x[0].endswith(".py") else 1 if x[0].endswith(".json") else 2,x[0])))
    m.need(hashlib.sha256(rows.encode("ascii")).hexdigest()==pre["source_list_sha256"],"study inputs")
    return pre, rules


def verify_runs(base, p, api, dest, mode, name, seen, original):
    report = r.read(base/"complete.json")
    inputs = r.read(base/"inputs.json")
    episodes = collect.decompress(base/"records.jsonl.xz")
    recs = r.read(base/"receipts.json")
    n = 12 if name == "training" else 468
    expected = dict(episodes=n,version=p.version,dataset=m.digest(base/"records.jsonl.xz"),
                    frozen=m.digest(original/"frozen.json"),receipts=m.digest(base/"receipts.json"),
                    inputs=m.digest(base/"inputs.json"),raw_bytes=report["raw_bytes"])
    r.same(report,expected,"phase commitment")
    r.same(inputs["programs"],collect.programs(),"launch sources")
    r.same(inputs["agenda"],collect.plan(p.version,name=="evaluation"),"agenda")
    m.need(len(episodes)==len(recs)==n and inputs["version"]==p.version and
           {b.name for b in base.iterdir() if b.is_dir()}=={f"{i:03d}" for i in range(n)}, "roster")
    paths = ("run/world-0.ncpt","run/controller-0.ncpt","neural.ncpt")
    tests = []
    maxima = {}
    totals = Counter()
    stream = []
    phase = dest/name
    if mode=="fresh":
        phase.mkdir()
    for i,(entry,rec,setup) in enumerate(zip(episodes,recs,inputs["agenda"],strict=True)):
        signal.alarm(180)
        try:
            r.same([entry[k] for k in ("method","condition","x","v")],setup,"entry identity")
            original_run = base/f"{i:03d}"
            one = phase/f"{i:03d}"
            r.same(r.read(original_run/"verified-input.json"),rec,"original receipt")
            r.same([m.digest(original_run/f) for f in paths],rec["sha256"],"recording bytes")
            m.need(r.identity(entry)==rec["result"] and rec["requests"]==[304,303,304]
                   and len(set(rec["sessions"]))==3 and not seen.intersection(rec["sessions"]),
                   "identity and counts")
            seen.update(rec["sessions"])
            body = r.session(api[0],original_run/paths[0],api[1],"crebain.body",300)
            m.need(body.name==rec["sessions"][0],"body binding")
            samples = [body.pair(t+1)[1]["innovations"]["entities"][0]["evidence"].get("sample")
                       for t in range(301)]
            stats = filter_check.verify(entry,samples)
            for k,v in stats.items():
                maxima[k] = max(v,maxima.get(k,0.))
            if i==0 or (name=="evaluation" and i in (156,312)):
                tests.append(filter_check.controls(entry,samples))
            drive = dict(version=p.version,currents=[
                r.policy_drive(t,row,entry["condition"]) for t,row in enumerate(entry["rows"])])
            r.same(r.read(original_run/"drive.json"),drive,"recorded inputs")
            if mode=="fresh":
                one.mkdir()
                (one/"home").mkdir()
                m.save(one/"drive.json",drive)
                host.run([p.runtime,"-IB",m.HERE/"direct.py",one/"drive.json"],p,one,"direct",180)
            r.same(r.read(one/"drive.json"),drive,"fresh direct inputs")
            r.same(r.read(one/"direct-exit.json"),0,"fresh exit")
            replay = r.read(one/"direct.json")
            r.same(replay,r.read(original_run/"direct.json"),"direct events and counts")
            rows = entry["rows"]
            r.same(replay,dict(counts=[e[3] for e in rows],pending=[e[4] for e in rows],
                   received=sum(sum(e[3]) for e in rows)+rows[-1][4],events_sha256=entry["events_sha256"]),
                   "retained event digest")
            totals.update(episodes=1,frames=len(samples),innovations=sum(v is not None for v in samples),
                          received=replay["received"],unread_records=rows[-1][4],
                          requests=sum(rec["requests"]))
            stream.append([rec["sha256"],entry["events_sha256"],r.identity(entry)])
        finally:
            signal.alarm(0)
        if (i+1)%12==0:
            print(name,p.version,i+1,n,flush=True)
    return dict(maxima=maxima,tests=tests,totals=totals,phase=report,stream=r.identity(stream))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    host.options(parser)
    parser.add_argument("training",type=Path)
    parser.add_argument("evaluation",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("mode",choices=("fresh","review"))
    parser.add_argument("--original",action="store_true",help="also require the original local launch paths and session receipts")
    opt=parser.parse_args()
    p=host.paths(opt)
    pre, rules = pins()
    api=r.roster(p)
    train=opt.training.resolve()
    test=opt.evaluation.resolve()
    dest=opt.output.resolve()
    if opt.original:
        original=rules["initial_commitments"][p.version]
        m.need(m.digest(train/"inputs.json")==original["training_inputs"] and
               m.digest(train/"receipts.json")==original["training_receipts"],"original training receipts")
    m.need(m.digest(train/"records.jsonl.xz")==pre["training_records_sha256"] and
           m.digest(train/"frozen.json")==pre["frozen_sha256"][p.version] and
           m.digest(train/"ranks.json")==pre["ranks_sha256"],"training outcomes")
    if opt.mode=="fresh":
        dest.mkdir(exist_ok=False,parents=True)
    signal.signal(signal.SIGALRM,collect.timed_out)
    seen=set()
    report={k:verify_runs(base,p,api,dest,opt.mode,k,seen,train)
            for k,base in (("training",train),("evaluation",test))}
    m.need(len(seen)==1440,"all sessions")
    if opt.mode=="fresh":
        m.save(dest/"reinforced.json",report)
    r.same(r.read(dest/"reinforced.json"),report,"supplement report")
    print(m.pack(report),flush=True)


if __name__=="__main__":
    main()
