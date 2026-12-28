"""Verify the exact scope of the finite arithmetic. Do not mix it with the empirical checks."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

ROOT=Path(__file__).resolve().parent
PINS={
    "formal-plan.json":"ebdb38cde86eccc06c777e4d2831c687e8b94da167a608c179538f63bce3e4b6",
    "ReadoutProof.lean":"3bb5cd84fc0728c60f0b6e9d55f431cf0fecb01c4a3969a373a4a9c6b5f3344b",
    "Axioms.txt":"0131b012c16ad4f694f07b6430b5f9d9ca28c9e248916e523daa5fdadae34dbe",
    "Rejected.txt":"f4a060b3486c1eeedd0edf9f70877f6cb195ac4bf292239543cc7764adc7259c",
    "Terms.txt":"38af73326c40bababe46e28afa5fb1664c1780488a44ed62634dde178159ce59",
    "prices.py":"6cd7355119d93c280feccda5d3810ff9abc389233101f6ec8ee3eccb7b81fa15",
    "answers.txt":"316de9cb22dd7458bb25e1266646d00a0d8e0adda1780cc05dbd0b64b1476c87",
    "costs.smt2":"ccc4938e302e15e2645e38ea4fc6184da1e60ca05215e5d4d485588c6b28a162",
}
NAMES=["tenRows","reversed","optima","clean","sensor","mask"]
LEAN=r"Lean \(version 4\.33\.0, [^,\n]+, commit d8b18978322de05a8f3dba51ef03cf5461676c17, Release\)\n"


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(root):
    files={}
    for roster in (PINS,None):
        if roster is None:
            roster=json.loads(files["formal-plan.json"])["inputs"]
        for name,value in roster.items():
            path=root/name
            need(path.resolve(strict=True)==path and path.is_file() and name not in files,"input path")
            files[name]=path.read_bytes()
            need(sha(files[name])==value,"changed "+name)
    need(len(files)==12,"input count")
    return files


def terms(data):
    text=data["Terms.txt"].decode()
    names=re.findall(r"^theorem Readout\.(\w+) :",text,re.M)
    need(names==NAMES,"proof term roster")
    need(not re.search(r"sorry|axiom|admit|unsafe|nativeDecide|implemented_by|partial",text,re.I),
         "term outside scope")
    assumptions=data["Axioms.txt"].decode().splitlines()
    for i,(name,line) in enumerate(zip(NAMES,assumptions,strict=True)):
        expected = ("does not depend on any axioms" if i<2 else "depends on axioms: [propext, Quot.sound]"
                    if i==2 else "depends on axioms: [propext, Classical.choice, Quot.sound]")
        need(line=="'Readout."+name+"' "+expected, "assumptions "+name)
    tests=json.loads(data["readout-pairs.json"])
    need(len(tests)==8 and all(a!=b for a,b in tests),"controls")
    lines=data["Rejected.txt"].decode().splitlines()
    need(len(lines)==24,"rejection length")
    for i,(_,proposition) in enumerate(tests):
        first,goal,last=lines[3*i:3*i+3]
        need(re.fullmatch(r"Bad\.lean:"+str(i+3)+r":\d+: error: Tactic `decide` proved that the proposition",
                          first) and last=="is false" and goal.strip()==proposition, "rejection claim")
    return tests


def read_only(root):
    data=read(root)
    pairs=terms(data)
    text,answers=runpy.run_path(str(root/"prices.py"))["render"]()
    need((text.encode(),answers.encode())==(data["costs.smt2"],data["answers.txt"]),"solver text")
    need(text.count("(check-sat)")==19 and answers.splitlines()==
         ["unsat"]*9+["sat"]+["unsat","sat","sat"]*3,"solver roster")
    return data,pairs


def altered(data, read=read):
    with tempfile.TemporaryDirectory() as work:
        root=Path(work).resolve()
        for name,value in data.items():
            (root/name).parent.mkdir(exist_ok=True,parents=True)
            (root/name).write_bytes(value)
        need(read(root)==data,"temporary inputs")
        for name,value in data.items():
            path=root/name
            path.write_bytes(value+b" ")
            need(path.read_bytes()==value+b" ","mutation")
            try:
                read(root)
            except ValueError as exc:
                need(str(exc)=="changed "+name,"rejection reason")
            else:
                raise ValueError("accepted change in "+name)
            path.write_bytes(value)
        need(read(root)==data,"restored controls")


def replay(args):
    execute(args, ROOT, NAMES, read, read_only, "ReadoutModel", "ReadoutProof", "ReadoutChecks", "Readout Label")


def execute(args, root, names, reader, preflight, model, proof, checks, opened):
    folder,bin_path,z3,cv=(p.resolve(strict=True) for p in args)
    data,pairs=preflight(root)
    for name,val in data.items():
        (folder/name).parent.mkdir(exist_ok=True,parents=True)
        (folder/name).write_bytes(val)
    need(reader(folder)==data,"fresh directory")
    env=dict(HOME=str(folder),PATH=str(bin_path)+os.pathsep+os.defpath, LEAN_PATH=str(folder),
             LANG="C",LEAN_NUM_THREADS="2")
    calls=set()

    def run(tag,cmd,code=0,expected=b""):
        need(tag not in calls, "duplicate command")
        done=subprocess.run(cmd,cwd=folder,env=env,capture_output=True,timeout=180)
        need(done.returncode==code and done.stderr==b"" and
             (expected is None or done.stdout==expected),
             f"{tag} status {done.returncode}, stdout {done.stdout[:500]!r}, stderr {done.stderr[:500]!r}")
        calls.add(tag)
        print(tag,code,sha(done.stdout),flush=True)
        return done.stdout

    ver=run("lean-version",[bin_path/"lean","--version"],expected=None)
    need(re.fullmatch(LEAN,ver.decode()),"Lean release")
    flags=[bin_path/"lean","--trust=0","-DwarningAsError=true"]
    def build(name,want=b""):
        target=folder/(name+".olean")
        need(not target.exists(),"old module")
        run(name,[*flags,"-o",target.name,name+".lean"],expected=want)
        need(target.is_file() and target.stat().st_size>0,"empty module")
    if proof=="MixProof":
        build("Prices")
    build(model)
    build(proof)
    build(checks,data["Axioms.txt"])
    prefix = opened.split()[0]+"."
    (folder/"Terms.lean").write_text(f"import {proof}\n"+"".join("#print "+prefix+n+"\n" for n in names))
    run("terms",[*flags,"Terms.lean"],expected=data["Terms.txt"])
    for j,name in enumerate(("Good","Bad")):
        (folder/(name+".lean")).write_text(f"import {proof}\nopen {opened}\n" +
                                           "".join(f"example : {pair[j]} := by decide\n" for pair in pairs))
    build("Good")
    run("Bad",[*flags,"Bad.lean"],1,data["Rejected.txt"])
    (folder/"Combined.lean").write_text(f"import {checks}\nimport Good\n")
    build("Combined")
    run("fresh",[bin_path/"leanchecker","--fresh","--verbose","Combined"],
        expected=b"replaying Combined with --fresh\n")
    run("Z3 version",[z3,"--version"],expected=b"Z3 version 4.16.0 - 64 bit\n")
    msg=run("cvc5 version",[cv,"--version"],expected=None)
    need(msg.splitlines()[0]==b"cvc5 1.4.2 [git 282d5e0 on branch HEAD]","cvc5 release")
    for name,cmd in (("Z3",[z3,"-T:60","-smt2"]),
                     ("cvc5",[cv,"--lang=smt2","--incremental","--tlimit=60000"])):
        run(name,[*cmd,"costs.smt2"],expected=data["answers.txt"])
        original=data["costs.smt2"]
        expected=data["answers.txt"].splitlines()
        if proof=="ReadoutProof":
            key=b"(define-fun dropbound () Int (+ (* 12 p) (* 540 q)))"
            replacement=key.replace(b"12 p",b"13 p")
            need(expected[13:16]==[b"unsat",b"sat",b"sat"],"price slots")
            expected[13:16]=[b"sat",b"unsat",b"sat"]
            tag=" one extra reversal"
        elif proof=="MixProof":
            key=b"(define-fun A3 () Real (+ (* 522 u) (* 44 v) (* 10 w)))"
            replacement=key.replace(b"10 w",b"11 w")
            # Four identities, the sharp extra-price test and two numerical examples.
            for k in (0,1,2,3,16,22,23):
                expected[k]=b"sat" if expected[k]==b"unsat" else b"unsat"
            tag=" one extra reversal"
        else:
            need(proof=="LossProof","unknown script")
            key=b"(define-fun adrop () Real (+ (* 482 m) (* 58 f) (* 12 r)))"
            replacement=key.replace(b"12 r",b"11 r")
            # Reducing this coefficient invalidates the 109/30 test as well as the margin.
            for k in (5,9,15,16,18):
                expected[k]=b"sat" if expected[k]==b"unsat" else b"unsat"
            tag=" one fewer reversal"
        need(original.count(key)==1,"replacement target")
        changed=original.replace(key,replacement)
        path=folder/"Control.smt2"
        path.write_bytes(changed)
        need(path.read_bytes()==changed and changed!=original,"solver control")
        run(name+tag,[*cmd,"Control.smt2"],expected=b"\n".join(expected)+b"\n")
    need(len(calls)==(16 if proof=="MixProof" else 15) and reader(root)==reader(folder)==data,
         "complete replay")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--read-only",action="store_true")
    mode.add_argument("--execute",nargs=3,type=Path,metavar=("LEAN_BIN","Z3","CVC5"))
    option=parser.parse_args()
    inputs,tests=read_only(ROOT)
    altered(inputs)
    if option.execute:
        with tempfile.TemporaryDirectory() as workspace:
            replay([Path(workspace),*option.execute])
        print("Six named terms, eight pairs, fresh replay, 19 queries per solver plus an altered count.")
    else:
        print("Only records and 12 altered inputs checked. No formal execution.")
