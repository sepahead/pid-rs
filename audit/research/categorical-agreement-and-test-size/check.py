"""Exact examples for categorical source matches. Run with ordinary Python or python -O."""
from fractions import Fraction
from itertools import product
from math import prod
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def agrees(state, reference):
    return sum(1 << i for i, (s, r) in enumerate(zip(state, reference, strict=True)) if s == r)


def increasing_rules(n):
    # A bit at offset m gives membership of agreement pattern m.
    masks = range(1 << n)
    full = (1 << n) - 1
    rules = []
    for middle in range(1 << (full - 1)):
        rule = (middle << 1) | (1 << full)
        if all(not (rule >> a & 1) or rule >> (a | (1 << i)) & 1 for a in masks for i in range(n)):
            rules.append(rule)
    return rules


def counts(table, query, rule):
    names = sorted({t for s, t, weight in table})
    return tuple(sum(w for s,t,w in table if t == target and rule >> agrees(s,query) & 1) for target in names)


def order_test(table, query, rules):
    profiles = [counts(table,query,r) for r in rules]
    yes = no = false_yes = false_no = 0
    for i,r in enumerate(rules):
        for j,s in enumerate(rules):
            logical = (r & ~s) == 0
            observed = all(a <= b for a,b in zip(profiles[i],profiles[j],strict=True))
            yes += logical
            no += not logical
            false_yes += observed and not logical
            false_no += logical and not observed
    return dict(true_inclusions=yes,failed_inclusions=no,extra=false_yes,lost=false_no)


def independent(table):
    n=len(table[0][0])
    N=sum(w for s,t,w in table)
    match=[sum(w for s,t,w in table if s[i] == 0) for i in range(n)]
    return all(N**(n-1)*sum(w for s,t,w in table if s==x) ==
               prod(match[i] if x[i]==0 else N-match[i] for i in range(n))
               for x in product((0,1),repeat=n))


def construct(fair):
    table=[]
    target_by_pattern={0:"a",1:"a",3:"a",2:"b",6:"b",4:"c",5:"c"}
    for s in product((0,1),repeat=3):
        pattern=agrees(s,(0,0,0))
        if pattern == 7:
            table.extend((s,target,1) for target in "abc")
        else:
            table.append((s,target_by_pattern[pattern],3 if fair or s[0]==0 else 1))
    return table


def three_source_minimum():
    # Enumerate the three exact one-dimensional marginals for each possible total.
    # Every product distribution with these marginals has only one possible set of cell counts.
    possible={}
    candidates=0
    for N in range(1,17):
        by_total=[]
        for nums in product(range(1,N),repeat=3):
            candidates+=1
            if prod(nums) < 3*N*N:
                continue
            factors=tuple((v,N-v) for v in nums)
            if all(prod(f)% (N*N) == 0 for f in product(*factors)):
                by_total.append(nums)
        possible[N]=by_total
    require(all(not possible[N] for N in range(1,16)),"smaller product table")
    require(sorted(possible[16])==[(8,8,12),(8,12,8),(12,8,8)],"16-case margins")
    return dict(marginal_triples=candidates,first_total=16,marginals_at_minimum=possible[16])


def neutral(table,query,rules):
    names=sorted({t for s,t,w in table})
    p=[sum(w for s,t,w in table if t==v) for v in names]
    N=sum(p)
    profiles=[]
    for r in rules:
        v=counts(table,query,r)
        u=sum(v)
        profiles.append([Fraction(N*cell,u*total) if u else None for cell,total in zip(v,p,strict=True)])
    return profiles


def run():
    q=(0,0,0)
    rules=increasing_rules(3)
    require(len(rules)==18,"rule enumeration")
    examples={}
    for name,fair,total in [("independent",False,16),("independent_and_fair",True,24)]:
        tab=construct(fair)
        ords=order_test(tab,q,rules)
        require(ords==dict(true_inclusions=129,failed_inclusions=195,extra=0,lost=0),name)
        require(len(tab)==10 and sum(w for s,t,w in tab)==total and independent(tab),name)
        examples[name]=dict(total=total,keys=tab,**ords)
    toy=[(q,"a",1),(q,"b",1),((1,0,0),"a",1),((2,0,0),"b",1)]
    zz=neutral(toy,q,rules)
    require(all(row==[1,1] for row in zz),"all target and rule factors should be one")
    require(counts(toy,q,1<<7)==(1,1),"reference mass")
    miss=(1,1,1)
    three=[(q,"a",2),(q,"b",3),(q,"c",1),(miss,"a",2),(miss,"b",1),(miss,"c",3)]
    other=neutral(three,q,rules)
    require(all(row==[1,Fraction(3,2),Fraction(1,2)] for row in other),"one neutral target")
    # Keep all source marginals; put target independence in the law.
    witness=construct(False)
    labels=sorted({t for s,t,w in witness})
    tuple_counts={s:sum(w for v,t,w in witness if v==s) for s,_,_ in witness}
    label_counts={t:sum(w for s,u,w in witness if u==t) for t in labels}
    rank_one=[(s,t,a*b) for s,a in tuple_counts.items() for t,b in label_counts.items()]
    collapsed=order_test(rank_one,q,rules)
    require(collapsed["extra"]>0 and collapsed["lost"]==0,"failed target-independence control")
    # Exclude the shortcut that checks single sources only: the uniform XOR table.
    xor=[(s,s[0]^s[1],1) for s in product((0,1),repeat=3)]
    singles=[sum(1<<m for m in range(8) if m & (1<<i)) for i in range(3)]
    require(all(near==[1,1] for near in neutral(xor,q,singles)),"XOR marginals")
    require(neutral(xor,q,[1<<7])[0]==[2,0],"XOR joint event")
    return dict(rule_count=len(rules),tables=examples,exhaustive_marginal_test=three_source_minimum(),
                zero_factors=sum(len(row) for row in zz),three_target_factors=["1","3/2","1/2"],
                target_independence_control=collapsed,xor_full_match_factors=[2,0])


if __name__=="__main__":
    result=run()
    print(json.dumps(result,indent=2,sort_keys=True))
