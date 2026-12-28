"""Replay the comparison at common prices, varying prices and known sensor status."""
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
    "protocol.json":"fdd976da65e078972ae4793d50c3b3eb4b66750f389f46041b8a51221ae12b30",
    "MixProof.lean":"b4bcbbe3d3ebe263536e3e10f2800b362170c3fe190072c192750ed8a9b7955a",
    "Axioms.txt":"2f136ad2a1b89cfa7592691977c3d72ee17bd8eba88ffeb1ae2a4e78636ee35e",
    "Terms.txt":"594ffa4ae6a39b7e72c9caf3cad910b43d3a2fcb2a874cf8e80f4315a48229ea",
    "Rejected.txt":"08b393f32fdad777a6a3b81cbb16ba1207b2feaa0b30765c2ff4ddbdcd2d9370",
    "real.py":"672a1ae1d9502af8f999fae92417bce51eafeda24fa3b5c28c219ab1029c99b3",
    "answers.txt":"1d9919c2eaf354acd6df203909ca994419832506cdc5aba624389e703a0cb040",
    "costs.smt2":"0e880cc8ead182bfb060511921a32f5b94fe00f5a49a3f08f7d237021fe9482d",
    "calculate.py":"39c02b037f828d3a1973a326f0e3dc1fcad14c861585faceb91603f57a585ebe",
    "calculation.json":"e71f63f4c8535e0ac8594490889ad67223c00252587c02f706ea207f86cfde05",
}
NAMES=["expandPrices","commonLimit","commonWitness","tieFamily","variableWitness","sensorNeeded",
       "sensorEnough","recognition","extraLimit","extraWitness","positiveExample"]


def read(root):
    data={}

    def one(name,expected,shared=None):
        path=root.parent/shared if root==ROOT and shared else root/name
        need(name not in data and path.is_file() and path.resolve(strict=True)==path,"input file")
        data[name]=path.read_bytes()
        need(sha(data[name])==expected,"changed "+name)

    for name,digest in PINS.items():
        one(name,digest)
    protocol=json.loads(data["protocol.json"])
    need(protocol["declarations"]==NAMES and protocol["payload"]=="MixProof.lean","fixed contract")
    for name,digest in protocol["inputs"].items():
        one(name,digest,"loss/Prices.lean" if name=="Prices.lean" else None)
    for name,digest in json.loads(data["plan.json"])["inputs"].items():
        if name=="loss/Prices.lean":
            need(sha(data["Prices.lean"])==digest,"same model")
        else:
            one("evidence/"+name,digest,name)
    need(len(data)==20 and json.loads(data["extension.json"])["parent"]==sha(data["plan.json"]),
         "all inputs")
    return data


def prepare(root):
    data=read(root)
    terms=data["Terms.txt"].decode()
    need(re.findall(r"^theorem Price\.(\w+) :",terms,re.M)==NAMES,"names")
    need(not re.search(r"sorry|axiom|admit|unsafe|nativeDecide|implemented_by|partial",terms,re.I),"term scope")
    assumptions=data["Axioms.txt"].decode().splitlines()
    for i,(name,line) in enumerate(zip(NAMES,assumptions,strict=True)):
        required=("does not depend on any axioms" if i==10 else
                  "depends on axioms: [propext, Quot.sound]" if i==8 else
                  "depends on axioms: [propext, Classical.choice, Quot.sound]")
        need(line=="'Price."+name+"' "+required,"assumptions "+name)
    tests=json.loads(data["controls.json"])
    rejected=data["Rejected.txt"].decode().splitlines()
    need(len(tests)==11 and len(rejected)==33,"eleven controls")
    for idx,(left,right) in enumerate(tests):
        first,claim,last=rejected[3*idx:3*idx+3]
        need(left!=right and re.fullmatch(r"Bad\.lean:"+str(idx+3)+r":\d+: error: Tactic `decide` proved that the proposition",first)
             and claim.strip()==right and last=="is false","wrong control")
    script,answers=runpy.run_path(str(root/"real.py"))["render"]()
    expect=["sat" if k in {5,6,13,19,20,22,23,24} else "unsat" for k in range(25)]
    need(script.encode()==data["costs.smt2"] and answers.encode()==data["answers.txt"] and
         script.count("(check-sat)")==25 and answers.splitlines()==expect,"solver scope")
    metrics=json.loads(data["evidence/results/metrics.json"])
    runpy.run_path(str(root/"calculate.py"))["checked"](metrics["evaluation"])
    return data,tests


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--read-only",action="store_true")
    mode.add_argument("--execute",nargs=3,type=Path,metavar=("LEAN_BIN","Z3","CVC5"))
    option=parser.parse_args()
    inputs,tests=prepare(ROOT)
    formal.altered(inputs,read)
    if option.execute:
        with tempfile.TemporaryDirectory() as work:
            formal.execute([Path(work),*option.execute],ROOT,NAMES,read,prepare,
                           "MixModel","MixProof","MixChecks","Price Case")
        print("Eleven terms, eleven pairs, fresh replay, 25 queries per solver plus an altered count.")
    else:
        print("Only records and 20 altered inputs checked. No formal execution.")
