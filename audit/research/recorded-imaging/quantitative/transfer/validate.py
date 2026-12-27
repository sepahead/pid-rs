"""Separate calculation using direct counts, assignment, recursion and Decimal.

Use the same pinned environment as for the image check. This tests the saved
aggregates, independently of the routine which computes their rational limits.
"""
from decimal import Decimal as D, ROUND_CEILING, localcontext
from functools import lru_cache
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment


HERE = Path(__file__).resolve().parent
UNIT = 10**12


def need(test, reason):
    if not test:
        raise ValueError(reason)


def monotone(a, increasing):
    """Dynamic program. State is the last chosen column."""
    k = len(a)

    @lru_cache(maxsize=None)
    def opt(i, prev):
        if i == k:
            return 0, 1, ()
        choices = []
        for j in range(k):
            if prev is None or (prev <= j if increasing else prev >= j):
                cost, ties, path = opt(i+1, j)
                cost += sum(a[i])-a[i][j]
                choices.append((cost, ties, (j,)+path))
        m = min(x[0] for x in choices)
        return m, sum(t for c,t,_ in choices if c == m), min(p for c,_,p in choices if c == m)

    errors, ties, path = opt(0, None)
    return dict(errors=errors, ties=ties, assign=list(path))


def check_loss(a, b, increasing):
    k = len(a)
    n = sum(map(sum, a))
    p = np.array(a, dtype=np.int64)
    left, right = linear_sum_assignment(-p)
    loss = n-int(p[left,right].sum())
    need(loss == b["optimal"], "assignment")
    # Count optimal permutations independently by total cost.
    wins = [order for order in itertools.permutations(range(k))
            if n-sum(a[i][j] for i,j in enumerate(order)) == loss]
    need(len(wins) == b["ties"] and list(min(wins)) == b["assign"], "tie count")
    r, s = p.sum(axis=1), p.sum(axis=0)
    need((r.tolist(), s.tolist(), n) == (b["rows"], b["columns"], b["n"]), "marginals")
    need(list(p.argmax(axis=1)) == b["forward"] and list(p.argmax(axis=0)) == b["backward"],
         "directions")
    need(n-p.max(axis=1).sum() == b["lookup"] and n-p.max(axis=0).sum() == b["back"],
         "majority")
    need(n-max(r) == b["constant_back"] and n-max(s) == b["constant"], "constant")
    need(n-np.trace(p) == b["identity"] and n-np.trace(p[:,::-1]) == b["reverse"], "simple rules")
    need(b["ordered"] == monotone(a, increasing), "ordered fit")
    fixed = list(range(k)) if increasing else list(reversed(range(k)))
    need(b["fixed"] == ("identity" if increasing else "reverse"), "fixed rule")
    for low, high, rule in (("fixed_by_input","fixed_by_target",fixed),
                            ("row_errors","column_errors",b["assign"])):
        table = p.copy()
        table[np.arange(k),rule] = 0
        need(table.sum(axis=1).tolist() == b[low] and table.sum(axis=0).tolist() == b[high],
             "loss by band")


def entropy(p):
    return sum(-x*x.ln() for x in p if x)


def summaries(a, b):
    k = len(a)
    n = sum(map(sum, a))
    p = {(i,j):D(c)/n for i,row in enumerate(a) for j,c in enumerate(row) if c}
    r = [D(sum(row))/n for row in a]
    s = [D(sum(row))/n for row in zip(*a, strict=True)]
    h = entropy(p.values())
    x, y = entropy(r), entropy(s)
    red, cells = D(0), D(0)
    for (i,j), v in p.items():
        union = sum(t for (u,w),t in p.items() if u == i or w == j)
        red -= v * union.ln()
        cells += v * min(v/r[i], v/s[j])
    truth = (red, x-red, y-red, h-x-y+red, h, 2*h-x-y)
    for (lo,hi), val in zip(b["means"], truth, strict=True):
        need(lo <= UNIT*val <= hi, "mean in bounds")
    methods = {"G2":(x+y-2*red)/D(4).ln(), "variation":truth[5]/D(4).ln(),
               "entropy":1-(-h).exp()/max(r+s), "cell":1-cells}
    cap = n*(k-1)//k
    integer = {}
    need(methods.keys() == b["upper_limits"].keys(), "complete bounds")
    for key,u in methods.items():
        lo,hi = b["upper_limits"][key]
        need(lo <= UNIT*min(D(1),u) <= hi, "method in bounds")
        a0, a1 = n*lo//UNIT, n*hi//UNIT
        result = a0 if a0 == a1 else None
        need(b["before_random_cap"][key] == result, "count before random cap")
        integer[key] = min(cap,a0) if min(cap,a0) == min(cap,a1) else None
    low = int(min(x,y)*UNIT)
    high = int(((h-max(x,y))*UNIT).to_integral_value(rounding=ROUND_CEILING))
    mass = D(1)/k - ((D(k).ln()-D(low)/UNIT)/2).sqrt()
    lower = int(mass*UNIT//1)
    if mass < 0 and D(lower) != mass*UNIT:
        lower -= 1
    need([low,high,lower] == [b["marginal_low"],b["conditional_high"],b["mass_low"]], "summaries")
    minimum = D(lower)/UNIT
    inverse = None
    if minimum > 0 and high < UNIT*minimum*D(2).ln():
        def price(j):
            z = D(j)/n/minimum
            return minimum * entropy([z,1-z])
        # Only check the two enclosing integer costs. No binary search here.
        m = b["integer"]["inverse"]
        need(type(m) is int and 0 <= m <= n*minimum/2 and price(m) <= D(high)/UNIT,
             "inverse lower side")
        need(m+1 > n*minimum/2 or price(m+1) > D(high)/UNIT, "inverse upper side")
        inverse = m
    integer.update(random=cap, inverse=inverse)
    need(integer == b["integer"], "integer upper counts")
    for key, v in integer.items():
        passes = None if v is None else [x for x in (5,10,20,30,50) if v <= n*x//100]
        need(passes == b["certifies"][key], "tolerance")


def check(tbl, scores):
    need(len(tbl) == 12 and tbl.keys() == scores.keys(), "roster")
    for name, visit in tbl.items():
        need(set(scores[name]) == set(visit["bands"]) == {"2","4","8"}, "settings")
        for bands, counts in visit["bands"].items():
            c = scores[name][bands]
            tensor = np.array(counts["covered"])
            first, second = tensor.sum(axis=2), tensor.sum(axis=0).T
            for z, data, field, inc in ((first,"uni","uni_bounds",False),(second,"mpm","bounds",True)):
                check_loss(z.tolist(), c[data], inc)
                summaries(z.tolist(), c[field])
            u = first+np.array(counts["missing"])
            need(int(u.sum()-u[:,::-1].trace()) == c["uni_full"], "original uniform")
            need(visit["n"]-second.trace() == c["mpm_total"], "whole loss")


def controls(tbl,scores):
    first = scores[sorted(tbl)[0]]["4"]
    for row, item, label in ((first["mpm"], "optimal", "assignment"),
                             (first["uni"], "ties", "tie count"),
                             (first["bounds"]["integer"], "G2", "integer upper counts"),
                             (first, "mpm_total", "whole loss")):
        old = row[item]
        try:
            row[item] += 1
            check(tbl, scores)
        except ValueError as exc:
            need(str(exc) == label, "unrelated refusal")
        else:
            raise ValueError("missed change " + label)
        finally:
            row[item] = old


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 70
        tables = json.loads((HERE/"tables.json").read_bytes())
        outcome = json.loads((HERE/"scores.json").read_bytes())
        check(tables, outcome)
        controls(tables, outcome)
        print("12 visits, all 72 source tables, four changed results refused")
