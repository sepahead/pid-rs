"""Read the raw stochastic replacement law on literal source states, then test every rational cell."""
from fractions import Fraction as Q
from itertools import product
from hashlib import sha256
from pathlib import Path
import json,sys
def require(ok,detail):
    if not ok:raise ValueError(detail)
def frac(x):return str(x)
raw=Path(sys.argv[1]).read_bytes()
h=sha256(raw).hexdigest()
require(h=="56078de1c0d8a693c2e109e4df342e2110f235e361078d513edba8a393144849","source identity")
prediction=json.loads(Path(sys.argv[2]).read_bytes())
rows=[]
for item in json.loads(raw)["rows"]:
    require(item["count"]=="1","base counts")
    x=tuple(int(v[0]) for v in item["source_states"])
    rows.append((x,int(item["target_state"][0])))
labels=sorted(set(t for _,t in rows));states=sorted(set(x for x,_ in rows))
require(len(rows)==9 and labels==[1,2,3] and len(states)==7,"law dimensions")
def code(x):
    return sum((value==0)*(2**i) for i,value in enumerate(x))
patterns=range(8)
def accepts(f,m):
    return (f>>m)&1
rules=[f for f in range(256) if not accepts(f,0) and accepts(f,7) and all(not accepts(f,m) or accepts(f,n) for m,n in product(patterns,repeat=2) if (m&n)==m)]
pairs=list(product(rules,repeat=2))
true={(f,g) for f,g in pairs if all(accepts(f,m)<=accepts(g,m) for m in patterns)}
key=lambda pair:str(pair[0])+"/"+str(pair[1])
def joint(e):
    vals={(s,t):Q(0) for s,t in product(states,labels)}
    for original,t0 in rows:
        vals[original,t0]+=(1-e)/len(rows)
        for _,t1 in rows:
            vals[original,t1]+=e/(len(rows)**2)
    require(sum(vals.values())==1,"normalized matrix")
    return vals
def profiles(e):
    raw=joint(e)
    return {f:tuple(sum(raw[s,t] for s in states if accepts(f,code(s))) for t in labels) for f in rules}
start,end=profiles(Q(0)),profiles(Q(1))
cuts={Q(0),Q(1)}
for f,g in pairs:
    for t in range(len(labels)):
        d=start[f][t]-start[g][t];z=end[f][t]-end[g][t]
        if d!=z:
            zero=d/(d-z)
            if 0<zero<1:cuts.add(zero)
cs=sorted(cuts)
check_at=sorted(set(cs)|{(a+b)/2 for a,b in zip(cs,cs[1:])})
new_at={};old=set()
for e in check_at:
    pr=profiles(e)
    recorded={pair for pair in pairs if all(a<=b for a,b in zip(pr[pair[0]],pr[pair[1]],strict=True))}
    require(true<=recorded,"lost guaranteed comparisons")
    added=recorded-true
    require(old<=added,"nonmonotone spurious inclusions")
    for item in added-old:
        require(e in cuts,"change first detected in interval interior")
        new_at[item]=frac(e)
    for f,g in pairs:
        if (f,g) in true:continue
        reported=prediction["fails_from"].get(key((f,g)))
        require(((f,g) in added)==(reported is not None and e>=Q(reported)),("false inclusion",e,f,g,reported))
    old=added
require(set(prediction)=={"subject_sha256","rule_truth_codes","true_inclusions","fails_from","first_boundary_example","margin_zero_to_one"},"candidate fields")
require(prediction["subject_sha256"]==h and prediction["rule_truth_codes"]==rules and sorted(prediction["true_inclusions"])==sorted(key(x) for x in true),"bound actual order")
require(prediction["fails_from"]=={key(k):v for k,v in new_at.items()},"complete exact change set")
a,b=prediction["first_boundary_example"]
require((a,b) in new_at and Q(new_at[(a,b)])==min(map(Q,new_at.values())),"original rule names at earliest loss")
def oracle_margin(e):
    pr=profiles(e)
    return min(max(a-b for a,b in zip(pr[f],pr[g],strict=True)) for f,g in set(pairs)-true)
# For this path each pair's three slopes share one common value at e=1.
# Thus the upper envelope within a pair is the affine segment from its
# initial maximum difference to that common value. Check every intersection
# of those affine lines including ones where no comparison changes sign.
lines={}
for f,g in set(pairs)-true:
    initial=max(a-b for a,b in zip(start[f],start[g],strict=True))
    final={a-b for a,b in zip(end[f],end[g],strict=True)}
    require(len(final)==1,"expected equal terminal targets")
    lines[(initial,final.pop())]=True
mcuts={Q(0),Q(1)}
for (a,z),(b,y) in product(lines,repeat=2):
    if (z-a)!=(y-b):
        x=(b-a)/((z-a)-(y-b))
        if 0<x<1:mcuts.add(x)
m0,m1=map(Q,prediction["margin_zero_to_one"])
for x in sorted(mcuts):
    require(oracle_margin(x)==m0+(m1-m0)*x,("uniform minimum affine claim",x))
print(json.dumps(dict(rules=len(rules),pairs=len(pairs),genuine=len(true),extra_at_one=len(old),label_comparison_cells=len(check_at),margin_intersection_endpoints=len(mcuts),distinct_affine_margins=len(lines),changes=sorted(set(new_at.values()),key=Q),source=h,judged=sha256(Path(sys.argv[2]).read_bytes()).hexdigest()),sort_keys=True))
