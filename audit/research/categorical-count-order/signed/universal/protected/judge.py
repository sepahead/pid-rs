"""Read six exact three-row words and check every pair of original source rules."""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import runpy
import sys

def require(condition,reason):
    if not condition:raise ValueError(reason)

def check(contract,paths):
    required={"original/wire.py":"de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608",
              "reference.py":"d5cba9a8686562669e64a13196e4613f26dc43cab39d4c275ba367c3270b2a3f",
              "original/arithmetic.py":"b8e01525e86297b370b845c0d63be5a21b1bcccc702c9d172a9af3664cc9f6e2"}
    for name,h in required.items():
        require(sha256((contract/name).read_bytes()).hexdigest()==h,name)
    wire=runpy.run_path(str(contract/"original/wire.py"))
    ref=runpy.run_path(str(contract/"reference.py"))
    arithmetic=runpy.run_path(str(contract/"original/arithmetic.py"))
    families=ref["FAMILIES"]
    require(arithmetic["lattice"]()[0]==families and len(families)==18,"original registry")
    proper=set(paths.glob("*.json"))
    require(len(proper)==6 and proper=={paths/f"pattern-{i}.json" for i in range(1,7)},"six registered inputs")
    query=[tuple((v,) for v in ("0","0","0",y)) for y in ("a","b")]
    allpairs=list(combinations(range(len(families)),2))
    witnesses={i:[] for i in allpairs}
    actual_rows={}
    allguards=0
    for pmask in range(1,7):
        word=(paths/f"pattern-{pmask}.json").read_bytes()
        rows=wire["decode"](word)
        require(wire["encode"](rows)==word and len(word)==381,"exact grammar return")
        typed,total,_=arithmetic["typed_rows"](json.loads(word)["rows"])
        require(tuple(typed)==rows and total==3 and len(rows)==3, "original arithmetic input")
        table=dict(rows)
        require(all(table[q]==1 for q in query) and len(set(k[:3] for k in table))==2,"two shared anchors")
        third,=set(table)-set(query)
        actual=sum((third[j]==query[0][j])<<j for j in range(3))
        require(actual==pmask and third[3]==("a",) and table[third]==1,"separating pattern")
        values=[]
        for family in families:
            pair=[]
            accepted=any(all(third[j]==query[0][j] for j in range(3) if branch&(1<<j)) for branch in family)
            for i,q in enumerate(query):
                counts=ref["concrete"](rows,q,family)
                require(tuple(ref["direct"](rows,q,family))==counts,"independent four-count route")
                n,u,t,v=counts
                require(min(n,u,t,v)>0,"both real logarithms")
                ratio=Fraction(n*v,u*t)
                require(ratio==(Fraction(1) if accepted else (Fraction(3,4),Fraction(3,2))[i]), "oriented signed exponential")
                pair.append(ratio)
                allguards+=1
            values.append(pair)
        applicable=0
        for i,j in allpairs:
            da=values[i][0]-values[j][0]
            db=values[i][1]-values[j][1]
            separate=any(pmask & m==m for m in families[i])!=any(pmask & m==m for m in families[j])
            require((da*db<0)==separate and (da==db==0)==(not separate),"pairwise crossing and complete ties")
            if separate:
                witnesses[(i,j)].append(pmask)
                applicable+=1
        actual_rows[str(pmask)]=dict(sha256=sha256(word).hexdigest(),length=len(word),joint_keys=len(rows),crossing_unordered_pairs=applicable,
                                    exponential_profiles=[[[v.numerator,v.denominator] for v in pair] for pair in values])
    require(all(witnesses.values()),"every distinct pair has both signs")
    for pattern in range(1,7):
        require(any(v==[pattern] for v in witnesses.values()),"each pattern is indispensable in this suite")
    anchors={}
    for a,b in [(1,1),(2,5),(7,3)]:
        rows=tuple(zip(query,(a,b)))
        for q in query:
            for family in families:
                n,u,t,v=ref["concrete"](rows,q,family)
                require(n*v==u*t and min(n,u,t,v)>0,"two-anchor example")
        anchors[f"{a}+{b}"]=2*len(families)
    summary=dict(sources=required,files=actual_rows,all_unordered_pairs=len(witnesses),ordered_unequal_pairs=2*len(witnesses),
                 positive_four_count_calls=allguards,finite_anchor_controls=anchors,
                 separators_by_pair={str(i)+","+str(j):v for (i,j),v in witnesses.items()})
    print(json.dumps(summary,sort_keys=True,indent=2))

if __name__=="__main__":
    check(Path(sys.argv[1]),Path(sys.argv[2]))
