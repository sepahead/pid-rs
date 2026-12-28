"""Adverse abstract tables and checks on disposable copies of local recordings."""
from __future__ import annotations

import argparse
from copy import deepcopy
from fractions import Fraction
from pathlib import Path
import shutil
import sys
import tempfile
import time
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit
import controller
import host
import model as m
import recording
import train


def reject(msg, fn):
    try:
        fn()
    except ValueError as exc:
        m.need(str(exc) == msg, f"unexpected error {exc!r}, expected {msg}")
        return msg
    raise ValueError(f"accepted a changed input: {msg}")


def examples():
    # The first feature has two possible signs. The second feature is always zero.
    results = []
    for a,b,c,d,expected in ((2,1,1,2,(3,3,2,3)),(2,1,2,5,(4,4,3,5))):
        points = [(counts,y) for counts,labels in
                  (((0,1,0,0,0,0,0,0),(a,b)), ((1,0,0,0,0,0,0,0),(c,d)))
                  for y,n in zip((-1,1),labels,strict=True) for _ in range(n)]
        best,report = train.fit_samples(points)
        ranks = audit.audit_fit(points,best,report)
        i,j = (best[k]["setting"] for k in ("bound","error"))
        rows = report["rows"]
        m.need(i==0 and j==8 and len(set(ranks))==2, "constant and split")
        m.need((rows[i]["errors"],rows[i]["bound"],rows[j]["errors"],rows[j]["bound"]) == expected,
               "constructed reversal")
        first,second = ((64,Fraction(6400,729)**2) if c==1 else
                        (Fraction(9765625,11664),Fraction(2621440000,2470629)))
        m.need(ranks[i][0] == first < second == ranks[j][0], "constructed products")
        results.append(dict(cells=[[a,b],[c,d]],constant=str(first),split=str(second),scores=expected))
    first = [[3,0,0],[0,0,0],[0,0,3]]
    second = first[::-1]
    (x,old),(y,new) = [train.objectives(tab,0) for tab in (first,second)]
    m.need(x[0]==y[0]==1 and old["permutations"]==[0] and new["costs"][0]==6 and new["errors"]==0,
           "changed names")
    results.append(dict(training=first,evaluation=second,fixed=6,best=0))
    return results


def error_on_exit():
    class Cleanup:
        def __exit__(self, *args):
            raise RuntimeError("deliberate close failure")

    class Brain:
        def step(self, current):
            m.need(tuple(item[1] for item in current) == (600.,)*4+(1000.,)*4,"stub currents")
            return SimpleNamespace(executed_start_us=5980000,executed_end_us=6000000,
                completed_start_us=5979000,completed_end_us=5999000,status="complete",
                readings=[SimpleNamespace(count=1) for _ in range(8)])

        def finish(self):
            return SimpleNamespace(steps=300,executed_end_us=6000000,
                                   completed_end_us=5999000,unread_tail_us=1000)

    spec = dict(method="teacher",steps=300,condition="clean")
    stub = SimpleNamespace(Current=lambda name,drive: (name,drive))
    body = dict(tick_index=300, estimate_available=[True], position_m=[0.], velocity_mps=[0.],
                source_state_digest="0"*64, drone_ids=["alpha"])
    with tempfile.TemporaryDirectory() as work:
        loop = controller.Loop(SimpleNamespace(check_step=lambda *_:None),stub,Path(work),spec,None)
        loop.prepared,loop.session,loop.context = True,Brain(),Cleanup()
        loop.last = loop.rule.steps = 299
        loop.start = time.monotonic()
        try:
            loop.execute(SimpleNamespace(op="step",body=body))
        except RuntimeError as err:
            m.need(str(err)=="deliberate close failure" and loop.failed and not loop.finished
                   and loop.last==299 and loop.rule.steps==300 and not list(Path(work).iterdir()),
                   "unexpected cleanup failure")
            return str(err)
    raise ValueError("returned a final proposal without a clean exit")


def altered(raw, p):
    root,other = raw/"000",raw/"001"
    api = recording.roster(p)
    def inspect(r):
        return recording.inspect(r,p,api,-6,-1)
    original,receipt = inspect(root)
    results = []
    with tempfile.TemporaryDirectory() as work:
        local = Path(work).resolve()/"000"
        shutil.copytree(root,local)
        config = recording.read(local/"config.json")
        config["controllers"][0]["command"][-1] = str(local)
        (local/"config.json").write_text(m.pack(config)+"\n")
        def compare():
            audit.equal(inspect(local),(original,receipt),"unchanged record")
        compare()
        tests = [
            ("neural.ncpt",None,"missing neural.ncpt"),
            ("neural.ncpt",other/"neural.ncpt","neural session binding"),
            ("run/controller-0.ncpt",other/"run/controller-0.ncpt","neural session binding"),
            ("run/world-0.ncpt",other/"run/world-0.ncpt","initial conditions"),
            ("closed.json",None,"missing closed.json"),
            ("terminal.json",None,"missing terminal.json"),
        ]
        for name, alt, msg in tests:
            path = local/name
            path.unlink()
            if alt:
                shutil.copyfile(alt,path)
                m.need((root/name).read_bytes() != path.read_bytes(),"unchanged replacement")
            else:
                m.need(not path.exists(),"record not removed")
            results.append([name,reject(msg, lambda:inspect(local))])
            shutil.copyfile(root/name,path)
        for name, index, value, msg in (
            ("terminal.json",["returncode"],1,"neural exit"),
            ("direct.json",["counts",1,2],-1,"direct spike counts"),
            ("direct.json",["pending",0],-1,"pending by step"),
            ("drive.json",["currents",0,3],-1.,"replay inputs"),
            ("run/summary.json",["exchanges"],1,"loop summaries"),
            ("verified.json",["proposals"],299,"verification report"),
            ("summary-exit.json",[],1,"external exit"),
        ):
            target = local/name
            contents = recording.read(target)
            elem = contents
            for key in index[:-1]:
                elem = elem[key]
            if index:
                elem[index[-1]]=value
            else:
                contents = value
            target.write_text(m.pack(contents)+"\n")
            audit.equal(recording.read(target),contents,"mutation read back")
            m.need(target.read_bytes()!=(root/name).read_bytes(),"unchanged mutation")
            results.append([name,reject(msg,lambda:inspect(local))])
            shutil.copyfile(root/name,target)
        lines = (root/"run/trajectory.jsonl").read_bytes().splitlines(keepends=True)
        for changed,msg in ((lines[:-1],"trajectory length"),
                            ([lines[1],lines[0],*lines[2:]],"logged trajectory")):
            path=local/"run/trajectory.jsonl"
            path.write_bytes(b"".join(changed))
            m.need(path.read_bytes()==b"".join(changed) and changed!=lines,"trajectory readback")
            results.append(["trajectory",reject(msg,lambda:inspect(local))])
            shutil.copyfile(root/"run/trajectory.jsonl",path)
        compare()
        for index,value,msg in ((0,1.0,"exact initialization"),(2,1,"fusion history"),
                                (5,0.5,"decision rule"),(6,-6.,"recorded physics")):
            changed=deepcopy(original)
            changed["rows"][0][index]=value
            results.append([index,reject(msg,lambda:audit.check_run(changed,"teacher","clean",(-6,-1),None))])
        audit.check_run(original,"teacher","clean",(-6,-1),None)
    m.need(len(results)==19,"adverse count")
    return results


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    host.options(parser)
    parser.add_argument("training",type=Path)
    opt=parser.parse_args()
    settings=host.paths(opt)
    print(m.pack(dict(version=settings.version,tests=altered(opt.training,settings),
                      cleanup=error_on_exit(),examples=examples())))
