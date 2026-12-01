"""Independent count and order calculation on the four selected canonical input files."""
from fractions import Fraction
from itertools import combinations
from math import prod
from hashlib import sha256
from pathlib import Path
import json,sys

path=Path(sys.argv[1]);target=json.loads((path/'checked.json').read_bytes());answer={}
groups=range(1,8)
rules=[r for k in range(1,8) for r in combinations(groups,k)
       if all(a & b not in (a,b) for a,b in combinations(r,2))]
lower=[[q for q in rules if q!=r and all(any(x & y==x for x in q) for y in r)] for r in rules]
def inv(values):
    atoms={}
    for k in sorted(range(18),key=lambda idx:len(lower[idx])):
        atoms[rules[k]]=values[k]/prod(atoms[j] for j in lower[k])
    return [atoms[r] for r in rules]

def obtain(rows):
    obs=[]
    for row in rows:
        obs.extend([(row['source_states'],row['target_state'])]*int(row['count']))
    n=len(obs); positive=[];negative=[]
    for rule in rules:
        inc,dec=Fraction(1),Fraction(1)
        for z,t in obs:
            def selected(source):
                return any(all(source[j]==z[j] for j in range(3) if mask & (1<<j)) for mask in rule)
            matching=[y for x,y in obs if selected(x)]
            u=len(matching);v=sum(y==t for y in matching);h=sum(y==t for _,y in obs)
            inc*=Fraction(n,u);dec*=Fraction(h,v)
        positive.append(inc);negative.append(dec)
    signed=[x/y for x,y in zip(positive,negative,strict=True)]
    return [x for a in (positive,negative,signed,inv(positive),inv(negative),inv(signed)) for x in a]

for name,truth in target.items():
    word=(path/(name+'.json')).read_bytes();rows=json.loads(word)['rows'];values=obtain(rows)
    if list(map(str,values))!=truth['products']:raise ValueError(name)
    if sum(int(r['count']) for r in rows)!=truth['N']:raise ValueError('total')
    answer[name]={'compared':len(values),'word':sha256(word).hexdigest()}
    if name=='copy':
        repeated=[dict(r,count=str(2*int(r['count']))) for r in rows]
        doubled=obtain(repeated)
        if not all(x*x==y for x,y in zip(values,doubled,strict=True)):raise ValueError('doubling')
        if doubled[:18]!=[16]*18:raise ValueError('fair copy growth')
        answer[name]['two_copies_of_each_outcome_all_informative_cumulatives']=16
print(json.dumps(answer,indent=2,sort_keys=True))
