"""Verify the positive price example for totals and for equal weights on condition means."""
from __future__ import annotations

from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def need(ok,message):
    if not ok:
        raise ValueError(message)


def verify(tables,case):
    rows=[]
    for key,prices,n in zip(("clean","drop","mask"),((1,22,1),(15,1,5),(1,1,1)),(3600,3240,3240),strict=True):
        row=[]
        for name in ("bound","variation","pair"):
            scores=tables[key]["matched"]["scores"][name]
            matrix=scores["matrix"]
            need(type(scores["n"]) is int and scores["n"]==n and len(matrix)==3 and
                 all(len(s)==3 for s in matrix) and sum(map(sum,matrix))==n,"denominator")
            # Columns are teacher actions. Index 1 is zero acceleration.
            cost=0
            for i,line in enumerate(matrix):
                for j,count in enumerate(line):
                    need(type(count) is int and count>=0,"cell")
                    if i!=j:
                        cost+=count*prices[0 if i==1 else 1 if j==1 else 2]
            row.append(cost)
        rows.append(row)
    need(rows==case["by_condition"],"condition totals")
    triples=list(zip(*rows,strict=True))
    sums=[sum(col) for col in triples]
    means=[Fraction(x,3600)+Fraction(y+z,3240) for x,y,z in triples]
    need(sums==case["fixed"]==[9812,9832,9828] and sums[0]<sums[2]<sums[1],"sum order")
    need([v*32400 for v in means]==[96232,97694,95628] and means[2]<means[0]<means[1],"mean order")
    # Positive weights on both gap tests are identical. Divide by that common weight.
    def differences(col):
        x,y,z=triples[0]
        u,v,w=col
        return x-u,y+z-v-w
    ab,al=[differences(t) for t in triples[1:]]
    need((ab,al)==((1262,-1282),(-764,748)),"cost coefficients")
    low,high=Fraction(-al[1],al[0]),Fraction(-ab[1],ab[0])
    need((low,high)==(Fraction(187,191),Fraction(641,631)) and
         Fraction(3240,3600)<low<1<high,"strict interval")
    for x,order in ((low,(True,False)),(high,(False,True)),(1,(True,True)),(Fraction(9,10),(True,False))):
        values=[x*c+d+e for c,d,e in triples]
        need((values[0]<values[1],values[0]<values[2])==order,"endpoint")
    need(Fraction(21,16)*Fraction(3600,3240)==Fraction(35,24),"price normalization")


def check():
    plan=(HERE/"units.json").read_bytes()
    need(sha256(plan).hexdigest()=="cfa176ec2a6c0d73f2e0ebce6507435c7208da9172e5bf2483beff550ae36e34","protocol")
    data={}
    for name,digest in json.loads(plan)["inputs"].items():
        root=HERE.parent/"results" if name=="metrics.json" else HERE
        raw=(root/name).read_bytes()
        need(sha256(raw).hexdigest()==digest,"changed "+name)
        data[name]=json.loads(raw)
    tables=data["metrics.json"]["evaluation"]
    sample=data["calculation.json"]["positive"]
    verify(tables,sample)
    for reason in ("sum order","denominator"):
        # Change only a comparison input, keeping the underlying counts.
        bad=json.loads(json.dumps([tables,sample]))
        if reason=="sum order":
            bad[1]["fixed"].reverse()
        else:
            bad[0]["clean"]["matched"]["scores"]["pair"]["n"]=3240
        try:
            verify(*bad)
        except ValueError as ex:
            need(str(ex)==reason,"wrong rejection")
        else:
            raise ValueError("missed "+reason)
    verify(tables,sample)
    print("Totals choose A. Equal weights on means choose L. Two altered comparisons rejected.")


if __name__=="__main__":
    check()
