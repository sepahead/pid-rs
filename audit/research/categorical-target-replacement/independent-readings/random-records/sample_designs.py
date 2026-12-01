"""Exact finite checks for retained target labels and independent sampling of original keys."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import comb
from pathlib import Path
import json
import sys

def require(ok, detail):
    if not ok:
        raise ValueError(detail)

def permitted_rules():
    # A truth value for each of the eight sets of matching binary coordinates.
    result=[]
    for middle in product((0,1), repeat=6):
        values=(0,*middle,1)
        if all(values[x]<=values[y] for x in range(8) for y in range(8) if x&y==x):
            result.append(values)
    require(len(result)==18,'three-source registry size')
    return result

def original_word(raw):
    obj=json.loads(raw)
    require(obj['sources']==3, 'three source readings')
    labels=sorted({r['target_state'][0] for r in obj['rows']})
    anchors=[]; proper=[]
    for r in obj['rows']:
        require(r['count']=='1' and len(r['source_states'])==3 and all(x in (['0'],['1']) for x in r['source_states']), 'nine binary unit counts')
        target=labels.index(r['target_state'][0]);mask=sum(1<<i for i,item in enumerate(r['source_states']) if item==['0'])
        if mask==7: anchors.append(target)
        else: proper.append((mask,target))
    require(len(labels)==3 and sorted(anchors)==[0,1,2] and sorted(m for m,_ in proper)==list(range(1,7)), 'three required queries and six proper masks')
    return tuple(anchors), sorted(proper)

def counts(rules, rows):
    return [tuple(sum(f[mask]*weight for mask,t,weight in rows if t==j) for j in range(3)) for f in rules]

def comparisons(profiles):
    return {(i,j) for i,a in enumerate(profiles) for j,b in enumerate(profiles) if all(u<=v for u,v in zip(a,b))}

def mass(dist, n, e):
    a=1-2*e/3;b=e/3
    return sum(c*a**(n-k)*b**k for k,c in dist.items())

def sample_coupon():
    # Paths ending with k distinct keys after m ordered draws from nine unit keys.
    paths=[1]+[0]*9
    first={};sample={}
    for m in range(81):
        independent=sum((-1)**j*comb(9,j)*(9-j)**m for j in range(10))
        require(independent==paths[9] and sum(paths)==9**m,('two exact occupancy counts',m))
        probability=Fraction(paths[9],9**m)
        for level in [Fraction(9,10),Fraction(19,20),Fraction(99,100)]:
            if probability>=level:
                first.setdefault(str(level),m)
        if m in (0,8,9,37,38,43,44,57,58,80):
            sample[str(m)]=str(probability)
        paths=[n*paths[n]+(10-n)*paths[n-1] if n else 0 for n in range(10)]
    return {'first_draw_counts':first,'checkpoints':sample,'checked_from_zero_through':80}

def check_word(raw):
    anchors,proper=original_word(raw);original=tuple(t for _,t in proper)
    rules=permitted_rules();order=comparisons(rules);good_anchors=Counter();good_proper=Counter()
    anchor_assignments=list(product(range(3),repeat=3))
    for assignment in anchor_assignments:
        if len(set(assignment))==3:good_anchors[sum(t!=s for t,s in zip(anchors,assignment))]+=1
    iterations=0
    for assignment in product(range(3),repeat=6):
        bins=[[] for _ in range(3)]
        candidate=[(7,t,1) for t in range(3)]
        for (mask,_),target in zip(proper,assignment):
            candidate.append((mask,target,1));bins[target].append(mask)
        chain=all(all((u&v) in (u,v) for u,v in combinations(items,2)) for items in bins)
        exact=comparisons(counts(rules,candidate))==order
        require(chain==exact, ('all 324 comparisons and the chain condition',assignment))
        if exact:good_proper[sum(t!=s for t,s in zip(original,assignment))]+=1
        iterations+=1
    distance=Counter()
    for a,ac in good_anchors.items():
        for p,pc in good_proper.items(): distance[a+p]+=ac*pc
    require(sum(good_anchors.values())==6 and sum(good_proper.values())==12 and sum(distance.values())==72, 'valid assignments')
    rates=[Fraction(0),Fraction(1,4),Fraction(1,2),Fraction(3,5),Fraction(3,4),Fraction(1)]
    exact_rates={}
    for e in rates:
        a=1-2*e/3;b=e/3
        A=a**3+3*a*b**2+2*b**3;B=a**6+2*a**3*b**3+6*a**2*b**4+3*b**6
        require((A,B,A*B)==(mass(good_anchors,3,e),mass(good_proper,6,e),mass(distance,9,e)),'formula '+str(e))
        exact_rates[str(e)]=str(A*B)
    support_checks={}
    original_rows=[(7,t,1) for t in anchors]+[(mask,t,1) for mask,t in proper]
    for i in range(9):
        kept=[r for j,r in enumerate(original_rows) if i!=j]
        occupied=len({t for m,t,n in kept if m==7 and n>0})
        false=len(comparisons(counts(rules,kept))-order)
        require(occupied<3 or false>0,('omitting any key must fail',i))
        support_checks[str(i)]=[occupied,false]
    weights=[1,3,2,5,7,11,13,17,19]
    require(comparisons(counts(rules,[(m,t,w) for (m,t,_),w in zip(original_rows,weights)]))==order,'arbitrary unequal positive repetitions')
    source_profile=counts(rules,original_rows);signed={}
    for e in rates:
        conditional=[tuple((1-e)*Fraction(v,sum(row))+e/3 for v in row) for row in source_profile]
        strict_both=0;equal=0
        for x,y in combinations(conditional,2):
            if x==y:equal+=1
            else:
                require(any(a>b for a,b in zip(x,y)) and any(a<b for a,b in zip(x,y)),'conditional normalization')
                strict_both+=1
        signed[str(e)]={'different_conditional_vectors':len(set(conditional)),'crossing_unordered_pairs':strict_both,'equal_unordered_pairs':equal}
    require(len({tuple(row.values()) for key,row in signed.items() if key!='1'})==1 and signed['1']['different_conditional_vectors']==1,'all e below one and the endpoint')
    all_proper_to_one={}
    for chosen in range(3):
        altered=[(m,t if m==7 else chosen,u) for m,t,u in original_rows]
        require(len({t for m,t,_ in altered if m==7})==3,'anchors preserved')
        all_proper_to_one[str(chosen)]=len(comparisons(counts(rules,altered))-order)
    return {'original_rule_pairs':324,'proper_assignments_compared':iterations,'anchor_assignments':len(anchor_assignments),'raw_assignments_covered':iterations*len(anchor_assignments),'allowed_anchor_hamming':dict(sorted(good_anchors.items())),'allowed_proper_hamming':dict(sorted(good_proper.items())),'valid_nine_rows_by_hamming_distance':[distance[i] for i in range(10)],'exact_success_rates':exact_rates,'signed_vectors_before_and_after':signed,'each_single_deleted_key':support_checks,'common_proper_target_false_positives':all_proper_to_one}

if __name__=='__main__':
    require(len(sys.argv)==3, 'two prior nine-row file paths')
    outputs={}
    for filename in sys.argv[1:]:
        raw=Path(filename).read_bytes()
        outputs[sha256(raw).hexdigest()]=check_word(raw)
    require(set(outputs)=={'56078de1c0d8a693c2e109e4df342e2110f235e361078d513edba8a393144849','31ba4252bac54b050abd5f2ec845e9256059b4c7b2e1e193f6218fcf2bb38508'} and len(set(json.dumps(v,sort_keys=True) for v in outputs.values()))==1,'two registered words return the same data')
    print(json.dumps({'two_registered_nine_row_files':outputs,'iid_original_support':sample_coupon()},sort_keys=True,indent=2))
