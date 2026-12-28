"""Replay the three-price result separately from the training objectives."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import runpy
import sys
import tempfile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import formal
from formal import need, sha

ROOT=Path(__file__).resolve().parent
PINS={
    "plan.json":"9ac1bab313de438cbebb675e019824b7a802653a214944200b041fab4e409768",
    "LossProof.lean":"2736ca7f382df5172d86391312e302a10623a0a456eef2274718df987dccc142",
    "Axioms.txt":"867bb7e7ebb72b4916fbca80249d3c1a90b7ac01498f829d46e94b7b56429964",
    "Rejected.txt":"bccf367f7ad989223e1b449258f870f2aba5dc4562f06d86e7fa95f0e63c922d",
    "Terms.txt":"546573f571072b9dceea07dd1a3efd9c45d88b50141357cd14eeeb6148be2ba4",
    "answers.txt":"c5091af7560e21947cd290b7307232f7232cfed47c65b1d43aa330e9a913c8ea",
    "costs.smt2":"8fa1aa3f5bee5b30c80676f74d90c4414153f5bed5956909d184160b20679887",
    "real.py":"24879f62eb5a7f7e0ec1968042192ed26839543492e64a6cbcb246508c10fdf8",
    "compare.py":"e360df1ab6797f1559d6c3858087a96aa9298830eadd9d7e77613d99f194604c",
}
NAMES=["common","alternative","restriction","edge"]


def read(root):
    data={}
    for roster in (PINS,None):
        if roster is None:
            roster=json.loads(data["plan.json"])["inputs"]
        for file,expected in roster.items():
            path=root/file if file!="metrics" or root!=ROOT else root.parent/"results"/"metrics.json"
            need(file not in data and path.is_file() and path.resolve(strict=True)==path,"input file")
            data[file]=path.read_bytes()
            need(sha(data[file])==expected,"changed "+file)
    need(len(data)==13,"all inputs")
    return data


def prepare(root):
    data=read(root)
    first=json.loads(data["plan.json"])["first"]
    need(sha(first["source"].encode())==first["plan"]["inputs"]["Prices.lean"] and first["exit"]==1,
         "failed model")
    terms=data["Terms.txt"].decode()
    need(re.findall(r"^theorem Price\.(\w+) :",terms,re.M)==NAMES,"names")
    need(not re.search(r"sorry|axiom|admit|unsafe|nativeDecide|implemented_by|partial",terms,re.I),"term scope")
    assumptions=data["Axioms.txt"].decode().splitlines()
    for i,(name,line) in enumerate(zip(NAMES,assumptions,strict=True)):
        required=("depends on axioms: [propext, Quot.sound]" if i<3 else "does not depend on any axioms")
        need(line=="'Price."+name+"' "+required,"assumptions")
    tests=json.loads(data["controls.json"])
    rejected=data["Rejected.txt"].decode().splitlines()
    need(len(tests)==7 and len(rejected)==21,"seven controls")
    for idx,(left,right) in enumerate(tests):
        first,claim,last=rejected[3*idx:3*idx+3]
        need(left!=right and re.fullmatch(r"Bad\.lean:"+str(idx+3)+r":\d+: error: Tactic `decide` proved that the proposition",first)
             and claim.strip()==right and last=="is false","wrong control")
    script,answers=runpy.run_path(str(root/"real.py"))["render"]()
    need(script.encode()==data["costs.smt2"] and answers.encode()==data["answers.txt"] and
         script.count("(check-sat)")==19 and answers.splitlines()==
         (["unsat","sat","sat","sat","unsat"]*3+["sat","sat","sat","unsat"]),"solver scope")
    return data,tests


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--read-only",action="store_true")
    mode.add_argument("--execute",nargs=3,type=Path,metavar=("LEAN_BIN","Z3","CVC5"))
    option=parser.parse_args()
    inputs,tests=prepare(ROOT)
    formal.altered(inputs,read)
    runpy.run_path(str(ROOT/"compare.py"))["check"]()
    if option.execute:
        with tempfile.TemporaryDirectory() as work:
            formal.execute([Path(work),*option.execute],ROOT,NAMES,read,prepare,
                           "Prices","LossProof","LossChecks","Price Case")
        print("Four terms, seven pairs, fresh replay, 19 queries per solver plus an altered count.")
    else:
        print("Only records and 13 altered inputs checked. No formal execution.")
