"""Test the minimum empirical sample on all positive eight-cell source tables through N=16."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from math import comb, gcd, prod
from pathlib import Path
import json,runpy
def need(x,msg):
    if not x:raise ValueError(msg)
def minimum(n):
    @lru_cache(None)
    def solve(k,threshold):
        if k==0:return (1,()) if threshold<=1 else (float('inf'),())
        candidates=[]
        for a in range(1,threshold+1):
            v,r=solve(k-1,(threshold+a-1)//a)
            candidates.append(((a+1)*v,(a,)+r))
        return min(candidates)
    return solve(n,comb(n,n//2))
cells=list(product((0,1),repeat=3))
def factorizes(counts):
    total=sum(counts)
    margins=[{b:sum(w for s,w in zip(cells,counts) if s[i]==b) for b in (0,1)} for i in range(3)]
    return all(w*total**2==prod(m[v] for m,v in zip(margins,s)) for s,w in zip(cells,counts))
def all_three_source_counts():
    by_N={}
    for N in range(8,17):
        eligible=[]
        for divs in combinations(range(1,N),7):
            breaks=(0,)+divs+(N,);ns=tuple(h-l for l,h in zip(breaks,breaks[1:]))
            if factorizes(ns):eligible.append(ns)
        rational=set()
        choices=[(a,b) for a in range(1,N) for b in range(1,N) if gcd(a,b)==1 and (a+b)*4<=N]
        for odds in product(choices,repeat=3):
            den=prod(a+b for a,b in odds)
            if N%den==0:rational.add(tuple((N//den)*prod(pair[v] for pair,v in zip(odds,s)) for s in cells))
        need(set(eligible)==rational,'odds closure versus positive cell compositions')
        eligible_query=[a for a in eligible if a[0]>=3]
        need(bool(eligible_query)==(N==16),'least N for three anchors')
        by_N[N]={'positive_compositions':comb(N-1,7),'empirical_product_tables':len(eligible),'eligible_query_tables':eligible_query}
    return by_N
def check_word(wire):
    tup=lambda s:tuple((v,) for v in s)
    original=[('000','1'),('000','2'),('000','3'),('001','1'),('010','3'),('011','1'),('100','2'),('101','2'),('110','3'),('111','1')]
    rows=tuple(sorted((tup(s+t),1 if s=='000' or s[0]=='1' else 3) for s,t in original))
    raw=wire['encode'](rows);parsed=wire['decode'](raw);need(parsed==rows and wire['encode'](parsed)==raw,'actual wire equality')
    vals={(tuple(int(x[0]) for x in key[:3]),key[3][0]):w for key,w in parsed}
    source=Counter()
    for (s,t),w in vals.items():source[s]+=w
    counts=[source[s] for s in cells];need(sum(counts)==16 and factorizes(counts),'16 observations from exactly independent binary sources')
    labels=sorted({t for s,t in vals})
    matches=lambda s:sum((v==0)<<i for i,v in enumerate(s))
    independent_truth=lambda r,a:bool((r>>a)&1)
    def monotone(r):
        return all(not independent_truth(r,a) or independent_truth(r,a|1<<i) for a in range(8) for i in range(3))
    rules=[r for r in range(128,256,2) if monotone(r)]
    profiles={r:tuple(sum(w for (s,g),w in vals.items() if t==g and independent_truth(r,matches(s))) for t in labels) for r in rules}
    positives=0
    for a,b in product(rules,repeat=2):
        implies=(a&~b)==0;counts_order=all(x<=y for x,y in zip(profiles[a],profiles[b]))
        need(implies==counts_order,'logical versus count comparison');positives+=implies
    need(len(rules)==18 and positives==129,'full registry')
    zero=(0,0,0)
    without_anchor=dict(vals);del without_anchor[zero,'2']
    without_empty=dict(vals);del without_empty[(1,1,1),'1']
    biased=counts.copy();biased[-1]+=1
    need(sum((zero,t) in without_anchor for t in labels)==2,'one anchor absent')
    need(len({s for s,t in without_empty})==7,'all-mismatch key absent')
    need(not factorizes(biased),'changed one source marginal cell')
    return raw,{'total':sum(counts),'joint_keys':len(vals),'counts_in_lex_binary_source_order':counts,'profiles':profiles,'true_comparisons':positives,'false_comparisons':324-positives,'anchors':labels,'controls':3}
def main():
    ap=ArgumentParser();ap.add_argument('wire',type=Path);ap.add_argument('--save-encoded-word',type=Path);a=ap.parse_args()
    contract=json.loads(Path(__file__).with_name('MEASURE-FIRST.json').read_bytes())
    need(sha256(a.wire.read_bytes()).hexdigest()==contract['wire_sha256'],'registered original reference')
    raw,case=check_word(runpy.run_path(str(a.wire)))
    if a.save_encoded_word:
        if a.save_encoded_word.exists():need(a.save_encoded_word.read_bytes()==raw,'existing exact word')
        else:
            with a.save_encoded_word.open('xb') as f:f.write(raw)
    opt={n:minimum(n) for n in range(2,11)}
    for n in (2,3,4):
        w=comb(n,n//2);brute=min(prod(a+1 for a in v) for v in combinations_with_replacement(range(1,w+1),n) if prod(v)>=w)
        need(brute==opt[n][0],'independent bounded minimization')
    out={'all_positive_three_bit_compositions':all_three_source_counts(),'canonical_bytes':len(raw),'canonical_sha256':sha256(raw).hexdigest(),'fixed_three_bit_example':case,'minima_and_one_odds_numerator_vector':opt,'wire_reference_sha256':contract['wire_sha256']}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()
