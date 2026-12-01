"""Finite comparison of two positive-product realizations on the same earlier Boolean chain covers."""
from collections import Counter
from itertools import chain
from math import comb,prod
from pathlib import Path
import copy,json


def require(c,m):
    if not c:raise ValueError(m)


def orders(n,partition):
    end=2**n-1
    source=list(chain.from_iterable(partition))
    require(sorted(source)==list(range(1,end)),"cover every proper pattern once")
    require(len(partition)==comb(n,n//2),"original Boolean width")
    result=[]
    for seq in partition:
        sofar=0
        axes=[]
        for element in [*seq,end]:
            require(element!=sofar and element&sofar==sofar,"strictly nested patterns")
            axes.extend(i for i in range(n) if ((element^sofar)>>i)&1)
            sofar=element
        require(sorted(axes)==list(range(n)),"complete coordinate permutation")
        result.append(axes)
    return result


def accepted_rules(n):
    size=2**n
    end=size-1
    local=[(p,p|(1<<j)) for p in range(size) for j in range(n) if not (p>>j)&1]
    return [f for f in range(1<<(size-1),1<<size,2)
            if all(not f>>p&1 or f>>q&1 for p,q in local)]


def input_weights(name,perm):
    n=len(perm)
    if name=="binary-index":
        pairs=[(1,2**(2**(n-1-j))) for j in range(n)]
    else:
        pairs=[(2**(2**j)-1,1) for j in range(n)]
    return [prod(pair[(p>>idx)&1] for idx,pair in zip(perm,pairs,strict=True))
            for p in range(1<<n)]


def fields(n,rules,permutations,law):
    profiles=[]
    zs=[]
    for ix,perm in enumerate(permutations):
        weights=input_weights(law,perm)
        total=sum(weights)
        marg=[[sum(w for p,w in enumerate(weights) if ((p>>j)&1)==bit) for bit in (0,1)] for j in range(n)]
        require(all(w>0 and w*total**(n-1)==prod(m[(p>>j)&1] for j,m in enumerate(marg))
                    for p,w in enumerate(weights)),"exact source factorization at each pattern")
        require(total==((2**(2**n)-1) if law=="binary-index" else 2**(2**n-1)),"expected exact normalizer")
        # Relative weight w occurs at each of two independent target labels. It is V at one target.
        zs.append(2*total)
        profiles.append([sum(w for p,w in enumerate(weights) if (f>>p)&1) for f in rules])
    counttrue=countfalse=0
    losses=[0]*len(profiles)
    margin=None
    for i,f in enumerate(rules):
        for j,g in enumerate(rules):
            truth=(f&~g)==0
            diff=[a[i]-a[j] for a in profiles]
            observed=max(diff)<=0
            require(observed==truth,"the product laws do not return the original event inclusion")
            if truth:
                counttrue+=1
            else:
                countfalse+=1
                upper=max(diff)
                margin=upper if margin is None else min(margin,upper)
                wins=[ix for ix,v in enumerate(diff) if v>0]
                if len(wins)==1:losses[wins[0]]+=1
    require(all(v>0 for v in losses),"deleting an allegedly indispensable field kept every comparison")
    return {"keys_per_table":1<<(n+1),"observations_per_table":zs,"true":counttrue,"false":countfalse,
            "reversals_lost_by_one_deletion":losses,"least_positive_best-target-count-margin":margin}


def main():
    parts=json.loads(Path(__file__).with_name('partitions.json').read_bytes())
    result={}
    for s,c in sorted(parts.items()):
        n=int(s);perms=orders(n,c);rules=accepted_rules(n)
        result[s]={"rule_count":len(rules),"separate_distributions":len(perms),
                   "laws":{law:fields(n,rules,perms,law) for law in ("binary-index","decreasing-probabilities")}}
    require(sum(v['rule_count']**2 for v in result.values())==27896,"wrong finite rule domain")
    controls=[]
    for name,altered,msg in [
        ('duplicate chain',parts['3'][:-1]+[parts['3'][0]],'cover every proper pattern once'),
        ('missing pattern',[parts['3'][0][1:],*parts['3'][1:]],'cover every proper pattern once'),
        ('opposed pair',[[parts['3'][0][1],parts['3'][0][0]],*parts['3'][1:]],'strictly nested patterns')]:
        try:orders(3,altered)
        except ValueError as e:
            require(str(e)==msg,"unexpected adverse rejection");controls.append(name)
        else:raise ValueError("bad source partition accepted")
    try:fields(3,accepted_rules(3),[[0,1,2]]*3,'binary-index')
    except ValueError as e:
        require(str(e)=='the product laws do not return the original event inclusion','unexpected bad product outcome')
        controls.append('three repetitions of one product distribution')
    else:raise ValueError("wrong product selector accepted all comparisons")
    print(json.dumps({'n':result,'controls':controls},indent=2,sort_keys=True))


if __name__=='__main__':main()
