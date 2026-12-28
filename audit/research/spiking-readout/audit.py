"""Independent finite calculations on recorded columns, with no simulator dependencies."""
from __future__ import annotations

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model as m

ABC = (-1,0,1)
ORDER = (0,-1,1)
BIJECTIONS = tuple(v for v in product(ABC, repeat=3) if len(set(v)) == 3)
GRID = ((0,0,0),) + tuple((i,s-i,h) for s in range(1,9) for i in range(5)
                           if 0 <= s-i <= 4 and gcd(i,s-i)==1 for h in range(6*max(i,s-i)+1))
GAPS = tuple(t for a in (40,110,180) for t in range(a,a+10))
TRAIN = tuple(product((-6,-2,2,6),(-1,0,1)))
TEST = tuple(product((-8,-4,-1,1,4,8),(-0.5,0.5)))
OBJECTIVES = ("bound","variation","information","error")
METHODS = ("teacher",*OBJECTIVES,"majority","pair","eight","mode","zero","sign","continuous","observer")
CONDITIONS = ("clean","drop","mask")


def equal(x,y,detail):
    m.need(m.pack(x) == m.pack(y),detail)


def key(values):
    return ",".join(str(a) for a in values)


def label(x,v):
    y = -x-2*v
    return -1 if y < -1 else 1 if y > 1 else 0


def pair(vec):
    return (sum(vec[::4])-sum(vec[1::4]), sum(vec[2::4])-sum(vec[3::4]))


def fire(i,p,q):
    a,b,w = GRID[i]
    contrast = a*p+b*q
    return 0 if abs(contrast) <= w else (1 if contrast>0 else -1)


class Predict:
    """An observer per episode and policy. Always move with its own actions."""
    def __init__(self, method, fit):
        m.need(method in METHODS,"audited method")
        self.name = method
        self.rules = fit["rules"] if fit is not None else {}
        self.state = None

    def action(self, state):
        x,v,step,counts = state[:4]
        p,q = pair(counts)
        name = self.name
        if name == "observer":
            if self.state is None:
                self.state = x,v
            pos,vel = self.state
            a = 0 if step < 0 else label(pos,vel)*2
            next_v = vel+0.02*a
            # Preserve binary64 order, including comparisons at the two cut points.
            self.state = pos+(vel+next_v)*.01, next_v
            return float(a)
        if step < 0:
            return 0.
        if name == "continuous":
            return min(max(-x-v*2, -2.),2.) + 0.
        if name == "teacher":
            answer = label(x,v)
        elif name == "zero":
            answer = 0
        elif name == "sign":
            answer = 0 if p == -q else (1 if p > -q else -1)
        elif name == "mode":
            answer = self.rules[name]["mode"]
        elif name in ("pair","eight"):
            r = self.rules[name]
            answer = r["table"].get(key(counts if name=="eight" else [p,q]),r["mode"])
        else:
            r = self.rules[name]
            answer = r["actions"][1+fire(r["setting"],p,q)]
        m.need(answer in ABC and type(answer) is int,"action label")
        return float(2*answer)


def policy_state(condition, t, row):
    x,v,r,counts = row[:4]
    if t in GAPS and condition != "clean":
        return None,None,-1,counts
    return x,v,r,counts


def check_run(e, method, condition, start, fit):
    equal([e["method"],e["condition"],e["x"],e["v"]],[method,condition,*start],"episode settings")
    m.need((fit is not None and start in TEST) or
           (fit is None and start in TRAIN and method=="teacher" and condition=="clean"), "split")
    rows = e["rows"]
    m.need(len(rows) == 300 and len(e["final"]) == 3, "steps")
    validate = Predict(method,fit)
    xpos, velocity = map(float,start)
    for t,row in enumerate(rows):
        x,v,mark,counts,pending,a,x1,v1 = row
        m.need(len(counts) == 8 and all(type(z) is int and 0 <= z <= 10 for z in counts)
               and type(pending) is int and 0 <= pending <= 8, "observed spikes")
        if condition=="drop" and t in GAPS:
            tag = -1 if (t-40)%70<4 else -2
        elif t==0 or (condition=="drop" and t in (50,120,190)):
            tag = 0
        else:
            tag = 1+sum(condition=="drop" and t>b for b in (50,120,190))
        equal(mark,tag,"fusion history")
        if tag == -2:
            equal([x,v],[None,None],"missing track")
        else:
            m.need(all(type(z) is float and m.finite(z) for z in (x,v)), "filter numbers")
        if tag == 0:
            m.need(abs(x-xpos)<=1e-10 and abs(v-velocity)<=1e-10,"exact initialization")
        equal(a,validate.action(policy_state(condition,t,row)), "decision rule")
        # Update independently by the constant-acceleration formula.
        xpos += velocity/50 + a/5000
        velocity += a/50
        m.need(type(x1) is type(v1) is float and abs(xpos-x1)<=1e-10 and abs(velocity-v1)<=1e-10
               and abs(velocity)<=13+1e-10, "recorded physics")
    m.need(e["final"][2] == (4 if condition=="drop" else 1)
           and all(m.finite(v) for v in e["final"][:2]), "terminal track")
    digest = e["events_sha256"]
    m.need(len(digest)==64 and all(c in "0123456789abcdef" for c in digest), "spike digest")


def winners(hist):
    return min(zip((-hist[y] for y in ORDER),range(3),ORDER,strict=True))[2]


def integer_upper(x,n):
    # Binary search by powers of four, separate from bit_length in the fitter.
    lo,hi = 0,2*n+1
    m.need(1 <= x < (1 << (2*hi)), "power range")
    while hi-lo>1:
        mid = (lo+hi)//2
        if x.numerator < x.denominator << (2*mid):
            hi = mid
        else:
            lo = mid
    return lo


def stats(freq, default):
    cells = [[freq[a,b] for b in ABC] for a in ABC]
    row = {a:sum(freq[a,y] for y in ABC) for a in ABC}
    col = {b:sum(freq[x,b] for x in ABC) for b in ABC}
    n = sum(freq.values())
    m.need(n>0 and sum(row.values())==sum(col.values())==n, "audit table")
    match_costs = [sum(count for (a,b),count in freq.items() if f[a+1]!=b) for f in BIJECTIONS]
    direct = min(match_costs)
    # Every row can choose its own most frequent action. Check all 27 possibilities too.
    flexible = min(sum(ct for (a,b),ct in freq.items() if f[a+1]!=b) for f in product(ABC,repeat=3))
    arbitrary = [winners(Counter({b:freq[a,b] for b in ABC})) if row[a] else default for a in ABC]
    m.need(sum(ct for (a,b),ct in freq.items() if arbitrary[a+1]!=b)==flexible, "majority cost")
    # Row and column factors regroup the products before any fraction is formed.
    common = prod(k**k for k in (*row.values(),*col.values()) if k)
    joint = prod(k**k for k in freq.values() if k)
    pooled = prod(sum(t for (i,j),t in freq.items() if a==i or b==j)**ct
                  for (a,b),ct in freq.items() if ct)
    scores = (Fraction(pooled**2,common), Fraction(common,joint**2), Fraction(n**n*joint,common))
    d,v,mi = scores
    bound = integer_upper(d,n)
    variation = integer_upper(v,n)
    m.need(4**direct <= d <= v and mi>=1 and direct<=2*n//3 and flexible<=direct, "finite G2")
    digests = [sha256(("%x/%x"%(t.numerator,t.denominator)).encode("ascii")).hexdigest() for t in scores]
    result = dict(table=cells, errors=direct, costs=match_costs,
                  permutations=[i for i,y in enumerate(match_costs) if y==direct],
                  unrestricted_errors=flexible, unrestricted_actions=arbitrary, cap=2*n//3, bound=bound,
                  capped=min(bound,2*n//3), variation_bound=variation, products_sha256=digests)
    return (d,v,-mi,direct,flexible),result


def audit_fit(examples, rules, details):
    equal(m.SETTINGS,GRID,"enumerated settings")
    equal(m.MAPS,BIJECTIONS,"permutation order")
    equal([m.POLICIES,m.CONDITIONS],[METHODS,CONDITIONS],"policies")
    m.need(len(GRID) == len(set(GRID)) == len(details["rows"]) == 224, "settings")
    totals = Counter(y for _,y in examples)
    mode = winners(totals)
    best = dict(mode=dict(mode=mode))
    sizes = {}
    for kind in ("pair","eight"):
        keys = {}
        for vec,y in examples:
            name = key(pair(vec) if kind=="pair" else vec)
            keys.setdefault(name,Counter())[y] += 1
        sizes[kind] = len(keys)
        best[kind] = dict(mode=mode,table={k:winners(hist) for k,hist in keys.items()})
    triples = Counter((*pair(vec),y) for vec,y in examples)
    keys = sorted({(p,q) for p,q,_ in triples})
    ranks, bounds = [], []
    outputs, decoded = set(),set()
    for i, hyp in enumerate(GRID):
        symbols = {(p,q):fire(i,p,q) for p,q in keys}
        outputs.add(tuple(symbols.values()))
        decoded.update(tuple(f[s+1] for s in symbols.values()) for f in BIJECTIONS)
        cells = Counter()
        for (p,q,y),n in triples.items():
            cells[symbols[p,q],y] += n
        rank,audit = stats(cells,mode)
        ranks.append(rank)
        bounds.append((audit["bound"],audit["capped"]))
        actual = details["rows"][i]
        equal({k:y for k,y in actual.items() if k!="nats"},dict(index=i,setting=hyp,**audit),
              "training table "+str(i))
        with localcontext() as ctx:
            ctx.prec = 48
            for value,raw in zip(actual["nats"],rank[:3],strict=True):
                real = (Decimal(abs(raw.numerator)).ln()-Decimal(raw.denominator).ln())/len(examples)
                m.need(abs(value-float(real))<=1e-14, "log display")
    ties = {}
    for idx,name in enumerate((*OBJECTIVES,"majority","bound_integer","capped_integer")):
        values = [r[idx] for r in ranks] if idx<5 else [b[idx-5] for b in bounds]
        smallest = min(values)
        indices = [i for i,r in enumerate(values) if r==smallest]
        ties[name] = indices
        if idx<5:
            i = indices[0]
            line = details["rows"][i]
            mapping = (line["unrestricted_actions"] if idx==4
                       else BIJECTIONS[line["costs"].index(line["errors"])])
            best[name] = dict(setting=i,actions=mapping)
    equal({k:v for k,v in details.items() if k!="rows"},
          dict(ties=ties, pairs=sizes["pair"], eight=sizes["eight"], labels=[totals[v] for v in ABC],
               distinct_symbols=len(outputs), distinct_permuted=len(decoded)), "tie inventory")
    equal(rules,best,"training winners")
    return ranks


def training(episodes, fit, details, version):
    points = []
    for e,start in zip(episodes,TRAIN,strict=True):
        check_run(e,"teacher","clean",start,None)
        for row in e["rows"]:
            points.append((tuple(row[3]), label(*row[:2])))
    m.need(len(points)==3600,"fit rows")
    equal(fit,dict(version=version,revision=m.REVISION,rules=fit["rules"]),"fit metadata")
    return audit_fit(points,fit["rules"],details)
