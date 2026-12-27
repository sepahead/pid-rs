"""Separate changes to the numerator from the zero-weight forecast."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import runpy
import sys


HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
P = Q(1730,8145)
HALF = Q(1,2)
KEYS = ("unit_half","unit_prior","scaled_half","scaled_prior")


def need(test, message):
    if not test:
        raise ValueError(message)


def read(path, tag):
    raw = path.read_bytes()
    need(sha256(raw).hexdigest()==tag, "digest " + path.name)
    return raw


def forecasts(g, ways, n):
    if sum(g)==0:
        return (HALF,P,HALF,P)
    w, y = Q(sum(g),ways), Q(g[1],ways)
    unit = (y+1)/(w+2)
    scaled = (y+w/n)/(w+2*w/n)
    return (unit,unit,scaled,scaled)


def check(g, ways, n, result):
    if sum(g)==0:
        need(result==(HALF,P,HALF,P), "fallback")
    else:
        one, a, b, scaled = result
        need(one==a and b==scaled, "supported fallback dependence")
        need(one*(sum(g)+2*ways)==g[1]+ways and
             scaled*(n+2)*sum(g)==n*g[1]+sum(g), "smoothing")


def roster(report, n):
    need(sum(report.values())==n and min(report.values())>0,"assignments")


def run(api, obs, base, rec, k, kind):
    train = Counter((x[:4], t) for x,t in obs["training"])
    evaluation = Counter((x[:4], t) for x,t in obs[rec])
    n = sum(train.values())
    ways = api["denominator"](4,k,kind)
    reports = list(product(range(4), repeat=4))
    dist = {x:api["reports"](x,k,kind) for x in reports}
    for x in reports:
        api["verify_row"](x,k,kind,reports,dist[x])
    cells = {}
    for table, assignments in ((train,"train"),(evaluation,"eval")):
        mass = Counter()
        for (x,t),number in table.items():
            for r,multiplicity in dist[x].items():
                mass[r,t] += number*multiplicity
        roster(mass,sum(table.values())*ways)
        cells[assignments] = mass
    truth = cells["eval"]
    reference = base[rec]["conditions"][f"f={k},k={k},{kind}"]
    total = sum(truth.values())
    need(total == reference["total"], "source denominator")
    series = {key:Counter() for key in ("consistency",)+KEYS}
    unsupported = [0,0]
    for r in reports:
        g = tuple(cells["train"][r,t] for t in (0,1))
        rev = [0,0]
        match = [0,0]
        for (x,t),count in train.items():
            rev[t] += count*api["weight"](x,r,k,kind)
            if sum(i!=j for i,j in zip(x,r,strict=True)) <= k:
                match[t] += count
        need(g==tuple(rev), "channel")
        frac = forecasts(g,ways,n)
        check(g,ways,n,frac)
        one,other = api["weighted_forecast"](g,n,ways,P)
        need((one,other) == (frac[0],frac[3]), "original forecasts")
        for t in (0,1):
            count = truth[r,t]
            if not count:
                continue
            if sum(g)==0:
                unsupported[t] += count
            for key, q in zip(series,(Q(match[1]+1,sum(match)+2),)+frac,strict=True):
                series[key][q if t else 1-q] += count
    for table in series.values():
        roster(table,total)
    means = {key: sum(api["loss"](q)*v for q,v in cnt.items())/total for key,cnt in series.items()}
    plain = series["consistency"]
    signs = {}
    for key in KEYS:
        sign = api["sign_of_gain"](plain,series[key])
        delta = means[key]-means["consistency"]
        need(int(delta>0)-int(delta<0)==sign, "exact comparison")
        signs[key] = sign
    source = {"consistency":"consistency","unit_half":"oracle","scaled_prior":"oracle_row_unit"}
    for key,old in source.items():
        need(api["show"](means[key])==reference["loss"][old], "reference loss")
        if key!="consistency":
            need(signs[key]==reference["consistency_wins"][old], "reference sign")
    effect = -sum(c*(D(2*q.numerator)/q.denominator).ln()
                  for c,q in zip(unsupported,(1-P,P),strict=True))/total
    for key in ("unit","scaled"):
        gap = means[key+"_prior"]-means[key+"_half"]
        need(abs(gap-effect)<D("1e-50"),"fallback contrast")
        if not sum(unsupported):
            need(gap==0,"no missing report")
    return {"unsupported":unsupported,"assignments":total,"consistency_wins":signs,
            "loss":{name:api["show"](m) for name,m in means.items()},"fallback_change":api["show"](effect)}


def controls():
    def reject(expected,fn,*args):
        try:
            fn(*args)
        except ValueError as exc:
            need(str(exc)==expected, "unrelated rejection")
        else:
            raise ValueError("missed rejection " + expected)
    empty = forecasts((0,0),4,8143)
    nonempty = forecasts((18,4),4,8143)
    check((0,0),4,8143,empty)
    check((18,4),4,8143,nonempty)
    reject("fallback",check,(0,0),4,8143,(P,)*4)
    reject("supported fallback dependence",check,(18,4),4,8143,empty)
    reject("smoothing",check,(18,4),4,8143,(nonempty[0],)*4)
    reject("assignments",roster,{1:7},8)


def main(root):
    controls()
    read(STUDY/"FALLBACK-PLAN.md","f27c10dbd61b2314a19d8e6dd99a6808c6f823a4033a6b528819fb047b0843df")
    src = HERE/"average.py"
    read(src,"8472cb78e3d7cf552977a18dbe0b72ee85e126d58f2e18bc6f2a8f24118f3faf")
    api = runpy.run_path(str(src))
    read(api["OLD"],"26f0e022ffc50972a7eacfaad3a054d2bdd2477e3b176b2f923a65606f46f464")
    obs = api["inputs"](root,runpy.run_path(str(api["OLD"])))
    base = json.loads(read(STUDY/"results/average.json",
                    "4759be1b569371ca5276bc949dbd3e125fbf79555fcd3c61dd4331d84ee8833e"))
    prior = base["primary_four_physical_sensors"]["recordings"]
    cases = {}
    for rec,k,kind in product(("test","test2"),(1,2),("random","stuck")):
        cases[f"{rec}-{kind}-{k}"] = run(api,obs,prior,rec,k,kind)
    need(len(cases)==8 and sum(len(g["consistency_wins"]) for g in cases.values())==32,"case count")
    return cases


if __name__=="__main__":
    with localcontext() as ctx:
        ctx.prec = 60
        print(json.dumps(main(Path(sys.argv[1])),indent=2,sort_keys=True,allow_nan=False))
