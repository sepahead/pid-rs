"""Check retained projections, with distinct options for new compilation and formal replay."""
from __future__ import annotations

import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
DATA=ROOT/"results"
PIN="0046f1cfdd0dde333fa617c1bb7ffcfe625ca0abfc3f373804c9bccb5da5e225"
EXTERNAL=("../symmetric-response/figures/draw.py","../wrist-command/nest310-macos-arm64.txt",
          "../wrist-command/nest311-macos-arm64.txt")


def need(ok,message):
    if not ok:
        raise ValueError(message)


def paths():
    return {f.relative_to(ROOT).as_posix() for f in ROOT.rglob("*")
            if f.is_file() and f.suffix in {".json",".xz",".lean",".py",".txt",".smt2",".svg"}
            and f!=ROOT/"check.py"}|{"PLAN.md",*EXTERNAL}


def roster(root=ROOT):
    raw=(root/"files.sha256").read_bytes()
    need(sha256(raw).hexdigest()==PIN,"input register")
    seen=set()
    for line in raw.decode("ascii").splitlines():
        digest,name=line.split("  ")
        need(name not in seen and re.fullmatch("[0-9a-f]{64}",digest),"entry")
        path=root/name
        expected=path if name not in EXTERNAL else root.parent/name[3:]
        need(path.resolve(strict=True)==expected and path.is_file(),"source location")
        need(sha256(path.read_bytes()).hexdigest()==digest,"changed "+name)
        seen.add(name)
    need(seen==paths(),"roster")
    return seen


def controls():
    raw=(ROOT/"files.sha256").read_bytes()
    with tempfile.TemporaryDirectory() as work:
        root=Path(work).resolve()/"study"
        root.mkdir()
        (root/"files.sha256").write_bytes(raw)
        for name in paths():
            path=root/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes((ROOT/name).read_bytes())
        need(roster(root=root)==paths(),"test copy")
        for name in sorted(paths()):
            path=root/name
            body=path.read_bytes()
            path.write_bytes(body+b" ")
            need(path.read_bytes()==body+b" ","mutation")
            try:
                roster(root=root)
            except ValueError as ex:
                need(str(ex)=="changed "+name,"mutation rejection")
            else:
                raise ValueError("accepted change "+name)
            path.write_bytes(body)
        need(roster(root=root)==paths(),"restored inputs")


def call(script,*args):
    flag="-OIBS" if sys.flags.optimize else "-IBS"
    done=subprocess.run([sys.executable,flag,ROOT/script,*args],cwd=ROOT,capture_output=True,timeout=900)
    need(done.returncode==0 and not done.stderr, f"{script} {done.returncode} {done.stderr[-400:]!r}")
    return done.stdout.decode().splitlines()


def run(args):
    import comparison
    import compiled
    import derive
    import limits
    import model as m
    import projection
    import recording as r
    import timing
    opt,_=derive.reinforce.pins()
    data=projection.read_public(DATA)
    train=data["training"]
    test=data["evaluation"]
    receipts=r.read(DATA/"recordings.json")
    projection.verify(receipts,data)
    need(projection.controls(receipts,data)==24,"record controls")
    repeated=r.read(DATA/"replication.json")
    need(len(comparison.verify(repeated))==5760 and comparison.controls(repeated)==14,"replication comparison")
    ranks=r.read(DATA/"ranks.json")
    need(m.digest(DATA/"ranks.json")==opt["ranks_sha256"],"training objectives")
    claims=r.read(DATA/"metrics.json")
    for tag,version in projection.VERSIONS.items():
        fit=r.read(DATA/("frozen"+tag+".json"))
        need(r.identity(fit)==opt["frozen_sha256"][version],"selected policy")
        result=derive.compute(train,test,fit,ranks,version)
        r.same(result,claims,"computed outcomes")
        adverse=derive.controls(train,test,fit,ranks,result)
        r.same(adverse,r.read(DATA/"adverse.json"),"negative evidence")
        print(version,"training, test and adverse controls reproduced from the shared observations.",flush=True)
    need(timing.controls()=="99d8fb99db42b0800050db17049d7302f01a5d12c7fa602c43baa0be2b50132b","time windows")
    limits.check()
    cases=compiled.study_cases(ranks,claims)
    path=DATA/"components.txt"
    output=path.read_bytes()
    print("236 retained Rust results, discrepancies",compiled.validate(cases,output))
    need(len(compiled.controls(cases,output))==3,"Rust display tests")
    if args.compiled:
        compiled.run(args.compiled,{"both targets":(cases,path)})
        print("Fresh compilation and execution matched.")
    else:
        print("No new compilation or Rust execution.")
    mode=["--execute",*args.formal] if args.formal else ["--read-only"]
    for script,expected in [("formal.py","Six named terms, eight pairs"),
                            ("loss/replay.py","Four terms, seven pairs"),
                            ("mix/replay.py","Eleven terms, eleven pairs")]:
        lines=call(script,*mode)
        need(lines[-1].startswith(expected if args.formal else "Only records and "),"proof route")
        if args.formal:
            for tag in ("terms 0","Bad 1","fresh 0","Z3 0","cvc5 0","Z3 one","cvc5 one"):
                need(sum(line.startswith(tag+" ") for line in lines)==1,"formal step "+tag)
        print(script,lines[-1])
    units=call("mix/units.py")
    need(units==["Totals choose A. Equal weights on means choose L. Two altered comparisons rejected."],
         "cost aggregation")
    print(units[0])
    drawings=call("figures/draw.py")
    need(len(drawings)==7 and set(drawings)=={p.stem+" "+m.digest(p) for p in (ROOT/"figures").glob("*.svg")},
         "drawing register")
    print("Seven figures reproduced. No fresh simulation or raw transcript replay.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compiled",type=Path,metavar="PID_RS_ARCHIVE")
    parser.add_argument("--formal",nargs=3,type=Path,metavar=("LEAN_BIN","Z3","CVC5"))
    option=parser.parse_args()
    need(sys.implementation.name=="cpython" and sys.version_info[:3]==(3,11,15) and
         sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode,"use CPython 3.11.15 -IBS")
    initial=roster()
    controls()
    sys.path.insert(0,str(ROOT))
    run(option)
    need(roster()==initial,"final inputs")
    print(len(initial),"reviewed inputs and individual mutation tests.")
