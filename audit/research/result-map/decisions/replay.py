"""Read the application proofs or run the fixed Lean and arithmetic checks again."""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
PINS={
    "plan.json":"84cafb9f6badbf7bd38ad892cd30b87df1b953f64919406d011bfd757fa669f3",
    "DecisionProof.lean":"f4f25438da2b687c1ed6abe82f8284bf7e8db604ebf2c322e8e5ffae0618c96c",
    "Axioms.txt":"0d2733f234aac91e28eed1ce34853b7e5ca589c8fc5d273c764acd5c2b876de0",
    "Terms.txt":"f832834f75a960edd48577987b78773ad2d41065846b38a3df233572c7e4bd02",
    "Rejected.txt":"9c2e9fb50c877dcaa06f1319fce6015cdc6514c8f42988e8f77206a6892d7384",
    "prices.py":"b29060ea045acd74beb1d43be5cf5d4804a6f58b40e247e53c61388ead69cd97",
    "cost.smt2":"675adbb8c5e1c71410c6746ac26843dedb222565a3f44a70e1bb7c26e105a7aa",
    "cost.txt":"08068a5fb551dad3d56ddce49e300664351a897b8c4bf97df2d11d8d07eb01a6",
    "change.txt":"81fad02688b864e2d576673a26e0da3fdb4e47ac90a7c02847de0aacb3ba53b4",
    "spiking-readout/mix/calculation.json":"e71f63f4c8535e0ac8594490889ad67223c00252587c02f706ea207f86cfde05",
}
ORDER=("ProjectionModel","ProjectionProof","PolicyModel","PolicyProof","BoundaryModel","BoundaryProof",
       "ReadoutModel","ReadoutProof","Prices","MixModel","DecisionModel","DecisionProof","DecisionChecks")
NAMES=("rankSuffices","needDistinct","sentTest","recomputeTest","onlyOne","sharpRetention","gridSize",
       "threshold","differentOptima","earlier","later","weightInterval","ties","changeOfOrder")
OPEN="open Application ExportCheck Readout Readout.Label Price Price.Case"
VERSION=r"Lean \(version 4\.33\.0, [^,\n]+, commit d8b18978322de05a8f3dba51ef03cf5461676c17, Release\)\n"


def require(ok,reason):
    if not ok:
        raise ValueError(reason)


def read(root):
    data={}

    def item(name,digest):
        base=Path(name).name
        path=(ROOT.parents[1]/name if "/" in name else ROOT/name) if root==ROOT else root/base
        require(base not in data and path.is_file() and path.resolve(strict=True)==path,"input "+base)
        data[base]=path.read_bytes()
        require(sha256(data[base]).hexdigest()==digest,"changed "+base)
    for name,digest in PINS.items():
        item(name,digest)
    plan=json.loads(data["plan.json"])
    require(plan["declarations"]==list(NAMES),"names")
    for name,digest in plan["inputs"].items():
        item(name,digest)
    require(len(data)==23 and {n[:-5] for n in data if n.endswith(".lean")}==set(ORDER),"roster")
    return data


def prepare(root):
    data=read(root)
    terms=data["Terms.txt"].decode()
    source=data["DecisionProof.lean"].decode()
    require(re.findall(r"^import (\S+)$",source,re.M)==["DecisionModel","BoundaryProof","ReadoutProof"],
            "imports")
    require(re.findall(r"^theorem (\w+)",source,re.M)==list(NAMES) and
            re.findall(r"^theorem Application\.(\w+) :",terms,re.M)==list(NAMES),"proof roster")
    # The identifier partialRecovery names a proved theorem in BoundaryProof.
    # A standalone partial declaration must still be rejected. Check each whole file digest above.
    disallowed=r"sorry|admit|unsafe|axiom|native_decide|nativeDecide|implemented_by|\bpartial\b|opaque"
    require(not re.search(disallowed,source+terms,re.I) and
            source.count("partialRecovery")==terms.count("ExportCheck.partialRecovery")==1 and
            not re.search(r"^(@|#|def |instance )",source,re.M),"term scope")
    assumptions=data["Axioms.txt"].decode().splitlines()
    for i,(name,line) in enumerate(zip(NAMES,assumptions,strict=True)):
        required=("does not depend on any axioms" if i in (6,13) else
                  "depends on axioms: [propext, Quot.sound]" if i in (2,3,7,8,9,10) else
                  "depends on axioms: [propext, Classical.choice, Quot.sound]")
        require(line=="'Application."+name+"' "+required,"unexpected assumptions "+name)
    pairs=json.loads(data["controls.json"])
    lines=data["Rejected.txt"].decode().splitlines()
    require(len(pairs)==17 and len(lines)==51,"truth controls")
    for i,(left,right) in enumerate(pairs):
        first,claim,last=lines[3*i:3*i+3]
        output=right.replace(",",", ").replace("(grid.filter constant)","(List.filter constant grid)")
        require(left!=right and re.fullmatch(r"Bad\.lean:"+str(i+3)+
                 r":\d+: error: Tactic `decide` proved that the proposition",first)
                 and claim=="  "+output and last=="is false","false example "+str(i+1))
    api=runpy.run_path(str(root/"prices.py"))
    text,yes,bad=api["render"](json.loads(data["calculation.json"]))
    mutant=api["mutate"](text)
    require((text.encode(),yes.encode(),bad.encode())==
            (data["cost.smt2"],data["cost.txt"],data["change.txt"]),"solver text or status")
    alternative=["sat" if j in (2,3,4,6,7,8,13,14,15) else "unsat" for j in range(1,16)]
    require(yes.splitlines()==["unsat","sat"]+["unsat"]*6+["sat"]*7 and bad.splitlines()==alternative
            and text!=mutant and text.count("(check-sat)")==mutant.count("(check-sat)")==15,"solver roster")
    return data,pairs,mutant.encode()


def altered(data):
    with tempfile.TemporaryDirectory() as work:
        folder=Path(work).resolve()
        for name,raw in data.items():
            (folder/name).write_bytes(raw)
        require(read(folder)==data,"initial check")
        for name,raw in data.items():
            file=folder/name
            file.write_bytes(raw+b" ")
            require(file.read_bytes()==raw+b" ","mutation")
            try:
                read(folder)
            except ValueError as ex:
                require(str(ex)=="changed "+name,"unexpected refusal")
            else:
                raise ValueError("missed "+name)
            file.write_bytes(raw)
        require(read(folder)==data,"restored")


def replay(folder,paths,data,pairs,mutant):
    lb,z3,cvc5=(p.resolve(strict=True) for p in paths)
    used=set()
    env=dict(HOME=str(folder),PATH=str(lb)+os.pathsep+os.defpath, LEAN_PATH=str(folder),
             LANG="C",LEAN_NUM_THREADS="2")

    def put(name,body):
        path=folder/name
        require(not path.exists(),"existing "+name)
        path.write_bytes(body)
        require(path.read_bytes()==body,"write "+name)
    for name,raw in data.items():
        put(name,raw)
    put("change.smt2",mutant)
    require(prepare(folder)==(data,pairs,mutant),"reconstructed inputs")

    def call(tag,cmd,result=0,expected=b""):
        require(tag not in used,"duplicate "+tag)
        run=subprocess.run(cmd,cwd=folder,env=env,capture_output=True,timeout=240)
        require(run.returncode==result and not run.stderr and (expected is None or expected==run.stdout),
                f"{tag} status {run.returncode} {run.stdout[:300]!r} {run.stderr[:300]!r}")
        used.add(tag)
        print(tag,result,sha256(run.stdout).hexdigest(),flush=True)
        return run.stdout

    def lean(name,want=b"",status=0,build=True):
        cmd=[lb/"lean","--trust=0","-DwarningAsError=true"]
        if name in ("Good","Bad"):
            cmd.append("-DmaxRecDepth=4096")
        target=folder/(name+".olean")
        require(not target.exists(),"old module "+name)
        if build:
            cmd.extend(["-o",target.name])
        call(name,[*cmd,name+".lean"],status,want)
        if build:
            require(target.is_file() and target.stat().st_size>0,"empty module "+name)
    version=call("lean",[lb/"lean","--version"],expected=None)
    require(re.fullmatch(VERSION,version.decode()),"Lean release")
    for name in ORDER:
        lean(name,data["Axioms.txt"] if name=="DecisionChecks" else b"")
    put("Terms.lean",("import DecisionProof\n"+"".join("#print Application."+n+"\n" for n in NAMES)).encode())
    lean("Terms",data["Terms.txt"],build=False)
    for i,name in enumerate(("Good","Bad")):
        code="import DecisionProof\n"+OPEN+"\n"+"".join("example : "+p[i]+" := by decide\n" for p in pairs)
        put(name+".lean",code.encode())
        lean(name,b"" if i==0 else data["Rejected.txt"],i,i==0)
    put("Combined.lean",b"import DecisionChecks\nimport Good\n")
    lean("Combined")
    call("fresh",[lb/"leanchecker","--fresh","--verbose","Combined"],
         expected=b"replaying Combined with --fresh\n")
    call("Z3",[z3,"--version"],expected=b"Z3 version 4.16.0 - 64 bit\n")
    info=call("cvc5",[cvc5,"--version"],expected=None)
    require(info.splitlines()[0]==b"cvc5 1.4.2 [git 282d5e0 on branch HEAD]","cvc5 release")
    for tool,cmd in (("Z3",[z3,"-T:60","-smt2"]),
                     ("cvc5",[cvc5,"--lang=smt2","--incremental","--tlimit=60000"])):
        for name in ("cost","change"):
            call(tool+" "+name,[*cmd,name+".smt2"],expected=data[name+".txt"])
    require(len(used)==25 and read(ROOT)==read(folder)==data and
            (folder/"change.smt2").read_bytes()==mutant,"incomplete execution")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--read-only",action="store_true")
    mode.add_argument("--execute",nargs=3,type=Path,metavar=("LEAN_BIN","Z3","CVC5"))
    option=parser.parse_args()
    require(sys.implementation.name=="cpython" and sys.version_info[:3]==(3,11,15) and
            sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode,"CPython 3.11.15 -IBS")
    results=prepare(ROOT)
    altered(results[0])
    if option.execute:
        with tempfile.TemporaryDirectory() as directory:
            replay(Path(directory).resolve(),option.execute,*results)
        print("Fourteen terms, seventeen pairs, fresh replay, fifteen questions and one changed count per solver.")
    else:
        print("Records and 23 altered inputs checked. No formal execution.")
