"""Cross-check a separate source repetition with its own inputs and all original results."""
from __future__ import annotations

import argparse
from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import build
import challenge
import collect
import model as m
import projection
import receipt_checks as guard
import recording as r
import replicate

BASE=m.HERE/"results"


def validate(entry,version,original,seen):
    programs=replicate.credential()["programs"]
    m.need(set(entry)=={"attempt","tests","record"} and
           set(entry["record"])==set(projection.PHASES),"repetition fields")
    src=entry["attempt"]
    m.need(src["runtime"]==guard.RUNTIMES[version] and
           all(original[ph]["inputs"]["runtime_sha256"]==src["runtime"] for ph in projection.PHASES),
           "interpreter identity")
    required=dict(design=m.REVISION,protocol=build.PLAN,profile=replicate.PROFILE,
                  launcher=m.digest(m.HERE/"replicate.py"),package=m.digest(m.HERE/"build.py"),
                  version=version,runtime=src["runtime"],programs=collect.programs(),reference=r.identity(original))
    r.same(src,required,"repetition launcher")
    r.same(entry["tests"],original["checks"],"same adverse outcomes")
    for phase in projection.PHASES:
        ref=original[phase]
        new=entry["record"][phase]
        guard.check_phase(new,phase=="evaluation")
        expected=dict(ref["inputs"],host=programs[build.APPS[0]],body=programs[build.APPS[1]],
                      runtime_sha256=src["runtime"])
        r.same(new["inputs"],expected,"repetition inputs")
        m.need(expected["host"]!=ref["inputs"]["host"] and expected["body"]!=ref["inputs"]["body"],
               "distinct source repetition")
        digests=new["receipts"]
        stream=[]
        for data,prior,row in zip(digests,ref["receipts"],collect.decompress(BASE/(phase+".jsonl.xz")),strict=True):
            m.need(data["result"]==prior["result"]==r.identity(row),"paired episode")
            seen.add(data)
            stream.append([data["sha256"],row["events_sha256"],r.identity(row)])
        actual=new["summary"]
        n=actual["phase"]["raw_bytes"]
        reported=dict(ref["summary"]["phase"],raw_bytes=n,receipts=r.identity(digests),inputs=r.identity(expected))
        r.same(actual,dict(ref["summary"],phase=reported,stream=r.identity(stream)),"paired totals")


def verify(repeated):
    original=r.read(BASE/"recordings.json")
    m.need(set(repeated)==set(original)==set(projection.VERSIONS.values()),"both runtimes")
    seen=projection.verify(original,projection.read_public(BASE))
    for version,entry in repeated.items():
        validate(entry,version,original[version],seen)
    seen.require(5760)
    return seen.sessions


def controls(record):
    version="3.11.0"
    pool=r.read(BASE/"recordings.json")
    original=pool[version]
    ledger=projection.verify(pool,projection.read_public(BASE))
    tests=0

    def reject_entry(entry,why):
        nonlocal tests
        m.need(m.pack(entry)!=m.pack(record[version]),"unchanged challenge")
        challenge.reject(why,lambda:validate(entry,version,original,deepcopy(ledger)))
        tests+=1

    def challenge_one(change,why):
        entry=deepcopy(record[version])
        change(entry["record"]["training"])
        reject_entry(entry,why)
    challenge_one(lambda section:section["inputs"].update(host=original["training"]["inputs"]["host"]),
                  "repetition inputs")
    challenge_one(lambda section:section["receipts"][0].update(result="0"*64),"paired episode")
    challenge_one(lambda section:section["receipts"][1].update(sessions=section["receipts"][0]["sessions"]),
                  "session identity")
    challenge_one(lambda section:section["summary"]["totals"].update(episodes=11),"paired totals")
    challenge_one(lambda section:section.update(extra=True),"phase fields")
    challenge_one(lambda section:section["receipts"][0].update(extra=True),"receipt fields")
    challenge_one(lambda section:section["summary"].update(tests=[{"dummy":7}]),"filter controls")
    entry=deepcopy(record[version])
    entry["tests"]["tests"]=[None]*19
    reject_entry(entry,"same adverse outcomes")
    entry=deepcopy(record[version])
    entry["record"]["extra"]={}
    reject_entry(entry,"repetition fields")
    entry=deepcopy(record[version])
    entry["attempt"]["runtime"]="0"*64
    for part in entry["record"].values():
        part["inputs"]["runtime_sha256"]="0"*64
        part["summary"]["phase"]["inputs"]=r.identity(part["inputs"])
    reject_entry(entry,"interpreter identity")
    rows=collect.decompress(BASE/"training.jsonl.xz")

    def rewrite(key,value,why):
        entry=deepcopy(record[version])
        part=entry["record"]["training"]
        rr=part["receipts"]
        rr[0][key][0]=value
        part["summary"]["phase"]["receipts"]=r.identity(rr)
        part["summary"]["stream"]=r.identity([[item["sha256"],row["events_sha256"],item["result"]]
                                              for item,row in zip(rr,rows,strict=True)])
        reject_entry(entry,why)

    rewrite("sha256","0"*64,"file identity")
    rewrite("sha256",record[version]["record"]["training"]["receipts"][1]["sha256"][2],"repeated file")
    rewrite("sha256",pool["3.10.0"]["evaluation"]["receipts"][-1]["sha256"][2],"repeated file")
    rewrite("sessions",pool["3.10.0"]["evaluation"]["receipts"][-1]["sessions"][2],"session identity")
    m.need(tests==14,"replication rejection count")
    return tests


def read_raw(root):
    cases={}
    for tag,version in projection.VERSIONS.items():
        folder=root/tag
        report=r.read(folder/"receipts.json")
        for phase in projection.PHASES:
            source=folder/phase
            m.need((source/"records.jsonl.xz").read_bytes()==(BASE/(phase+".jsonl.xz")).read_bytes(),
                   "identical observations")
            block=report[phase]
            guard.raw_bytes(source,block["summary"],projection.PHASES[phase][1])
            r.same(block["inputs"],r.read(source/"inputs.json"),"launch inputs")
            r.same(block["summary"]["phase"],r.read(source/"complete.json"),"completed phase")
            r.same(block["receipts"],r.read(source/"receipts.json"),"verified sessions")
            for idx,data in enumerate(block["receipts"]):
                run=source/f"{idx:03d}"
                digests=[m.digest(run/f) for f in ("run/world-0.ncpt","run/controller-0.ncpt","neural.ncpt")]
                r.same(digests,data["sha256"],"session bytes")
                r.same(data,r.read(run/"verified-input.json"),"individual receipt")
                r.same(r.read(run/"direct.json"),r.read(folder/"direct"/phase/run.name/"direct.json"),
                       "direct verification")
        for filename,dest in (("ranks.json","ranks.json"),("frozen.json","frozen"+tag+".json")):
            m.need((folder/"training"/filename).read_bytes()==(BASE/dest).read_bytes(),"identical training")
        for flags in ("-IBS","-OIBS"):
            for name in ("metrics.json","adverse.json"):
                m.need((folder/flags/name).read_bytes()==(BASE/name).read_bytes(),"identical metrics")
        cases[version]=dict(attempt=r.read(folder/"attempt.json"),tests=r.read(folder/"tests.json"),record=report)
    return cases


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw",type=Path)
    parser.add_argument("output",type=Path)
    opt=parser.parse_args()
    bundle=read_raw(opt.raw)
    print(len(verify(bundle)), "original and repeated session identities.",controls(bundle),"altered cases rejected.")
    m.save(opt.output,bundle)
    print(m.digest(opt.output))
