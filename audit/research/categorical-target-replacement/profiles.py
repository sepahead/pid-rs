"""Compute an inclusion threshold per pair from the nine original integer rows."""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations,product
from pathlib import Path
import json,sys
def require(ok,message):
    if not ok:raise ValueError(message)
original=Path(sys.argv[1]).read_bytes()
digest=sha256(original).hexdigest()
require(digest=="56078de1c0d8a693c2e109e4df342e2110f235e361078d513edba8a393144849","original data")
body=json.loads(original)
items=[]
for item in body["rows"]:
    same=frozenset(i for i,x in enumerate(item["source_states"]) if x==["0"])
    items.append((same,int(item["target_state"][0]),int(item["count"])))
indices=frozenset(range(3))
def sets(n):
    return tuple(frozenset(x) for x in combinations(indices,n))
branches=sets(1)+sets(2)+sets(3)
rulemap={}
for size in range(1,len(branches)+1):
    for family in combinations(branches,size):
        if any(a<b or b<a for a,b in combinations(family,2)): continue
        accepted={s for s in (*sets(0),*branches) if any(branch<=s for branch in family)}
        number=sum(1<<sum(1<<i for i in s) for s in accepted)
        counts=tuple(sum(weight for s,label,weight in items if s in accepted and label==t) for t in (1,2,3))
        require(number not in rulemap,"distinct antichains")
        rulemap[number]=(accepted,counts)
rules=sorted(rulemap);true=[];thresholds={};pre=[];post=[]
key=lambda a,b:f"{a}/{b}"
for f,g in product(rules,repeat=2):
    sf,a=rulemap[f];sg,b=rulemap[g]
    if sf<=sg:
        true.append(key(f,g));continue
    peak=max(x-y for x,y in zip(a,b,strict=True))
    net=sum(a)-sum(b)
    require(peak>0,"starting file does not distinguish a false implication")
    lo=Fraction(peak,9)
    hi=Fraction(net,27)
    pre.append(lo);post.append(hi)
    if hi<=0:
        thresholds[key(f,g)]=Fraction(lo,lo-hi)
first=min(thresholds.values())
choices=[tuple(map(int,k.split("/"))) for k,e in thresholds.items() if e==first]
specified=next((pair for pair in choices if rulemap[pair[0]][1]==(3,1,2) and rulemap[pair[1]][1]==(2,3,3)),None)
require(specified is not None,"reader's worked example")
out=dict(subject_sha256=digest,rule_truth_codes=rules,true_inclusions=sorted(true),fails_from={s:str(t) for s,t in thresholds.items()},first_boundary_example=specified,margin_zero_to_one=[str(min(pre)),str(min(post))])
with Path(sys.argv[2]).open("x") as f:json.dump(out,f,sort_keys=True,indent=2);f.write("\n")
