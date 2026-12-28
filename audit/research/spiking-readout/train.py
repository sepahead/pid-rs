"""Fit only on uninterrupted teaching episodes. Exact rational ranks, no PID optimiser API."""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
from math import fsum, log
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model as m


def modal(counts):
    return max((0,-1,1), key=lambda a: counts[a])


def majority(groups, default):
    return {m.key(k): modal(g) if sum(g.values()) else default for k,g in sorted(groups.items())}


def samples(episodes):
    goal, _ = m.design()
    starts = [(x,v) for x in goal["fit_positions_m"] for v in goal["fit_speeds_mps"]]
    m.need([(ep["x"],ep["v"]) for ep in episodes] == starts and len(starts) == 12, "training grid")
    for e in episodes:
        m.need(e["condition"] == "clean" and e["method"] == "teacher" and len(e["rows"]) == 300,
               "training phase")
        for t, (x,v,mark,counts,_,action,_,_) in enumerate(e["rows"]):
            desired = m.quantize(-x-2*v)
            m.need(mark == int(t>0) and m.pack(action) == m.pack(2.*desired), "teacher labels")
            yield tuple(counts),desired


def counts_for(keys, setting):
    result = [[0]*3 for _ in m.ACTIONS]
    symbols = []
    for (p,q), labels in sorted(keys.items()):
        symbol = m.sign_symbol(setting,p,q)
        symbols.append(symbol)
        for label,n in labels.items():
            result[symbol+1][label+1] += n
    return result, tuple(symbols)


def matching(table):
    n = sum(map(sum, table))
    costs = [n-sum(row[y+1] for row,y in zip(table,perm,strict=True)) for perm in m.MAPS]
    return min(costs), [i for i,c in enumerate(costs) if c == min(costs)], costs


def cap(product):
    q = (product.numerator//product.denominator).bit_length()
    k = (q-1)//2
    m.need(k >= 0 and 4**k <= product < 4**(k+1), "floor")
    return k


def product_digest(value):
    return hashlib.sha256(f"{value.numerator:x}/{value.denominator:x}".encode("ascii")).hexdigest()


def objectives(table, default):
    n = sum(map(sum,table))
    m.need(n > 0 and len(table)==3 and all(len(r) == 3 for r in table)
           and all(type(c) is int and c >= 0 for r in table for c in r), "training counts")
    errors, maps, all_costs = matching(table)
    D,V,mi = (Fraction(1) for _ in range(3))
    logs = [[],[],[]]
    actions = []
    for row in table:
        a = sum(row)
        actions.append(modal(Counter(dict(zip(m.ACTIONS,row,strict=True)))) if a else default)
        for j,c in enumerate(row):
            if not c:
                continue
            b = sum(line[j] for line in table)
            u = a+b-c
            ds,vs,info = Fraction(u*u,a*b), Fraction(a*b,c*c), Fraction(n*c,a*b)
            D *= ds**c
            V *= vs**c
            mi *= info**c
            for group,y in zip(logs,(ds,vs,info),strict=True):
                group.append(c*log(y))
    free = n-sum(max(r) for r in table)
    m.need(0 <= free <= errors <= 2*n//3 and 4**errors <= D <= V and mi >= 1, "G2 or alternatives")
    c = cap(D)
    details = dict(table=table, errors=errors, costs=all_costs, permutations=maps,
                   unrestricted_errors=free, unrestricted_actions=actions,
                   cap=2*n//3, bound=c, capped=min(c,2*n//3), variation_bound=cap(V),
                   products_sha256=[product_digest(t) for t in (D,V,mi)],
                   nats=[fsum(g)/n for g in logs])
    return (D,V,-mi,errors,free), details


def fit_samples(samples):
    pairs, eight = defaultdict(Counter),defaultdict(Counter)
    labels = Counter()
    for vec,label in samples:
        pairs[m.features(vec)][label] += 1
        eight[vec][label] += 1
        labels[label] += 1
    default = modal(labels)
    rules = {name:dict(table=majority(group,default),mode=default) for name,group in
             (("pair",pairs),("eight",eight))}
    rules["mode"] = dict(mode=default)
    ranks,rows = [],[]
    outputs, maps = set(),set()
    for k,setting in enumerate(m.SETTINGS):
        table,symbols = counts_for(pairs,setting)
        rank,details = objectives(table,default)
        ranks.append(rank)
        rows.append(dict(index=k, setting=list(setting), **details))
        outputs.add(symbols)
        maps.update(tuple(perm[s+1] for s in symbols) for perm in m.MAPS)
    ties = {}
    for j,name in enumerate((*m.FIT,"majority")):
        best = min(r[j] for r in ranks)
        ids = [i for i,r in enumerate(ranks) if r[j] == best]
        ties[name] = ids
        index = ids[0]
        record = rows[index]
        actions = (record["unrestricted_actions"] if name=="majority"
                   else list(m.MAPS[record["permutations"][0]]))
        rules[name] = dict(setting=index, actions=actions)
    for field in ("bound","capped"):
        least = min(r[field] for r in rows)
        ties[field+"_integer"] = [r["index"] for r in rows if r[field] == least]
    details = dict(labels=[labels[k] for k in m.ACTIONS], pairs=len(pairs), eight=len(eight),
                   distinct_symbols=len(outputs), distinct_permuted=len(maps), ties=ties, rows=rows)
    return rules,details


def train(episodes, version):
    rules,details = fit_samples(samples(episodes))
    return dict(version=version, revision=m.REVISION, rules=rules), details
