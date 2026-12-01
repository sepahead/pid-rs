"""Check the finite known-component bound and a range of alternative original laws."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

def need(test, message):
    if not test: raise ValueError(message)

def main():
    original = Path(__file__).with_name("nine-rows.json").read_bytes()
    need(sha256(original).hexdigest()=="56078de1c0d8a693c2e109e4df342e2110f235e361078d513edba8a393144849","original records")
    rows=json.loads(original)["rows"]
    pairs=[("".join(s[0] for s in row["source_states"]),row["target_state"][0]) for row in rows]
    counts=Counter(pairs);sources=Counter(s for s,t in pairs);targets=Counter(t for s,t in pairs)
    n=len(pairs)
    keys=list(product(sorted(sources),sorted(targets)))
    clean={k:Fraction(counts[k],n) for k in keys}
    background={(s,t):Fraction(sources[s]*targets[t],n*n) for s,t in keys}
    result={}
    for rate in [Fraction(0),Fraction(1,2),Fraction(3,5),Fraction(3,4),Fraction(1)]:
        observed={k:(1-rate)*clean[k]+rate*background[k] for k in keys}
        upper=min(observed[k]/background[k] for k in keys)
        need(upper==rate and sum(observed.values())==1,"missing clean cells identify the maximum for this design")
        samples={Fraction(0),upper/2}
        if upper<1: samples.add(upper)
        valid=[]
        for possible in sorted(samples):
            pre={k:(observed[k]-possible*background[k])/(1-possible) for k in keys}
            need(min(pre.values())>=0 and sum(pre.values())==1,"feasible law")
            for key in keys: need((1-possible)*pre[key]+possible*background[key]==observed[key],"forward check")
            for s in sources:need(sum(v for (x,t),v in pre.items() if x==s)==Fraction(sources[s],n),"source marginal")
            for t in targets:need(sum(v for (x,y),v in pre.items() if y==t)==Fraction(targets[t],n),"target marginal")
            valid.append(str(possible))
        impossible = (1+upper)/2 if upper<1 else None
        if impossible is not None:
            need(any(observed[k]-impossible*background[k]<0 for k in keys),"inadmissible rate")
        else:
            need(observed==background and clean!=background,"complete replacement with different original joint")
        result[str(rate)]=dict(upper=str(upper),observed_011_2=str(observed["011","2"]),product_011_2=str(background["011","2"]),
                               candidate_originals_checked=valid,negative_cell_at=str(impossible) if impossible is not None else None)
    need(result["3/5"]["observed_011_2"]=="1/45","worked cell")
    print(json.dumps(result,sort_keys=True,indent=2))

if __name__=="__main__":
    main()
