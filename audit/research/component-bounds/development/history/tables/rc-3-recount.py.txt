#!/usr/bin/env python3
"""Read the old data, derive the indexed endpoints again, then compare the new methods.

The functions used here for event counting, square moments, power evaluation,
and weighting are separate from compare.py. Both scripts use Python rationals,
the same published definitions and the same archived counts.
"""
from collections import Counter
from fractions import Fraction as R
from functools import cache
from hashlib import sha256
from itertools import combinations
import json
from math import factorial, prod
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / "archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output"
DATA = OLD / "data/component-bound-screen-20261011"
INPUT = "b9061eb4c84ff9d3a5372ce359df5b78524cb23b44e89177e4947ce7bfba633c"
REPORT = "975e3745b2b00aaef1367789ea2ea73d9a5d8c8de6897ee77f07faa849170b24"
NAMES = ["second", "moment", "mixture", "log2terms", "log5terms", "convex", "net2terms", "net5terms"]
MASK = {i: frozenset(j for j in range(3) if i & (1 << j)) for i in range(8)}
TINY = R(1, 10**80)
RESIDUALS = {
    ("UCI864/presence/later_block", "03+05+06", "plus"): TINY,
    ("UCI864/presence/later_block", "03+05+06", "net"): TINY,
    ("UCI864/original/later_day_2018-01-10", "05", "minus"): TINY,
    ("UCI864/original/later_day_2018-01-10", "07", "minus"): -TINY,
}


def check(condition, name):
    if condition is not True:
        raise ValueError(name)


def read(name, checksum):
    raw = (DATA / name).read_bytes()
    check(sha256(raw).hexdigest() == checksum, "prior data bytes")
    return json.loads(raw)


def exact(record, key):
    value = record[key]
    check(type(value) is str, "rational string")
    return R(value)


def integer(x):
    check(type(x) is int and x >= 0, "integer record")
    return x


def label(interval):
    low, high = interval
    check(low <= high, "endpoint order")
    if high < 0:
        return "-"
    if low > 0:
        return "+"
    return "0" if low == high else "?"


def enclosure(record, values, ref, component):
    low, high = values
    check((exact(record, "lower"), exact(record, "upper")) == values, "prior interval")
    check(exact(record, "absolute_width_nats") == high - low, "prior width")
    check(low <= exact(record, "reference_lower") <= ref[0] <= ref[1]
          <= exact(record, "reference_upper") <= high, "prior reference")
    if component:
        check(record["reference_status"] == "contained" and exact(record, "midpoint") == (low+high)/2,
              "prior midpoint")
        if low > 0:
            error = (high-low)/(2*low)
            check(record["status"] == "positive" and exact(record, "relative_midpoint_error_ceiling") == error
                  and record["four_ppm"] is (error <= R(4, 1000000))
                  and record["one_percent"] is (error <= R(1, 100)), "prior precision")
        else:
            check(low == high == 0 and record["status"] == "structural_zero"
                  and record["relative_midpoint_error_ceiling"] is None and record["one_percent"] is None
                  and record["four_ppm"] is None, "prior zero")
    else:
        text = {"+": "positive", "-": "negative", "0": "exact_zero", "?": "unresolved"}
        check(record["sign"] == text[label(values)], "prior sign")


def power(q, degree, integrated):
    """For y=sqrt(q), recur the even and odd parts of (1+y)^degree."""
    e, o = R(1), R(0)
    for _ in range(degree):
        e, o = e + q*o, o + e
    check(e*e - q*o*o == (1-q)**degree, "even and odd identity")
    return (o/degree if integrated else e)/(1-q)**degree


def weighted(m1, m2, f, edge):
    # A two-point law with one point fixed at the edge.
    other = (m2 - m1*edge)/(m1-edge)
    weight = (other-m1)/(other-edge)
    check(0 < other < 1 and 0 < weight < 1, "interior point")
    check(weight*edge**2+(1-weight)*other**2 == m2, "second moment match")
    return f(edge)*weight + f(other)*(1-weight)


@cache
def series(q, count):
    if q < 1:
        lower, upper = series(1/q, count)
        return -upper, -lower
    if q > 2:
        e, x = 0, q
        while x > 2:
            x /= 2
            e += 1
        if x == 2:
            e += 1
            x = R(1)
        return tuple(v + e*w for v, w in zip(series(x, count), series(R(2), count), strict=True))
    z = (q-1)/(q+1)
    lo = 2*sum(z**i/i for i in range(1, 2*count, 2))
    return lo, lo + 2*z**(2*count+1)/((2*count+1)*(1-z*z))


@cache
def calculate(u, widths):
    """Use mass fractions, whereas the first program uses unnormalised counts."""
    k = len(widths)
    if min(widths) == 0:
        return R(1), ((R(0), R(0)),)*6, (R(0), R(0))
    half = sum(widths)/2
    centre = u + half
    s2 = sum(x*x for x in widths)/12
    s4 = sum(x**4 for x in widths)/80 + sum(((x*y)**2 for x, y in combinations(widths, 2)), R(0))/24
    c = factorial(k-1)*prod(widths)
    start = c/centre**k
    trial = tuple(start + c*s2*k*(k+1)/(2*h**(k+2)) for h in (u+2*half, u))
    a, b = s2/half**2, s4/half**4

    check(type(a) is R and type(b) is R, "rational moments")

    def plain(t):
        return start*power((half/centre)**2*t, k, False)

    def smooth(t):
        return start*power((half/centre)**2*t, k-1, True)

    two = tuple(weighted(a, b, plain, x) for x in (0, 1))
    nested = tuple(weighted(3*a, 5*b, smooth, x) for x in (0, 1)) if k >= 2 else two
    one = plain(a), (1-a)*plain(0) + a*plain(1)
    check(one[0] < two[0] <= nested[0] < nested[1] <= two[1] < one[1], "recount nesting")
    # Independent factorisations specific to k at most three.
    add = prod(widths)/u
    if k == 2:
        add /= u + sum(widths)
    if k == 3:
        add *= (2*u + sum(widths))/prod(u + x + y for x, y in combinations(widths, 2))
    q = 1 + add
    return q, (trial, two, nested, series(q, 2), series(q, 5), one), series(q, 75)


def events(state, table, branches, conditional):
    counts = Counter()
    for x, n in table.items():
        if not conditional or state[-1] == x[-1]:
            counts[frozenset(i for i in range(3) if state[i] == x[i])] += n
    all_masks = set(MASK.values())
    hits = {m for m in all_masks if any(g <= m for g in branches)}
    rest = all_masks - hits
    edges = [i for i in range(8) if MASK[i] in rest and not any(MASK[i] < j for j in rest)]
    return sum(counts.values()), sum(counts[m] for m in hits), tuple(counts[MASK[i]] for i in edges), edges


def subtract(first, second):
    return first[0]-second[1], first[1]-second[0]


def combine(weights, intervals):
    return tuple(sum(w*x for w, x in zip(weights, side, strict=True)) for side in zip(*intervals, strict=True))


def count_methods(stats, methods):
    for name, (l, h) in zip(NAMES[:6], methods, strict=True):
        pos, pct, ppm = stats[name]
        stats[name] = (pos + (l > 0), pct + (l > 0 and (h-l)*50 <= l),
                        ppm + (l > 0 and (h-l)*125000 <= l))


def stats():
    return Counter({name: (0, 0, 0) for name in NAMES[:6]})


def check_stats(group, observed):
    for name, values in observed.items():
        expected = group["all"]
        check(values == (expected["positive"], expected[name + "_pct"], expected[name + "_ppm"]),
              "precision totals")


def recount(archive, raw, report, forward):
    check(archive["reference_terms"] == 64 and archive["reference_dyadic_bits"] == 128, "prior series")
    positions = {}
    for law, key, exact_sign, order in report["cases"]:
        check((law, key) not in positions, "duplicate position")
        positions[law, key] = (exact_sign, order)
    check(len(positions) == 252 and report["sign_order"] == NAMES, "sign roster")
    old_nodes = archive["node_order"]
    rows = [(g["collection"] + "/" + g["target"] + "/" + ev["partition"], ev)
            for g in raw["results"] for ev in g["evaluations"]]
    local, mean, observed, traces = stats(), stats(), set(), {}
    locations = certified = 0
    close = []
    for old, (law, ev) in zip(archive["results"], rows, strict=True):
        check(old["law"] == law, "prior identity")
        table = {tuple(row[:4]): integer(row[-1]) for row in ev["diagnostics"]["joint_counts"]}
        total = sum(table.values())
        check(total == integer(old["n"]), "prior total")
        anchors = old["anchors"]
        check([tuple(a["state"]) for a in anchors] == list(table), "prior rows")
        weights = [R(n, total) for n in table.values()]
        node_pairs = zip(old_nodes, old["averaged_nodes"], ev["mgw"]["nodes"], strict=True)
        for index, (node, avg, stored) in enumerate(node_pairs):
            masks = [integer(i) for i in node["source_masks"]]
            groups = [MASK[i] for i in masks]
            key = "+".join("%02x" % i for i in masks)
            check(key == stored["key"] and masks == avg["source_masks"], "prior node")
            observed.add((law, key))
            expressions, intervals, references, nets = [R(1), R(1)], [[], []], [[], []], []
            for (state, n), prior, weight in zip(table.items(), anchors, weights, strict=True):
                check(n == integer(prior["count"]) and weight == exact(prior, "weight"), "prior weight")
                local_q = []
                for i, side in enumerate(("plus", "minus")):
                    previous = prior[side][index]
                    den, u, widths, edges = events(state, table, groups, i == 1)
                    check(edges == node["maximal_excluded_masks"], "maximal patterns")
                    check(den == integer(previous["pattern_denominator"]) and u == integer(previous["event_count"])
                          and widths == tuple(integer(x) for x in previous["maximal_pattern_counts"]), "event masses")
                    ratio, values, ref = calculate(R(u, den), tuple(R(x, den) for x in widths))
                    check(all(type(x) is R for pair in values for x in pair), "rational endpoints")
                    first = forward(u, widths)
                    check(first[0] == ratio == exact(previous, "exact_log_argument") and first[1] == values,
                          "independent local values")
                    enclosure(previous, values[0], ref, True)
                    local_q.append(ratio)
                    expressions[i] *= ratio**n
                    intervals[i].append(values)
                    count_methods(local, values)
                    unit = 1 << 225
                    references[i].append((R((ref[0]*unit)//1, unit), R(-((-ref[1]*unit)//1), unit)))
                    locations += 1
                nets.append(local_q[0]/local_q[1])
                enclosure(prior["net"][index], subtract(intervals[0][-1][0], intervals[1][-1][0]),
                          subtract(references[0][-1], references[1][-1]), False)
            average = []
            reference = []
            for i, side in enumerate(("plus", "minus")):
                values = [combine(weights, column) for column in zip(*intervals[i], strict=True)]
                average.append(values)
                ref = combine(weights, references[i])
                reference.append(ref)
                enclosure(avg[side], values[0], ref, True)
                count_methods(mean, values)
                check((expressions[i] == 1) == (ref == (0, 0)), "exact component zero")
                certified += 1
            q = expressions[0]/expressions[1]
            product_sign = "+" if q > 1 else "-" if q < 1 else "0"
            exact_sign, order = positions[law, key]
            check(exact_sign == product_sign, "product sign")
            signed = [subtract(x, y) for x, y in zip(*average, strict=True)]
            signed.extend(combine(weights, [series(value, m) for value in nets]) for m in (2, 5))
            ref_net = subtract(*reference)
            enclosure(avg["net"], signed[0], ref_net, False)
            check("".join(map(label, signed)) == order, "recomputed interval sign")
            check(all(label(v) in ("?", exact_sign) for v in signed), "wrong sign")
            if order[1] == "?" and order[2] == exact_sign:
                close.append([law, key, exact_sign])
            for side, argument, decimal in zip(("plus", "minus", "net"), (*expressions, q),
                                               stored["decimal80"][3:], strict=True):
                if argument == 1 and R(decimal) != 0:
                    traces[law, key, side] = R(decimal)
    check(traces == RESIDUALS, "stored decimal differences at exact zero")
    check(observed == set(positions) and len(close) == 8 and locations == 3924 and certified == 504,
          "complete current comparison")
    check_stats(report["local"], local)
    check_stats(report["average"], mean)
    return {"additional_mixture_signs": close, "local": locations, "average": certified,
            "exact_zero_residuals": [[*k, str(v)] for k, v in sorted(traces.items())]}


def main():
    check(len(sys.argv) in (1, 2), "optional output file")
    forward = runpy.run_path(str(HERE / "compare.py"))
    path = HERE / "results.json" if len(sys.argv) == 1 else Path(sys.argv[1])
    data = recount(read("analysis-normal.json.txt", REPORT), read("input-analysis.json.txt", INPUT),
                   json.loads(path.read_bytes())["office"], forward["box"])
    print(json.dumps(data, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
