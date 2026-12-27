"""A second, retrospective entropy comparison. All limits are counts of errors.

The new calculation uses two entropy summaries, the number of cases and the
number of labels. It does not use a row or column mass as an input to the
inverse inequality. Compare before rounding. See the accompanying derivation.
"""
import argparse
from collections import Counter
from decimal import Decimal as D, localcontext, ROUND_CEILING
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import ceil, floor, isqrt
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
proof = runpy.run_path(str(HERE/"compare.py"))
log_pair = proof["log_bounds"]
need = proof["need"]
S = proof["GUARD"]
U = proof["UNIT"]
LABELS = ("G2","variation","entropy","cell")
SHA = "d8cff2776a33f1f7fe5c3b35fd1aac6a1512a6e842719986e2d4474ba0b67353"


def entropy(counts, n):
    terms = [(v,log_pair(n,v)) for v in counts if v]
    return [Q(sum(v*pair[t] for v,pair in terms),n*S) for t in (0,1)]


def summaries(matrix, n):
    x = entropy(list(map(sum,matrix)),n)
    y = entropy(list(map(sum, zip(*matrix,strict=True))),n)
    joint = entropy([c for row in matrix for c in row],n)
    # Minimum marginal entropy and minimum conditional entropy, outward in 1/U.
    low = floor(U*min(x[0],y[0]))
    high = ceil(U*(joint[1]-max(x[0],y[0])))
    return low, high


def ceiling_root(q):
    need(q>=0,"root")
    t = isqrt(q.numerator//q.denominator)
    return t+int(t*t<q)


def cost(j, n, lower):
    """Integer j errors, lower/U the lower bound on each label probability."""
    a, b = j*U, n*lower-j*U
    need(0 < a <= b,"binary range")
    x, y = log_pair(a+b,a),log_pair(a+b,b)
    return [Q(a*x[t]+b*y[t],n*U*S) for t in (0,1)]


def inverse(k, n, low, high):
    need(k in (2,4,8) and n>0 and low>=0 and high>=0,"summaries")
    shortage = Q(log_pair(k,1)[1],S) - Q(low,U)
    lower = U//k - ceiling_root(shortage*U*U/2)
    if lower<=0 or high*S >= lower*log_pair(2,1)[0]:
        return lower,None
    left,right = 0,n*lower//(2*U)+1
    while left+1 < right:
        middle = (left+right)//2
        a,b = cost(middle,n,lower)
        if a > Q(high,U):
            right = middle
        elif b <= Q(high,U):
            left = middle
        else:
            return lower,None
    need(left==0 or cost(left,n,lower)[1] <= Q(high,U),"left")
    need(2*right*U > n*lower or cost(right,n,lower)[0] > Q(high,U),"right")
    return lower,left


def decimal_check(table, n, low, high, lower, count):
    # Direct conditional entropy via individual row fractions and a separate
    # search in probability space. No integer logarithm or square-root helper.
    k = len(table)
    margin, conditional = [],[]
    for rows in (table,list(zip(*table,strict=True))):
        margin.append(-sum(D(sum(r))/n*(D(sum(r))/n).ln() for r in rows if sum(r)))
        conditional.append(-sum(D(c)/n*(D(c)/sum(r)).ln() for r in rows for c in r if c))
    need(low <= U*min(margin) < low+1 and high-1 < U*min(conditional) <= high,
         "summary enclosure")
    # Use the same outward endpoints as the receiver.
    delta = (D(k).ln()-D(low)/U)/2
    m = D(1)/k - (U*delta.sqrt()).to_integral_value(rounding=ROUND_CEILING)/U
    h = D(high)/U
    need(m*U == lower,"minimum probability")
    if m <= 0 or h >= m*D(2).ln():
        need(count is None,"domain")
        return
    lo,hi = D(0),D("0.5")
    for _ in range(90):
        x = (lo+hi)/2
        f = -x*x.ln()-(1-x)*(1-x).ln()
        if m*f <= h:
            lo=x
        else:
            hi=x
    need(lo*m*n//1 == hi*m*n//1 == count,"inverse entropy")


def previous(entry, n, k):
    limits = {}
    for key in LABELS:
        a,b = [min(n*(k-1)//k,n*t//U) for t in entry["upper_limits"][key]]
        limits[key] = a if a==b else None
    return limits


def solve():
    tables = proof["load"]()
    raw = (HERE/"results.json").read_bytes()
    need(sha256(raw).hexdigest()==SHA,"arithmetic")
    old = json.loads(raw)["visits"]
    out = {}
    for visit,item in tables.items():
        for support in ("primary","nonzero"):
            for k in (4,2,8):
                table = item[support]["bands"][str(k)]["table"]
                name = f"{visit}/{support}/{k}"
                entry = old[name]
                r,s,n = proof["margins"](table)
                need(n == entry["errors"]["n"] and len(r)==k,"shape")
                low,high = summaries(table,n)
                lower,count = inverse(k,n,low,high)
                decimal_check(table,n,low,high,lower,count)
                need(lower*n <= min(r+s)*U, "minimum check")
                bounds = previous(entry,n,k)
                bounds["inverse"] = count
                error = entry["errors"]["optimal"]
                need(all(b is None or b>=error for b in bounds.values()),"true error")
                out[name] = {"marginal_low":low,"conditional_high":high,"mass_low":lower,
                             "n":n,"errors":error,"limits":bounds}
    need(out.keys()==old.keys() and len(out)==150, "all summaries")
    return out


def controls():
    need(inverse(4,4,0,0)[1] is None,"insufficient entropy")
    h = floor(Q(U*log_pair(2,1)[0],S))
    need(inverse(2,4,h,h)[1] is None,"large error")
    need(inverse(2,4,h,0)[1] == 0,"zero error")
    # Without the column-mass premise, a constant output gives zero
    # conditional entropy but permutation error 1/2.
    t = [[1,0],[1,0]]
    need(summaries(t,2)[0] == 0 and proof["optimum"](t)[0] == 1,"constant partner")
    for args,why in [((2,0,h,1),"summaries"),((3,4,h,1),"summaries"),
                     ((2,4,2*U,0),"root")]:
        try:
            inverse(*args)
        except ValueError as exc:
            need(str(exc)==why,"negative test")
        else:
            raise RuntimeError("accepted "+why)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    controls()
    with localcontext() as ctx:
        ctx.prec=65
        rows=solve()
    print("150 inverse checks, four examples and three rejections")
    for mode in ("all","primary/4"):
        for key in ("variation","entropy","cell","inverse"):
            counts=Counter()
            for scan,r in rows.items():
                if mode=="all" or scan.endswith(mode):
                    a,b=r["limits"]["G2"],r["limits"][key]
                    counts["open" if None in (a,b) else "G2" if a<b else key if b<a else "equal"]+=1
            print(mode,key,dict(counts))
    raw=(json.dumps(rows,sort_keys=True,indent=2)+"\n").encode()
    if args.output:
        with args.output.open("xb") as f:
            f.write(raw)
    else:
        need((HERE/"entropy.json").read_bytes()==raw,"retained entropy comparison")
    print("entropy digest",sha256(raw).hexdigest())
