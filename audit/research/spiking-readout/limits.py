"""Two finite links used by the written argument. This is separate from Lean and the solvers."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product, permutations
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import challenge
import model as m

HERE = m.HERE
NAMES = (-1,0,1)


def cases(labels):
    out=[]
    rows = ([(labels[0],-1)]*2+[(labels[0],1)]+[(labels[1],-1)]*2+[(labels[1],1)]*5)
    for alpha,beta in rows:
        first = {k for k,(i,j) in enumerate(rows) if i==alpha}
        second = {k for k,(i,j) in enumerate(rows) if j==beta}
        out.append(Fraction(len(first|second)**2, len(first)*len(second)))
    score = Fraction(1)
    for ratio in out:
        score *= ratio
    losses = [sum(name[i+1]!=j for i,j in rows) for name in permutations(NAMES)]
    return score, min(losses), losses[0]


def relations(settings,signs):
    m.need(len(settings)==224 and len(set(settings))==224, "setting count")
    pairs=Counter()
    for i,j,h in settings:
        by_hand = (-1,1) if i>h else (0,0)
        pair = tuple(m.sign_symbol((i,j,h),*m.features(v)) for v in signs)
        m.need(pair==by_hand, "two inputs")
        pairs[pair]+=1
    m.need(pairs=={(0,0):198,(-1,1):26}, "constant and split settings")
    m.need(set(settings)=={(i,j,h) for i in range(5) for j in range(5) if gcd(i,j)==1
                           for h in range(6*max(i,j)+1)}|{(0,0,0)}, "threshold grid")
    realized = Counter()
    for pair,count in pairs.items():
        for substitution in permutations(NAMES):
            realized[tuple(substitution[k+1] for k in pair)] += count
    m.need(sum(realized.values())==1344 and set(realized)==set(product(NAMES,repeat=2)), "action pairs")
    results={}
    for pair,n in realized.items():
        constant=pair[0]==pair[1]
        m.need(n==(396 if constant else 26), "repeated labels")
        score,errors,raw=cases(pair)
        expected = (Fraction(9765625,11664),4,4) if constant else (Fraction(2621440000,2470629),3,5)
        m.need((score,errors)==expected[:2] and 4**expected[2]<=score<4**(expected[2]+1), "bands")
        if pair in pairs:
            m.need(raw==(10 if constant else 3), "unassigned errors")
        results[pair]=score,errors
    for (p,e),(q,f) in product(results.values(),repeat=2):
        m.need((p<q)==(e>f), "reversed orders")


def contrasts(record,weights):
    # Return the two affine differences in m, f, r after pooling error cells.
    counts=Counter()
    for c,w in zip(("clean","drop","mask"),weights,strict=True):
        scores=record["evaluation"][c]["matched"]["scores"]
        for rule in ("bound","variation","pair"):
            for i,line in enumerate(scores[rule]["matrix"]):
                for j,value in enumerate(line):
                    if i!=j:
                        counts[rule,0 if i==1 else 1 if j==1 else 2]+=w*value
    lower,upper=([counts["bound",i]-counts[k,i] for i in range(3)] for k in ("pair","variation"))
    m.need(lower[1]<0<upper[1], "false-move slopes")
    return tuple(lower[i]*upper[1]-upper[i]*lower[1] for i in (0,2))


def mixture(report):
    solo=[contrasts(report,w) for w in [(1,0,0),(0,1,0),(0,0,1)]]
    paired=[contrasts(report,w) for w in [(1,1,0),(1,0,1),(0,1,1)]]
    terms=solo+[(z[0]-solo[i][0]-solo[j][0],z[1]-solo[i][1]-solo[j][1])
                for z,(i,j) in zip(paired,((0,1),(0,2),(1,2)),strict=True)]
    m.need(terms==[(288,1828),(-120,436),(424,316),(8,2004),(848,1656),(544,744)],
           "weighted contrasts")
    for x,y,z in product(range(5),repeat=3):
        if x+y+z:
            factors=(x*x,y*y,z*z,x*y,x*z,y*z)
            combined=tuple(sum(terms[i][k]*t for i,t in enumerate(factors)) for k in range(2))
            m.need(contrasts(report,(x,y,z))==combined, "quadratic expansion")
    return terms


def check():
    pins = HERE/"verification.json"
    m.need(m.digest(pins)=="66679a371a7caad4d549b02b2d2cf98a3c83a3ee9f130bad5d089b512a7791a1",
           "projection plan")
    frozen = m.decode(pins.read_bytes())["inputs"]
    for k,file in [("loss_plan","loss/plan.json"),("metrics","results/metrics.json"),
                   ("training","results/training.jsonl.xz"),("evaluation","results/evaluation.jsonl.xz")]:
        m.need(m.digest(HERE/file)==frozen[k], "projection inputs")
    signs=((0,1,0,0,0,0,0,0),(1,0,0,0,0,0,0,0))
    relations(m.SETTINGS,signs)
    report=m.decode((HERE/"results/metrics.json").read_bytes())
    print("Nine label pairs, 81 orders, common-price coefficients",mixture(report))
    changed=[(1,0,90) if s==(1,0,0) else s for s in m.SETTINGS]
    challenge.reject("constant and split settings",lambda:relations(changed,signs))
    challenge.reject("two inputs",lambda:relations(m.SETTINGS,signs[::-1]))
    report["evaluation"]["drop"]["matched"]["scores"]["bound"]["matrix"][0][2]-=1
    challenge.reject("weighted contrasts",lambda:mixture(report))


if __name__=="__main__":
    check()
