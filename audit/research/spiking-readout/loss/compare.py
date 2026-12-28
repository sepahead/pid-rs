"""Recount the three fixed rules from recorded teacher episodes without the trainer."""
from __future__ import annotations

from collections import Counter, defaultdict
from itertools import product
import json
import lzma
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "results"
CONDITIONS = ("clean", "drop", "mask")
METHODS = ("bound", "variation", "pair")
COUNTS = {
    "clean": ((542,60,26), (626,0,0), (484,98,12)),
    "drop":  ((482,58,12), (572,8,0), (434,86,10)),
    "mask":  ((522,44,10), (612,6,0), (454,68,8)),
}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def word(values):
    return ",".join(map(str, values))


def cut(number, h):
    return -1 if number < -h else 1 if number > h else 0


def observations(name):
    result = {}
    with lzma.open(DATA / (name+".jsonl.xz")) as stream:
        for line in stream:
            run = json.loads(line)
            if run["method"] != "teacher":
                continue
            key = run["condition"], run["x"], run["v"]
            need(key not in result and len(run["rows"]) == 300, "teacher episode")
            rows = []
            for t, (x,v,_,counts,_,request,_,_) in enumerate(run["rows"]):
                if key[0] != "clean" and any(k <= t < k+10 for k in (40,110,180)):
                    need(request == 0, "missing step")
                    continue
                actual = cut(-x-2*v,1)
                need(request == 2*actual, "teacher label")
                a,b,c,d,e,f,g,h = counts
                rows.append(((a+e-b-f, c+g-d-h), actual))
            need(len(rows) == (300 if key[0]=="clean" else 270), "observations")
            result[key] = rows
    return result


def predictions(key, table):
    p,q = key
    return cut(3*p+q,18), cut(2*p+q,11), table.get(key,0)


def triples(rows, table):
    parts = [Counter() for _ in METHODS]
    for key, teacher in rows:
        for cells, chosen in zip(parts, predictions(key,table), strict=True):
            cells[chosen,teacher] += 1
    totals = []
    for cells in parts:
        counts = [0,0,0]
        for (chosen,teacher), n in cells.items():
            if chosen != teacher:
                counts[0 if chosen == 0 else 1 if teacher == 0 else 2] += n
        totals.append(tuple(counts))
    return tuple(totals), parts


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def prices(rules, weights):
    return [dot(row,weights) for row in rules]


def check():
    train = observations("training")
    test = observations("evaluation")
    need(set(train) == set(product(["clean"],(-6,-2,2,6),(-1,0,1))), "training starts")
    need(set(test) == set(product(CONDITIONS,(-8,-4,-1,1,4,8),(-.5,.5))), "test starts")
    seen = defaultdict(Counter)
    for episode in train.values():
        for key,label in episode:
            seen[key][label] += 1
    table = {k:max((0,-1,1),key=h.__getitem__) for k,h in seen.items()}
    active = {k:v for k,v in table.items() if v}
    need(len(table)==299 and len(active)==158 and
         all(active.get((-i,-j))==-v for (i,j),v in active.items()), "lookup entries")
    for idx in ("310","311"):
        fit = json.loads((DATA / ("frozen"+idx+".json")).read_bytes())["rules"]
        need(fit["pair"] == dict(mode=0,table={word(k):v for k,v in table.items()}), "selected lookup")
        need(fit["bound"] == dict(actions=[-1,0,1],setting=85) and
             fit["variation"] == dict(actions=[-1,0,1],setting=46), "selected settings")
    results = json.loads((DATA/"metrics.json").read_bytes())["evaluation"]
    ranks = json.loads((DATA/"ranks.json").read_bytes())["rows"]
    need([ranks[i]["setting"] for i in [85,46]]==[[3,1,18],[2,1,11]], "thresholds")
    for scenario,gap in zip(CONDITIONS, ((386,2,336),(4,42,106),(210,2,92)),strict=True):
        rows = [r for (c,x,v),episode in test.items() if c==scenario for r in episode]
        costs,parts = triples(rows,table)
        need(costs == COUNTS[scenario], "three prices")
        for method,cells in zip(METHODS,parts,strict=True):
            mat = [[cells[i,j] for j in (-1,0,1)] for i in (-1,0,1)]
            need(mat == results[scenario]["matched"]["scores"][method]["matrix"], "action counts")
            need(all(cells[i,j]==cells[-i,-j] for i,j in cells), "mirror counts")
        for column,prices_ in zip(gap, ((1,0,1),(0,1,0),(0,0,1)),strict=True):
            a,b,lookup = prices(costs,prices_)
            need(18*a-7*b-11*lookup == column > 0, "positive coefficient")
        a,b,lookup = costs
        need(lookup[0]+lookup[1]<a[0]+a[1] and lookup[2]<a[2], "equal first prices")
    need(prices(COUNTS["drop"],(8,14,1)) == [4680,4688,4686], "inexpensive reversal")
    need(len(set(prices(COUNTS["drop"],(109,189,30))))==1, "boundary")
    for key,weights,target in [(("mask",-4,-.5),(1,1,1),[47,48,51]),
                               (("clean",-4,.5),(3,2,4),[151,153,159])]:
        need(prices(triples(test[key],table)[0],weights)==target, "individual start")
    print("Three types, nine matched tables, positive coefficients, tie and three exceptions.")


if __name__ == "__main__":
    check()
