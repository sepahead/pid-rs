"""Separate, fixed second build. Never use these executables to certify the original run."""
from __future__ import annotations

import argparse
from pathlib import Path
import signal
import subprocess
import sys
import tempfile

sys.path.insert(0,str(Path(__file__).resolve().parent))
import build
import challenge
import collect
import derive
import host
import model as m
import projection
import recording as rec
import reinforce

PROFILE="6fbbc83e0aef1da9bbf5a3f36d867f852641d0c7c3996acb3d5aa1bff517d350"
DATA=m.HERE/"results"


def credential():
    f=m.HERE/"build.json"
    m.need(m.digest(f)==PROFILE,"second build")
    obj=rec.read(f)
    m.need(obj["protocol"]==build.PLAN and obj["lock"]==build.LOCK and obj["workspace"]==build.WORKSPACE,
           "build protocol")
    return obj


def measured(programs):
    m.need(programs==credential()["programs"],"different replication programs")


def paths(opt):
    root,archives,sdk=(p.resolve(strict=True) for p in (opt.build,opt.archives,opt.sdk))
    build.export(archives,root)
    build.workspace(root/"crebain",root/"build-copy",False)
    rec.same(rec.read(root/"build.json"),credential(),"second compiler and programs")
    main=root/"target"/"release"
    paths=[main/name for name in build.APPS]
    m.need(all(p.is_file() and p.resolve()==p for p in paths),"actual executables")
    measured({p.name:m.digest(p) for p in paths})
    m.need(opt.runtime.is_file() and not opt.runtime.is_dir(),"runtime executable")
    commit=m.design()[0]["sources"]["ncp"]
    m.need(subprocess.check_output(["git","-C",sdk,"rev-parse","HEAD"],timeout=30).decode().strip()==commit and
           not subprocess.check_output(["git","-C",sdk,"status","--porcelain"],timeout=30),"SDK checkout")
    for f in (root/"sdk").rglob("*"):
        if f.is_file():
            g=sdk/f.relative_to(root/"sdk")
            m.need(g.resolve()==g and f.read_bytes()==g.read_bytes(),"SDK content")
    return host.Paths(opt.runtime.absolute(),opt.version,*paths,root/"crebain",root/"engram",sdk)


def challenge_build(p):
    original=m.design()[1]
    old=dict(zip(build.APPS,(original["host_sha256"],original["body_sha256"]),strict=True))
    challenge.reject("different replication programs",lambda:measured(old))
    other=argparse.Namespace(runtime=p.runtime,version=p.version,bin=p.loop.parent,
                             crebain=p.crebain,engram=p.engram,sdk=p.sdk)
    challenge.reject("different compiled programs",lambda:host.paths(other))
    new=dict(credential()["programs"])
    for key in build.APPS:
        different=dict(new)
        different[key]=old[key]
        challenge.reject("different replication programs",lambda:measured(different))
    with tempfile.TemporaryDirectory() as work:
        changed=Path(work)/"changed"
        changed.mkdir()
        (changed/"crebain.tar").write_bytes(b"one changed input")
        challenge.reject("changed crebain.tar",lambda:build.export(changed,Path(work)))
    print("Both identities reject the other build. Mixed binaries and a changed archive rejected.")


def packet(p):
    expected=rec.read(DATA/"recordings.json")[p.version]
    return dict(design=m.REVISION,protocol=build.PLAN,profile=PROFILE,launcher=m.digest(m.HERE/"replicate.py"),
                package=m.digest(m.HERE/"build.py"),version=p.version,
                runtime=m.digest(p.runtime),programs=collect.programs(),reference=rec.identity(expected))


def run(opt):
    p=paths(opt)
    root=opt.output.resolve()
    run_id=packet(p)
    mode=opt.phase
    diag=root/"diagnostic"
    train=root/"training"
    test=root/"evaluation"
    repeat=root/"direct"
    version=p.version
    if mode=="diagnose":
        root.mkdir()
        challenge_build(p)
        m.save(root/"attempt.json",run_id)
        host.episode(p,diag,"teacher",None,"clean",.25,0.,diagnostic=True)
    rec.same(rec.read(root/"attempt.json"),run_id,"replication identity")
    pre,_=reinforce.pins()
    tag=next(k for k,v in projection.VERSIONS.items() if v==version)
    evidence=rec.read(DATA/"recordings.json")[version]
    api=rec.roster(p)
    if mode in ("diagnose","recheck"):
        data,summary=rec.inspect(diag,p,api,.25,0.,diagnostic=True,fresh=mode=="diagnose")
        m.need(len(data["rows"])==1 and summary["requests"]==[5,4,5],"diagnostic")
        if mode=="diagnose":
            m.save(root/"diagnostic.json",summary)
        rec.same(rec.read(root/"diagnostic.json"),summary,"diagnostic receipts")
    else:
        rec.same(rec.read(root/"diagnostic.json")["requests"],[5,4,5],"diagnostic first")
        if mode in ("train","inspect"):
            collect.phase(p,train,None,None,review=mode=="inspect")
        for actual,known in (("records.jsonl.xz","training.jsonl.xz"),("frozen.json","frozen"+tag+".json"),
                             ("ranks.json","ranks.json")):
            m.need((train/actual).read_bytes()==(DATA/known).read_bytes(),"replicated "+known)
        if mode in ("train","inspect"):
            checks=dict(version=p.version,tests=challenge.altered(train,p),
                        cleanup=challenge.error_on_exit(),examples=challenge.examples())
            rec.same(checks,evidence["checks"],"replication adverse cases")
            if mode=="train":
                m.save(root/"tests.json",checks)
            rec.same(rec.read(root/"tests.json"),checks,"saved controls")
        else:
            rec.same(rec.read(root/"tests.json"),evidence["checks"],"training controls")
            if mode in ("evaluate","review"):
                collect.phase(p,test,train,pre["frozen_sha256"][version],review=mode=="review")
            m.need((test/"records.jsonl.xz").read_bytes()==(DATA/"evaluation.jsonl.xz").read_bytes(),
                   "replicated evaluation")
            if mode in ("direct","verify"):
                if mode=="direct":
                    repeat.mkdir()
                derive.check_pins(train,test,version)
                signal.signal(signal.SIGALRM,collect.timed_out)
                seen=set()
                reports={}
                for phase,base in (("training",train),("evaluation",test)):
                    report=reinforce.verify_runs(base,p,api,repeat,"fresh" if mode=="direct" else "review",
                                                 phase,seen,train)
                    known=evidence[phase]["summary"]
                    for key in ("tests","totals","maxima"):
                        rec.same(report[key],known[key],"replicated "+key)
                    for key in ("dataset","episodes","version","frozen"):
                        rec.same(report["phase"][key],known["phase"][key],"replicated "+key)
                    reports[phase]=dict(summary=report,inputs=rec.read(base/"inputs.json"),
                                        receipts=rec.read(base/"receipts.json"))
                m.need(len(seen)==1440,"all sessions")
                if mode=="direct":
                    m.save(root/"receipts.json",reports)
                rec.same(rec.read(root/"receipts.json"),reports,"replication receipts")
    m.need(paths(opt)==p and packet(p)==run_id, "final inputs")
    print(version,mode,"complete")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version",choices=m.ENGINES,required=True)
    for k in ("runtime","archives","build","sdk","output"):
        parser.add_argument("--"+k,required=True,type=Path)
    parser.add_argument("phase",choices=["diagnose","recheck","train","inspect","evaluate","review","direct","verify"])
    run(parser.parse_args())
