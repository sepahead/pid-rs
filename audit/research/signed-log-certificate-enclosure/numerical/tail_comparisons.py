"""Finite retrospective arithmetic checks of the published argument. No Lean code is emitted."""
from fractions import Fraction as F
from hashlib import sha256
import json

def need(ok, tag):
    if not ok:
        raise ValueError(tag)

def positive_power_tail(x,n):
    m=2*n+1
    return x**m/(m*(1-x*x))

def odds(u,n):
    return sum((u**(2*i+1)/(2*i+1) for i in range(n)),F(0))

def log_ref(x,n,terms=160):
    # log((1+x)/(1-x)) = -log(1-y) with y=2x/(1+x).
    y=2*x/(1+x)
    power=y
    s=F(0)
    for k in range(1,terms+1):
        s+=power/k
        power*=y
    low=s/2-odds(x,n)
    return low,low+power/(2*(terms+1)*(1-y))

def integ(x,n):
    # Integrate t^(2n) exactly on each half and bound the increasing reciprocal there.
    m=2*n+1
    p=(x/2)**m/m
    q=x**m/m-p
    first=1/(1-(x/2)**2)
    second=1/(1-x*x)
    return p+q*first,p*first+q*second

def ref_short(x,n,terms=6):
    # Explicit finite odd terms with a residual geometric ceiling.
    total=odds(x,n+terms)-odds(x,n)
    return total,total+positive_power_tail(x,n+terms)

def quantized(value):
    return str((value*10**18).numerator//(value*10**18).denominator)

def main():
    inputs=[F(0),F(1,17),F(1,3),F(1,2),F(3,4),F(15,16)]
    rows=[]
    for x in inputs:
        for n in (0,1,3,8):
            coeff=2*n+1
            ratios=[integ(x,n),log_ref(x,n),ref_short(x,n)]
            lo=max(p[0] for p in ratios);hi=min(p[1] for p in ratios)
            need(lo<=hi,'three independently evaluated enclosures disagree')
            first=x**coeff/coeff;up=positive_power_tail(x,n)
            if x:
                need(first<lo<=hi<up,'strict direct enclosures')
                need(integ(x,n)[0]>first and integ(x,n)[1]<up,'frozen half integral')
                need(ref_short(x,n)[0]>first and ref_short(x,n)[1]<up,'tail comparison')
            else:
                need(first==lo==hi==up==0 and all(pair==(0,0) for pair in ratios),'zero')
            exact_decrease=up-positive_power_tail(x,n+1)-first
            need(exact_decrease==2*x**(coeff+2)/(coeff*(coeff+2)*(1-x*x)),'discrete difference')
            enc=[f"{a.numerator}/{a.denominator},{b.numerator}/{b.denominator}" for a,b in ratios]
            rows.append({'argument':str(x),'n':n,'lower':str(first),'upper':str(up),
                         'crosschecked_lower_floor_at_1e18':quantized(lo),
                         'crosschecked_upper_floor_at_1e18':quantized(hi),
                         'exact_three_enclosures_sha256':sha256(('\n'.join(enc)+'\n').encode()).hexdigest()})
    wrong=F(1,2)**3/(4*(1-F(1,2)**2))
    two=odds(F(1,2),3)-odds(F(1,2),1)
    need(wrong==F(1,24) and two==F(23,480) and two>wrong,'wrong denominator')
    need(2*F(1,3)>positive_power_tail(F(1,3),0),'full log cannot use half bound')
    for n in (0,1,3,8):
        need(positive_power_tail(F(1,3),n)==F(3,8*(2*n+1)*9**n),'range endpoint')
    example=F(9,16); e=-1;r=example/F(2)**e
    need(r==F(9,8) and (r-1)/(r+1)==F(1,17),'range reduction')
    print(json.dumps({'fixed_rational_cases':len(rows),'first_two_terms_against_false_ceiling':[str(two),str(wrong)],
                      'rows':rows,'reference':'Independent all-power logarithm enclosure, split exact integral, shifted odd-power enclosure. Finite retrospective evaluation.'},sort_keys=True,indent=2))
if __name__=='__main__':
    main()
