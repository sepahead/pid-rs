"""Preserve original session receipts and compare the two released numerical projections."""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import challenge
import collect
import filter_check
import model as m
import receipt_checks as guard
import recording as rec
import reinforce

VERSIONS = {"311":"3.11.0", "310":"3.10.0"}
PHASES = {"training":("fit1",12), "evaluation":("evaluate1",468)}


def read_public(base):
    return {k:collect.decompress(base/(k+".jsonl.xz")) for k in PHASES}


def plate(version, name, inputs, stats, receipts, data, seen):
    """Match one reduced run set to the retained identities. Raw frames need separate checks."""
    _,rev = m.design()
    pre,extra = reinforce.pins()
    count = PHASES[name][1]
    test = name=="evaluation"
    report = stats["phase"]
    frozen = pre["frozen_sha256"][version]
    expected = dict(programs=collect.programs(), agenda=collect.plan(version,test), version=version,
                    phase=name, fit=frozen if test else None, runtime_sha256=guard.RUNTIMES[version],
                    host=rev["host_sha256"], body=rev["body_sha256"])
    m.need(inputs["runtime_sha256"]==guard.RUNTIMES[version], "runtime identifier")
    rec.same(inputs,expected,"launch record")
    rec.same(report,dict(episodes=count,version=version,dataset=m.digest(m.HERE/"results"/(name+".jsonl.xz")),
                          frozen=frozen,receipts=rec.identity(receipts),inputs=rec.identity(inputs),
                          raw_bytes=report["raw_bytes"]),"receipts and inputs")
    m.need(len(receipts)==len(data)==count and 0<report["raw_bytes"]<40*2**30, "phase sizes")
    if not test:
        original = extra["initial_commitments"][version]
        m.need(report["inputs"]==original["training_inputs"] and
               report["receipts"]==original["training_receipts"] and
               report["dataset"]==pre["training_records_sha256"],"initial receipts")
    totals,stream = Counter(),[]
    for entry,item,setting in zip(data,receipts,inputs["agenda"],strict=True):
        rec.same([entry[k] for k in ("method","condition","x","v")],setting,"planned run")
        seen.add(item)
        m.need(item["result"]==rec.identity(entry),"observations versus receipt")
        rows = entry["rows"]
        totals.update(episodes=1,frames=len(rows)+1,requests=sum(item["requests"]),
                      innovations=sum(v is not None for _,v in filter_check.derive(entry)),
                      received=sum(sum(row[3]) for row in rows)+rows[-1][4],unread_records=rows[-1][4])
        stream.append([item["sha256"],entry["events_sha256"],item["result"]])
    rec.same(dict(totals),stats["totals"],"episode totals")
    m.need(rec.identity(stream)==stats["stream"],"ordered streams")
    # Errors for the raw innovations themselves require the original or regenerated messages.
    m.need(set(stats["maxima"])=={"filter position","filter velocity","innovation","innovation covariance",
                                 "squared normalized innovation"} and
           all(m.finite(v) and 0<=v<=1e-10 for v in stats["maxima"].values()), "error limits")


def verify(bundle, data):
    seen=guard.Ledger()
    m.need(set(bundle)==set(VERSIONS.values()),"runtime roster")
    for version,entry in bundle.items():
        m.need(set(entry)=={"checks","training","evaluation"}, "version record")
        guard.check_examples(entry["checks"],version,challenge.examples())
        for name in PHASES:
            phase=entry[name]
            guard.check_phase(phase, name=="evaluation")
            plate(version,name,phase["inputs"],phase["summary"],phase["receipts"],data[name],seen)
        m.need(entry["training"]["inputs"]["runtime_sha256"]==entry["evaluation"]["inputs"]["runtime_sha256"],
               "runtime executable")
    seen.require(2880)
    return seen


def controls(bundle, data):
    version="3.10.0"
    phase=bundle[version]["evaluation"]
    def test(target,rows,expected):
        seen=guard.Ledger()
        challenge.reject(expected,lambda:plate(version,"evaluation",target["inputs"],target["summary"],
                                               target["receipts"],rows,seen))
    other=deepcopy(phase)
    other["receipts"].pop()
    test(other,data["evaluation"],"receipts and inputs")
    other=deepcopy(phase)
    other["receipts"][0]["sessions"][1]=other["receipts"][0]["sessions"][0]
    other["summary"]["phase"]["receipts"]=rec.identity(other["receipts"])
    test(other,data["evaluation"],"session identity")
    rows=list(data["evaluation"])
    rows[0],rows[1]=rows[1],rows[0]
    test(phase,rows,"planned run")
    for index,key in enumerate(["events_sha256","estimate","pending","last"]):
        rows=list(data["evaluation"])
        rows[0]=deepcopy(rows[0])
        if index==0:
            rows[0][key]="0"*64
        elif index==1:
            rows[0]["rows"][1][0]+=.001
        elif index==2:
            rows[0]["rows"][1][4]+=1
        else:
            rows[0]["final"][1]+=.001
        test(phase,rows,"observations versus receipt")
    changed=deepcopy(bundle)
    changed[version]["checks"]["examples"][1]["scores"][0]+=1
    challenge.reject("adverse examples",lambda:verify(changed,data))
    errors = 8

    def reject_changed(mutate,reason):
        nonlocal errors
        altered=deepcopy(bundle[version])
        mutate(altered)
        m.need(m.pack(altered)!=m.pack(bundle[version]),"unchanged test")
        challenge.reject(reason,lambda:verify({version:altered,"3.11.0":bundle["3.11.0"]},data))
        errors+=1

    reject_changed(lambda e:e["checks"].update(tests=[None]*19),"early outcomes")
    reject_changed(lambda e:e["checks"]["tests"].reverse(),"early outcomes")
    reject_changed(lambda e:e["checks"]["tests"][15].__setitem__(0,False),"early outcomes")
    reject_changed(lambda e:e["checks"].update(extra=True),"early fields")
    reject_changed(lambda e:e["evaluation"].update(extra=True),"phase fields")
    reject_changed(lambda e:e["training"]["summary"].update(extra=True),"summary fields")
    reject_changed(lambda e:e["training"]["summary"]["phase"].update(raw_bytes=True),"recording budget")
    reject_changed(lambda e:e["evaluation"]["summary"].update(
        tests=[{"dummy":k} for k in (7,31,7)]),"filter controls")
    reject_changed(lambda e:e["training"]["summary"]["tests"][0].update(innovation=True),"filter controls")

    def runtime(e):
        v=e["evaluation"]
        v["inputs"]["runtime_sha256"]="f"*64
        v["summary"]["phase"]["inputs"]=rec.identity(v["inputs"])

    reject_changed(runtime,"runtime identifier")

    def receipts(edit,reason):
        def changed(e):
            v=e["evaluation"]
            edit(v["receipts"])
            v["summary"]["phase"]["receipts"]=rec.identity(v["receipts"])
            streams=[[item["sha256"],row["events_sha256"],item["result"]]
                     for item,row in zip(v["receipts"],data["evaluation"],strict=True)]
            v["summary"]["stream"]=rec.identity(streams)
        reject_changed(changed,reason)

    receipts(lambda rr:rr[0]["sha256"].__setitem__(0,"0"*64),"file identity")
    receipts(lambda rr:rr[1]["sha256"].__setitem__(2,rr[0]["sha256"][0]),"repeated file")
    receipts(lambda rr:rr[0]["requests"].__setitem__(1,303.),"request counts")
    receipts(lambda rr:rr[0].update(extra=True),"receipt fields")
    receipts(lambda rr:rr[0]["sessions"].pop(),"recording counts")
    receipts(lambda rr:rr[0]["sessions"].__setitem__(0,"00000000-0000-0000-0000-000000000000"),
             "session identity")
    m.need(errors==24,"record control count")
    return errors


def assemble(root):
    bundle={}
    path=m.HERE/"results"
    for tag,version in VERSIONS.items():
        folder=root/"recheck1"/tag/"confirm"
        summary=rec.read(folder/"reinforced.json")
        entry=dict(checks=rec.read(root/"challenge1"/(tag+"-IBS.json")))
        rec.same(rec.read(root/"challenge1"/(tag+"-OIBS.json")),entry["checks"],"challenge modes")
        for name,(phase,_) in PHASES.items():
            raw=root/phase/tag
            m.need((raw/"records.jsonl.xz").read_bytes()==(path/(name+".jsonl.xz")).read_bytes(), "dataset")
            files=rec.read(raw/"receipts.json")
            guard.raw_bytes(raw,summary[name],PHASES[name][1])
            rec.same(rec.read(raw/"complete.json"),summary[name]["phase"],"completion record")
            for i,item in enumerate(files):
                run=raw/f"{i:03d}"
                digests=[m.digest(run/f) for f in ("run/world-0.ncpt","run/controller-0.ncpt","neural.ncpt")]
                rec.same(digests,item["sha256"],"file content")
                rec.same(rec.read(run/"verified-input.json"),item,"receipt")
                rec.same(rec.read(run/"direct.json"),rec.read(folder/name/run.name/"direct.json"),
                         "two direct replays")
            entry[name]=dict(inputs=rec.read(raw/"inputs.json"),summary=summary[name],receipts=files)
        for actual,public in [("frozen.json","frozen"+tag+".json"),("ranks.json","ranks.json")]:
            m.need((root/"fit1"/tag/actual).read_bytes()==(path/public).read_bytes(),"selection")
        for result in ("metrics.json","adverse.json"):
            for mode in ("-IBS","-OIBS"):
                m.need((root/"scores1"/tag/mode/result).read_bytes()==(path/result).read_bytes(),"derivation")
        m.need((root/"scoredRust1"/tag/"results.txt").read_bytes()==(path/"components.txt").read_bytes(),
               "compiled results")
        bundle[version]=entry
    data=read_public(path)
    verify(bundle,data)
    print("altered inputs",controls(bundle,data))
    return bundle


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw",type=Path)
    parser.add_argument("output",type=Path)
    option=parser.parse_args()
    record=assemble(option.raw)
    m.save(option.output,record)
    print(m.digest(option.output))
