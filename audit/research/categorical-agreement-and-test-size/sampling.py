"""Counts for three distinct sampling designs. All probability arithmetic is rational."""
from fractions import Fraction
from itertools import product
from math import factorial
import json


def multiply(a,b):
    result=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j]+=x*y
    return result


def polynomial(terms):
    result=[]
    for factor,ex,ey in terms:
        row=[factor]
        for _ in range(ex):
            row=multiply(row,[1,2])
        for _ in range(ey):
            row=multiply(row,[1,-1])
        if len(result)<len(row):result.extend([0]*(len(row)-len(result)))
        for i,x in enumerate(row):result[i]+=x
    return result


def exact():
    anchors=polynomial([(1,3,0),(3,1,2),(2,0,3)])
    proper=polynomial([(1,6,0),(2,3,3),(6,2,4),(3,0,6)])
    coefs=multiply(anchors,proper)
    expected=[72,0,486,756,2673,2430,4833,5346,2187,900]
    if coefs!=expected or sum(coefs)!=3**9:raise ValueError("redraw polynomial")
    # A complete nine-draw test uses six distinct proper patterns of unit count and one full match per target.
    # Compare counts for all truth tables independently of the matching argument.
    rules=[m for m in range(128,256,2) if all(not(m>>v&1) or m>>(v|1<<i)&1 for v in range(8) for i in range(3))]
    failed=[(i,j) for i,f in enumerate(rules) for j,g in enumerate(rules) if f & ~g]
    assignments=[]
    for labels in product(range(3),repeat=6):
        counts=[[sum((rule>>mask)&1 for mask,name in enumerate(labels,1) if name==t) for t in range(3)] for rule in rules]
        if all(any(x>y for x,y in zip(counts[i],counts[j],strict=True)) for i,j in failed):
            assignments.append(labels)
    if len(assignments)!=12:raise ValueError("distinct nine-key multisets")
    one=Fraction(factorial(9),24**9)
    all_success=len(assignments)*one
    if one!=Fraction(35,254803968) or all_success!=Fraction(35,21233664):raise ValueError("full factorial population")
    # The original table assigns 3 observations to the full match and 1 to each proper pattern.
    independent_masses=[3+sum((f>>m)&1 for m in range(1,7)) for f in rules]
    extra=sum(independent_masses[i]<=independent_masses[j] for i,j in failed)
    s1=sum(1<<m for m in range(8) if m&1)
    s2=sum(1<<m for m in range(8) if m&2)
    if (extra,independent_masses[rules.index(s1)],independent_masses[rules.index(s2)])!=(60,6,6):raise ValueError("matched marginals")
    return dict(coefficients=coefs,successful_nine_key_assignments=len(assignments),
                full_factorial_one_multiset=str(one),full_factorial_any_complete_test=str(all_success),
                positive_factorial_cells=24,all_assignments_checked=3**6,matched_marginal_false_acceptances=extra)


if __name__=="__main__":
    print(json.dumps(exact(),indent=2,sort_keys=True))
