"""Read the same tables with a pinned, independently built pid-core client."""
from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.path.insert(0,str(Path(__file__).resolve().parent))
import challenge
import model as m

DESIGN = "33edcbeceabfc23d9febb72e13756351191a9493c707b21a570a65f42bc12c55"


def derive(cells):
    n = sum(map(sum,cells))
    m.need(n in (3240,3600) and len(cells)==3 and all(len(row)==3 for row in cells),"table dimensions")
    with localcontext() as ctx:
        ctx.prec=52
        means=[Decimal(0)]*4
        for line in cells:
            a = sum(line)
            for i,c in enumerate(line):
                m.need(type(c) is int and c>=0,"cell count")
                if c:
                    b = sum(r[i] for r in cells)
                    u = a+b-c
                    for j,(top,bottom) in enumerate(((n,u),(u,a),(u,b),(a*b,c*u))):
                        means[j] += Decimal(c)*(Decimal(top)/bottom).ln()/n
        return [float(z) for z in means]


def study_cases(details,report):
    cases=[]
    for row in details["rows"]:
        cases.append(("setting-"+str(row["index"]),row))
    for cond in m.CONDITIONS:
        for name in m.FIT:
            answer=report["evaluation"][cond]["matched"]["scores"][name]
            cases.append((cond+"-"+name,answer["one_refit_for_diagnosis"]))
    m.need(len(details["rows"])==224 and len(cases)==len({tag for tag,_ in cases})==236,"table roster")
    return cases


def request(cases):
    lines=[]
    for name,row in cases:
        cells=row["table"]
        triples = [f"{i} {j} {c}" for i,counts in enumerate(cells) for j,c in enumerate(counts) if c]
        lines.append(name+" both "+" ".join(triples))
    return ("\n".join(lines)+"\n").encode("ascii")


def validate(cases,output):
    lines=output.decode("ascii").splitlines()
    m.need(len(lines)==len(cases)==236,"compiled rows")
    high=[0.]*5
    for line,(name,row) in zip(lines,cases,strict=True):
        tag,twice,size,*fields=line.split()
        cells=row["table"]
        m.need(tag==name and twice=="2" and int(size)==sum(c>0 for r in cells for c in r)
               and len(fields)==4, "compiled case")
        observed=list(map(float,fields))
        actual=derive(cells)
        errors=[abs(a-b) for a,b in zip(observed,actual,strict=True)]
        errors.append(abs(observed[1]+observed[2]-row["nats"][0]))
        m.need(all(err<=1e-11 for err in errors),"component discrepancy")
        high=[max(a,b) for a,b in zip(high,errors,strict=True)]
    return high


def controls(cases,output):
    lines=output.splitlines(keepends=True)
    words=lines[0].split()
    words[4]=b"-1"
    tests=[]
    for changed,msg in ((b"".join(lines[1:]),"compiled rows"),
                        (b"".join(lines[::-1]),"compiled case"),
                        (b" ".join(words)+b"\n"+b"".join(lines[1:]),"component discrepancy")):
        m.need(changed!=output,"inert control")
        tests.append(challenge.reject(msg,lambda:validate(cases,changed)))
    return tests


def client(source,work):
    packet=m.HERE/"rust-plan.json"
    m.need(m.digest(packet)==DESIGN,"Rust plan")
    spec=m.decode(packet.read_bytes())
    paths=[source/k for k in ("Cargo.toml","Cargo.lock","scripts/pid_core_build.py")]
    paths.extend(p for p in sorted((source/"crates/pid-core").rglob("*")) if p.is_file())
    listing = "".join(f"{m.digest(f)}  {f.relative_to(source).as_posix()}\n" for f in paths)
    m.need(len(paths)==112 and all(f.resolve(strict=True)==f for f in paths) and
           hashlib.sha256(listing.encode()).hexdigest()==spec["source_sha256"],"source roster")
    reader=source/spec["client"]
    m.need(m.digest(reader)==spec["client_sha256"],"pinned client")
    env=dict(os.environ,CARGO_BUILD_JOBS="2",CARGO_NET_OFFLINE="true",RUSTUP_TOOLCHAIN="1.91.1")
    m.need(not any(env.get(k) for k in ("RUSTC","RUSTFLAGS","RUSTC_WRAPPER",
               "RUSTC_WORKSPACE_WRAPPER","CARGO_ENCODED_RUSTFLAGS")),"compiler override")
    for tool in ("rustc","cargo"):
        version=subprocess.check_output([tool,"--version"],env=env,cwd=work,timeout=60)
        m.need(version.split()[:2]==[tool.encode("ascii"),b"1.91.1"],"tool version")
    sys.path.insert(0,str(source/"scripts"))
    from pid_core_build import ROOT,build
    m.need(ROOT==source,"project root")
    flags,messages=build(work/"target",env,"default",release=True,offline=True)
    m.need(messages and "--extern" in flags,"compiled library")
    exe=work/"reader"
    subprocess.run(["rustc",*flags,"-Dwarnings","-O",reader,"-o",exe],env=env,cwd=work,
                   check=True,timeout=900)
    return exe,env


def run(source,groups):
    with tempfile.TemporaryDirectory() as work:
        root=Path(work).resolve()
        exe,env=client(source.resolve(strict=True),root)
        for key,(cases,output) in groups.items():
            body=request(cases)
            for data,reason in ((b"",b"no cases"),(b"twice both 0 0 1\n"*2,b"duplicate name")):
                obj=subprocess.run([exe],input=data,capture_output=True,env=env,cwd=root,timeout=60)
                m.need(obj.returncode==101 and reason in obj.stderr,"reader rejection")
            value=subprocess.check_output([exe],input=body,cwd=root,env=env,timeout=900)
            print(key,len(cases),validate(cases,value),controls(cases,value))
            if output.exists():
                m.need(value==output.read_bytes(),"different archived display")
            else:
                with output.open("xb") as file:
                    file.write(value)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive",type=Path)
    parser.add_argument("ranks",type=Path)
    parser.add_argument("metrics",type=Path)
    parser.add_argument("out",type=Path)
    opt=parser.parse_args()
    pairs=study_cases(m.decode(opt.ranks.read_bytes()),m.decode(opt.metrics.read_bytes()))
    run(opt.archive,{"both targets":(pairs,opt.out)})
