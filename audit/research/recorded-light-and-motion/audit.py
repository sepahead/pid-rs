"""Independent prime-exponent reconstruction of the measured atoms and the fitted forecasts."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from functools import cache
from hashlib import sha256
import io
from itertools import combinations
import json
from pathlib import Path
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parent
ZIP = "a0db79ee96ea297c22458ac77a28fba20d41246e75d24b2655ca3ab624cc08fd"
CSV = "c090ee5c94b61762bfec9d22767864490b51030f98cca030f02822468db25d9c"
FINE, WIRE = 10**30, 10**12
FIT = ("2017/12/22","2017/12/23")


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def factor(n):
    check(type(n) is int and n>0,"positive integer factor required")
    return factors(n).copy()


@cache
def factors(n):
    e = Counter()
    p = 2
    while p*p <= n:
        while n % p == 0:
            n //= p
            e[p] += 1
        p = 3 if p == 2 else p+2
    if n>1:
        e[n]+=1
    return e


def add(total, term, coefficient=1):
    for p,v in term.items():
        total[p] += v*coefficient
        if total[p] == 0:
            del total[p]


def exp_ratio(n,d):
    v=factor(n)
    add(v,factor(d),-1)
    return v


def quotient(n,d):
    v=n.copy()
    add(v,d,-1)
    return v


def true_ratio(exponents):
    n=d=1
    for p,a in exponents.items():
        if a>0: n *= p**a
        else: d *= p**(-a)
    return n,d


def absolute_ratio(e):
    n,d=true_ratio(e)
    return e if n>=d else Counter({p:-v for p,v in e.items()})


def series(r):
    z=(r-1)/(r+1)
    check(0<=z<=Fraction(1,3),"prime logarithm normalization")
    power=z
    s=Fraction()
    for i in range(45):
        s+=2*power/(2*i+1)
        power*=z*z
    return s,s+2*power/(91*(1-z*z))


LOG_TWO=series(Fraction(2))


@cache
def log_prime(p):
    k=p.bit_length()-1
    lo,hi=series(Fraction(p,2**k))
    return (lo+k*LOG_TWO[0])*FINE//1, -(-(hi+k*LOG_TWO[1])*FINE//1)


def interval(e,n):
    if not e: return [0,0]
    l=h=0
    for p,v in e.items():
        a,b=log_prime(p)
        l += v*(a if v>0 else b)
        h += v*(b if v>0 else a)
    denom=FINE*n
    fl=l*WIRE//denom
    ce=-(-h*WIRE//denom)
    check(fl==h*WIRE//denom and ce==-(-l*WIRE//denom),"uncertain final interval")
    return [fl,ce]


def registry(n):
    patterns=range(1<<n)
    out={}
    for k in range(1,1<<n):
        for branches in combinations(range(1,1<<n),k):
            sets=[{i for i in range(n) if m & 1<<i} for m in branches]
            if any(x!=y and x<=y for x in sets for y in sets):
                continue
            out[branches]=frozenset(pattern for pattern in patterns
                                    if any(m & pattern == m for m in branches))
    return out


def lattice_values(data):
    n=len(next(iter(data)))-1
    accepted=registry(n)
    N=sum(data.values())
    target=Counter()
    for row,w in data.items(): target[row[-1]]+=w
    cumulative={}
    atoms={}
    for rule in sorted(accepted,key=lambda r:-len(accepted[r])):
        e=Counter()
        for anchor,w in data.items():
            u=v=0
            for compared,c in data.items():
                matches=sum(1<<j for j in range(n) if anchor[j]==compared[j])
                if matches in accepted[rule]:
                    u+=c
                    if anchor[-1]==compared[-1]:
                        v+=c
            check(v>=w and v<=u and u<=N,"observed event count")
            add(e,exp_ratio(N,u),w)
            add(e,exp_ratio(v,target[anchor[-1]]),w)
        cumulative[rule]=e.copy()
        for lower,atom in atoms.items():
            if accepted[lower]>accepted[rule]:
                add(e,atom,-1)
        atoms[rule]=e
    return cumulative,atoms


def reduce_table(data, key):
    counts=Counter()
    for row,w in data.items():
        counts[key(row)]+=w
    return counts


def public_key(node):
    return "+".join("".join(c for i,c in enumerate("XAB") if m & 1<<i) for m in node)


def named_values(data):
    N=sum(data.values())
    before,p=lattice_values(data)
    collapsed=reduce_table(data,lambda z:(z[0],0,0,z[-1]))
    after,q=lattice_values(collapsed)
    measured,atoms=lattice_values(reduce_table(data,lambda z:z[1:]))
    dif={r:quotient(p[r],q[r]) for r in p}
    D=Counter();L=Counter();H=Counter()
    for e in dif.values(): add(D,absolute_ratio(e))
    for e in atoms.values(): add(L,absolute_ratio(e))
    for w in reduce_table(data,lambda z:z[1:3]).values(): add(H,exp_ratio(N,w),w)
    I=measured[(3,)]
    lost=quotient(before[(7,)],after[(7,)])
    lower=L.copy();add(lower,absolute_ratio(quotient(lost,I)))
    upper=Counter();add(upper,H,4);add(upper,I,-1)
    shared=dif[(2,4)].copy();add(shared,dif[(1,2,4)])
    check(shared==atoms[(1,2)],"the sum of the two selected changes differs")
    ground={"H":H,"I":I,"lost":lost,"D":D,"L":L,"lower":lower,"upper":upper,
            "A_or_B":dif[(2,4)],"X_or_A_or_B":dif[(1,2,4)],"shared_sum":shared}
    report={"rows":N,"occupied_joint_cells":len(data),
            "light_on":sum(c for (x,a,b,t),c in data.items() if x)}
    report.update({k:interval(v,N) for k,v in ground.items()})
    full={public_key(r):[interval(v,N) for v in (p[r],q[r],dif[r])] for r in dif}
    powers={public_key(r):[dict(v) for v in (p[r],q[r],dif[r])] for r in dif}
    return report,full,{"count_products_for_named_outputs":ground,"before_after_change":powers}


def read_words(archive):
    check(sha256(archive.read_bytes()).hexdigest()==ZIP,"original ZIP")
    with ZipFile(archive) as z:raw=z.read("Occupancy_Estimation.csv")
    check(sha256(raw).hexdigest()==CSV,"original CSV")
    it=csv.reader(io.StringIO(raw.decode("ascii")))
    cols=next(it)
    ids=[cols.index(k) for k in ("Date","Time","S1_Light","S6_PIR","S7_PIR","Room_Occupancy_Count")]
    rows=[]
    prev=()
    for word in it:
        d,t,l,a,b,c=(word[i] for i in ids)
        check((d,t)>prev,"strict row order")
        prev=(d,t)
        light=Fraction(l);check(light>=0,"nonnegative light")
        row=(int(light!=0),int(a),int(b),int(c))
        check(row[1] in (0,1) and row[2] in (0,1) and row[3] in range(4),"decoded class")
        rows.append((d,row))
    return rows


def cell_pmf(count):
    return tuple(Fraction(2*v+1,2*sum(count)+4) for v in count)


def classify(count):
    probabilities=cell_pmf(count)
    return min(t for t,p in enumerate(probabilities) if p==max(probabilities))


def forecast(rows,fit):
    learned=[r for d,r in rows if d in fit]
    later=[r for d,r in rows if d not in fit]
    keys={"none":lambda z:0,"light":lambda z:z[0],"light_motion":lambda z:4*z[0]+2*z[1]+z[2]}
    models={}
    products={}
    for name,group in keys.items():
        values={"none":1,"light":2,"light_motion":8}[name]
        obs=[Counter((group(z),z[-1]) for z in part) for part in (learned,later)]
        tr,te=[[[count[g,t] for t in range(4)] for g in range(values)] for count in obs]
        p=[cell_pmf(c) for c in tr]
        guesses=[classify(c) for c in tr]
        loss=Counter();right=0
        for z in later:
            g,t=group(z),z[-1]
            prob=p[g][t]
            add(loss,exp_ratio(prob.denominator,prob.numerator))
            right+=guesses[g]==t
        missing=[g for g in range(values) if sum(tr[g])==0]
        models[name]={"train_counts":tr,"later_counts":te,"guesses":guesses,
                      "empty_train_groups":len(missing),
                      "later_rows_in_empty_train_groups":sum(sum(te[g]) for g in missing),
                      "correct":right,"mean_log_loss":interval(loss,len(later))}
        products[name]=loss
    ratio=quotient(products["light_motion"],products["light"])
    delta={"correct":models["light_motion"]["correct"]-models["light"]["correct"],
           "mean_log_loss":interval(ratio,len(later))}
    products["paired_ratio"]=ratio
    return models,delta,products


def produce(archive):
    rows=read_words(archive)
    date=Counter(d for d,_ in rows)
    check(list(date)[:2]==list(FIT),"training dates")
    fit=sum(date[d] for d in FIT);n=len(rows)
    result={"source_csv":CSV,"denominator":WIRE,"dates":dict(date),"fit_dates":list(FIT),
            "train":fit,"test":n-fit}
    details={};proof={}
    for label,group in (("whole",rows),("later",[(d,r) for d,r in rows if d not in FIT])):
        result[label],details[label],proof[label]=named_values(Counter(r for d,r in group))
    result["forecasts"],result["change_light_motion_minus_light"],proof["forecast_products"]=forecast(rows,FIT)
    return result,details,proof,rows


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive",type=Path,default=ROOT/"data/uci864-original.zip")
    parser.add_argument("--powers",type=Path)
    parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    result,detail,proof,rows=produce(args.archive)
    selected=json.loads((ROOT/"RESULT.json").read_bytes())
    earlier=json.loads((ROOT/"DETAILS.json").read_bytes())
    check(result==selected,"whole source-bound summary differs")
    check(all(detail[s]==earlier[s]["nodes"] for s in ("whole","later")),"18-node values differ")
    adverse=[]
    if args.self_test:
        wrong=forecast(rows,tuple(list(result["dates"])[:3]))[0]
        check(wrong!=result["forecasts"],"wrong fit cutoff was accepted");adverse.append("third fit date")
        shuffled=[(FIT[0] if i<result["train"] else "other",r) for i,(_,r) in enumerate(rows[::2]+rows[1::2])]
        check(forecast(shuffled,FIT)[0]!=result["forecasts"],"reordered split accepted");adverse.append("reordered split")
        for word,expected in (([0,0,0,0],0),([1,2,2,0],1),([0,0,3,3],2)):
            check(classify(word)==expected,"least modal choice")
        check(cell_pmf([0]*4)==(Fraction(1,4),)*4,"unseen group")
        check(cell_pmf([1,0,0,0])[0]==Fraction(1,2),"fixed half-count")
        adverse.extend(["absent group with four classes","tied classes 1 and 2","tied classes 2 and 3","unit-count smoothing"])
        altered=[(d,(1,*r[1:])) for d,r in rows]
        check(forecast(altered,FIT)[0]["light"]!=result["forecasts"]["light"],"wrong zero light gate")
        adverse.append("nonnegative instead of strictly positive light")
        rev=result["change_light_motion_minus_light"]["mean_log_loss"]
        check(rev!=[-rev[1],-rev[0]],"paired sign did not distinguish alteration")
        adverse.append("reverse paired change")
    if args.powers:
        args.powers.write_text(json.dumps(proof,sort_keys=True,separators=(",",":"))+"\n")
    print(json.dumps({"original_empirical_summaries":2,"checked_atoms_per_summary":18,
                      "old_new_change_per_atom":3,"forecast_configs":3,"protective_checks":adverse,
                      "complete_result":sha256((ROOT/"RESULT.json").read_bytes()).hexdigest()},
                     sort_keys=True))
