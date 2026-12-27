#!/usr/bin/env python3
"""Compare local categorical component intervals by exact rational arithmetic.

All archive access is read-only. Uses no floating-point data to obtain
a bound or decide a sign. See EXECUTION.md and BASELINES.md.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from math import comb, factorial, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DATA = (HERE.parents[1] / "archive/retained-worktree-fragments-20261113/payload"
        "/shared-pending-v1/output/data/component-bound-screen-20261011")
ARCHIVE = "b9061eb4c84ff9d3a5372ce359df5b78524cb23b44e89177e4947ce7bfba633c"
METHODS = ("second", "moment", "mixture", "log2terms", "log5terms", "convex")
SIGN_METHODS = METHODS + ("net2terms", "net5terms")
PERCENT, PPM = Q(1, 100), Q(1, 250000)
ZERO = (Q(0), Q(0))
ONE = Q(1)
NODES = ("01+02+04", "01+02", "01+04", "02+04", "01+06", "02+05", "03+04", "01", "02",
         "04", "03+05+06", "03+05", "03+06", "05+06", "03", "05", "06", "07")
DAYS = ("later_block", "later_day_2017-12-24", "later_day_2017-12-25",
        "later_day_2017-12-26", "later_day_2018-01-10", "later_day_2018-01-11")
ROSTER = (
    ("UCI357", "original", 2, ("earlier_exposed", "later_exposed"), (2665, 9752), (19, 38)),
    ("UCI864", "original", 4, DAYS, (4950, 126, 1716, 1063, 997, 1048), (12, 1, 1, 1, 12, 1)),
    ("UCI864", "presence", 2, DAYS, (4950, 126, 1716, 1063, 997, 1048), (10, 1, 1, 1, 10, 1)),
)


def need(test, message):
    if test is not True:
        raise ValueError(message)


def same(left, right):
    """Distinguish JSON numbers and Booleans even in nested results."""
    return json.dumps(left, sort_keys=True, allow_nan=False) == json.dumps(right, sort_keys=True, allow_nan=False)


def distinct(pairs):
    out = dict(pairs)
    need(len(pairs) == len(out), "duplicate key")
    return out


def load_data():
    raw = (DATA / "input-analysis.json.txt").read_bytes()
    need(sha256(raw).hexdigest() == ARCHIVE, "archive identity")
    return json.loads(raw, object_pairs_hook=distinct)


def records(data):
    need(type(data["schema"]) is int and data["schema"] == 1
         and data["status"] == "completed_descriptive_reference", "archive schema")
    source = data["results"]
    need(len(source) == 3, "three groups")
    out = {}
    for entry, (collection, target, classes, parts, totals, sizes) in zip(source, ROSTER, strict=True):
        need(entry["collection"] == collection and entry["target"] == target
             and same(entry["classes"], list(range(classes))), "outcome identity")
        need(entry["source_order"] == ["light", "CO2", "temperature"], "source order")
        need(tuple(ev["partition"] for ev in entry["evaluations"]) == parts, "evaluation roster")
        for ev, part, total, size in zip(entry["evaluations"], parts, totals, sizes, strict=True):
            obs = ev["diagnostics"]
            cells, counts = obs["joint_counts"], {}
            need(len(cells) == size and same(obs["occupied_joint_states"], size)
                 and same(obs["n"], total), "declared row totals")
            for row in cells:
                need(type(row) is list and len(row) == 5 and all(type(i) is int for i in row), "integer fields")
                key = tuple(row[:4])
                need(key not in counts and 0 <= key[-1] < classes and row[4] > 0
                     and all(0 <= j < 4 for j in key[:3]), "unique supported rows")
                counts[key] = row[4]
            need(list(counts) == sorted(counts), "input row order")
            need(sum(counts.values()) == total, "total count")
            need(same([sum(n for z, n in counts.items() if z[3] == t) for t in range(classes)],
                      obs["target_counts"]), "target counts")
            nodes = ev["mgw"]["nodes"]
            need(tuple(x["key"] for x in nodes) == NODES, "18 reference nodes")
            refs = {}
            for node in nodes:
                label = node["key"]
                need(same(node["source_masks"], [int(i, 16) for i in label.split("+")]), "reference masks")
                values = node["decimal80"]
                need(len(values) == 6 and all(type(v) is str for v in values), "reference type")
                refs[label] = tuple(Q(v) for v in values[3:])
            out[collection + "/" + target + "/" + part] = (counts, refs)
    need(len(out) == 14 and sum(len(table) for table, _ in out.values()) == 109, "14 laws and 109 occupied rows")
    for group in ("original", "presence"):
        series = [out["UCI864/" + group + "/" + part][0] for part in DAYS]
        need(sum((Counter(t) for t in series[1:]), Counter()) == series[0], "days and block")
    for part in DAYS:
        coarsened = Counter()
        for z, c in out["UCI864/original/" + part][0].items():
            coarsened[z[:3] + (int(z[-1] > 0),)] += c
        need(coarsened == out["UCI864/presence/" + part][0], "target coarsening")
    return out


def subset(i, j):
    return i & j == i


def families(n):
    masks = range(1, 2**n)
    for size in range(1, 2**n):
        for group in combinations(masks, size):
            if all(not subset(i, j) for i in group for j in group if i != j):
                yield group


@lru_cache(maxsize=3)
def nodes(n):
    """Direct lattice order from containment of the minimal groups."""
    groups = list(families(n))
    need(len(groups) == (1, 4, 18)[n - 1], "complete node count")
    below = {g: tuple(h for h in groups if h != g and all(any(subset(y, x) for y in h) for x in g))
             for g in groups}
    info = {}
    for g in sorted(groups, key=lambda group: len(below[group])):
        label = "+".join(f"{i:02x}" for i in g)
        lower = tuple("+".join(f"{i:02x}" for i in h) for h in below[g])
        covered = {x for x in range(2**n) if any(subset(y, x) for y in g)}
        uncovered = set(range(2**n)) - covered
        maximal = sorted(x for x in uncovered if not any(subset(x, y) for y in uncovered - {x}))
        need(set(lower) <= set(info) and label not in info and len(maximal) > 0, "node order")
        info[label] = (lower, tuple(sorted(covered)), tuple(maximal))
    if n == 3:
        need(set(info) == set(NODES), "reference node bijection")
    return info


def inverted(masses):
    n = len(masses).bit_length() - 1
    need(n in (1, 2, 3) and len(masses) == 2**n and masses[-1] > 0
         and all(type(x) is int and x >= 0 for x in masses), "supported pattern counts")
    atoms = {}
    for name, (lower, covered, maximal) in nodes(n).items():
        u = sum(masses[x] for x in covered)
        widths = tuple(masses[x] for x in maximal)
        ratio = Q(sum(masses), u) / prod(atoms[p] for p in lower)
        need(ratio >= 1, "negative component")
        atoms[name] = ratio
        yield name, u, widths, ratio


def alternate(u, widths):
    """Keep distinct indices even when widths agree."""
    result = ONE
    for degree in range(len(widths) + 1):
        p = prod(u + sum(part) for part in combinations(widths, degree))
        result = result * p if degree % 2 else result / p
    return result


@lru_cache(maxsize=12000)
def small_log(h, terms):
    need(type(h) is Q and ONE <= h <= 2 and type(terms) is int and terms > 0, "series domain")
    z = (h - 1) / (h + 1)
    power, total = z, Q(0)
    for j in range(terms):
        total += 2 * power / (2*j + 1)
        power *= z*z
    return total, total + 2 * power / ((2*terms + 1) * (1 - z*z))


def logarithm(x, terms):
    need(type(x) is Q and x > 0, "log domain")
    need(type(terms) is int and terms > 0, "series domain")
    if x < 1:
        lo, hi = logarithm(1/x, terms)
        return -hi, -lo
    e = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 1 << e:
        e -= 1
    h = x / (1 << e)
    need(1 <= h < 2, "range reduction")
    lo, hi = small_log(h, terms)
    a, b = small_log(Q(2), terms)
    return lo + e*a, hi + e*b


def plus(left, right, weight):
    return left[0] + weight * right[0], left[1] + weight * right[1]


def minus(left, right):
    return left[0] - right[1], left[1] - right[0]


def sign(bounds):
    lo, hi = bounds
    need(type(lo) is Q and type(hi) is Q and lo <= hi, "interval endpoints")
    return "+" if lo > 0 else "-" if hi < 0 else "0" if lo == hi else "?"


def measured(bounds):
    lo, hi = bounds
    need(type(lo) is Q and type(hi) is Q and 0 <= lo <= hi and (lo > 0 or hi == 0), "component interval")
    if lo == 0:
        return (0, 0, 0)
    eps = (hi - lo) / (2 * lo)
    return (1, int(eps <= PERCENT), int(eps <= PPM))


def shape(k, r, x, mix):
    need(type(k) is int and k >= 1 and type(r) is Q and type(x) is Q
         and type(mix) is bool and 0 < r < 1 and 0 <= x <= 1, "offset range")
    y = r*r*x
    if mix:
        need(k >= 2, "integrated power needs k at least two")
        return sum(comb(k - 1, i) * y**(i//2) for i in range(1, k, 2)) / ((k - 1)*(1-y)**(k-1))
    return sum(comb(k, i) * y**(i//2) for i in range(0, k + 1, 2)) / (1-y)**k


def extremes(a, b, f):
    need(type(a) is Q and type(b) is Q and 0 <= a <= 1 and a*a <= b <= a, "moment feasibility")
    if a*a == b:
        return f(a), f(a)
    if a == b:
        z = (1-a)*f(Q(0)) + a*f(ONE)
        return z, z
    x, y = b/a, (a-b)/(1-a)
    p, q = a*a/b, (b-a*a)/(1-2*a+b)
    need(0 < y < a < x < 1 and 0 < p < 1 and 0 < q < 1, "extreme support")
    need((p*x, p*x*x) == (a, b) and ((1-q)*y+q, (1-q)*y*y+q) == (a, b), "extreme moments")
    return (1-p)*f(Q(0)) + p*f(x), (1-q)*f(y) + q*f(ONE)


def small_ratio(k, r, j, a):
    s, t = 1-r, 1+r
    if k == 1:
        return 1 + j/s
    if k == 2:
        return 1 + j/(s*t)
    need(k == 3, "at most three widths")
    e = 2*r*r*(1-3*a)
    g = s*t*t + e*t - j/2
    need(e > 0 and g > 0, "positive cubic denominator")
    return 1 + j/(s*g)


def switch(k, c, d):
    need(type(k) is int and k >= 1 and type(c) is Q and type(d) is Q and c > 0 and d > 0,
         "positive switch inputs")
    return c*d*(1+(1+2*d)**(-k-4)) - sum((1+d)**(-j) for j in range(1, k+3))


def position(z):
    return int(z > 0) - int(z < 0)


def taylor(u, k, mu, v, m, factor, j):
    """Use original units first, then compare with the dimensionless quantities."""
    end = u + 2*mu
    x = u + mu
    w = factor * k*(k+1)*v/2
    four = factor * k*(k+1)*(k+2)*(k+3)*m/24
    l2, u2 = j + w/end**(k+2), j + w/u**(k+2)
    mid = j + w/x**(k+2)
    l4 = mid + four/x**(k+4)
    u4 = mid + four*(1/u**(k+4)+1/end**(k+4))/2
    raw = mid + four/u**(k+4)
    rect = factor/u**k
    d = mu/u
    b = k*(k+1)*v/(2*mu**2)
    c = (k+2)*(k+3)*m/(24*v*mu**2)
    need(m <= 3*v*v and m <= v*mu**2 and (k > 1 or 5*m == 9*v*v), "fourth moment bounds")
    need(c <= b and 2*k*c <= (k+2)*b, "moment ratio")
    need(u2 == rect*((1+d)**-k + b*d*d), "second-order scaling")
    comparison = switch(k, c, d)
    need(u4 - u2 == rect*b*d**3*comparison, "switch identity")
    need(u2 > rect or u4 < u2, "rectangle implication")
    need(l2 < l4 < u4 < raw and min(rect, u2, u4) == min(rect, u4), "Taylor comparison")
    return (l2, u2), (l4, u4), (rect, raw, comparison)


def box(u_count, widths):
    need(type(u_count) is int and u_count > 0 and type(widths) is tuple and len(widths) in (1, 2, 3)
         and all(type(w) is int and w >= 0 for w in widths), "box inputs")
    return enclosed(u_count, widths)


@lru_cache(maxsize=16384)
def enclosed(u_count, widths):
    u = Q(u_count)
    ratio = alternate(u, widths)
    if 0 in widths:
        need(ratio == 1, "zero width")
        return ratio, (ZERO,)*len(METHODS), "zero", "zero", "zero", ZERO
    k = len(widths)
    mu = Q(sum(widths), 2)
    v = Q(sum(w*w for w in widths), 12)
    m = 3*v*v - Q(sum(w**4 for w in widths), 120)
    need(m == Q(sum(w**4 for w in widths), 80)
         + Q(sum(i*i*j*j for i, j in combinations(widths, 2)), 24), "central moments")
    r, a, b = mu/(u+mu), v/mu**2, m/mu**4
    factor = Q(factorial(k-1)*prod(widths))
    j = factor/(u+mu)**k
    need(0 < a*a < b < a < 1, "strict moment support")
    need(small_ratio(k, r, j, a) == ratio > 1, "small-width ratio")
    second, paired, (rect, _raw, difference) = taylor(u, k, mu, v, m, factor, j)

    def f(x):
        return j*shape(k, r, x, False)

    ma = extremes(a, b, f)
    convex = f(a), (1-a)*j + a*f(ONE)
    mixed = ma
    if k >= 2:
        need((3*a)**2 < 5*b < 3*a < 1, "mixture support")
        mixed = extremes(3*a, 5*b, lambda y: j*shape(k, r, y, True))
        need(ma[0] < mixed[0] < mixed[1] < ma[1], "mixture nesting")
    else:
        need(3*a == 5*b == 1, "one-width fallback")
    need(f(ONE) == rect*(1+(1+2*mu/u)**(-k))/2, "endpoint chord")
    need(second[0] < paired[0] < ma[0] and ma[1] < min(second[1], paired[1]), "Taylor nesting")
    need(convex[0] < ma[0] < ma[1] < convex[1] < f(ONE) < rect, "moment nesting")
    log2, log5 = logarithm(ratio, 2), logarithm(ratio, 5)
    need(measured(log2)[1] == measured(log5)[2] == 1, "series thresholds")
    ref = logarithm(ratio, 72)
    need(log2[0] <= log5[0] <= ref[0] <= ref[1] <= log5[1] <= log2[1], "series nesting")
    need(mixed[0] < ref[0] <= ref[1] < mixed[1], "directed reference")
    narrow = logarithm(1 + min(widths)/u, 72)
    need(narrow[0] > ref[1] or k == 1 and narrow == ref, "one-width check")
    methods = second, ma, mixed, log2, log5, convex
    # Compare upper bounds without inferring equality from overlapping enclosures.
    vs = "".join("<" if narrow[1] < hi else ">" if narrow[0] > hi else "?" for _, hi in methods)
    best = "rectangle" if rect < paired[1] else "paired" if paired[1] < rect else "tie"
    return ratio, methods, {-1: "paired", 0: "tie", 1: "second"}[position(difference)], best, vs, ref


def positive(box_record):
    return box_record[0] > 1


def resolve(bits):
    return {key: bits.count(key) for key in ("+", "-", "0", "?")}


def test_position(old, new):
    # Subintervals preserve all signs previously established.
    need(old == "?" or new == old, "loss of established sign")


def precision(methods):
    return tuple(measured(x) for x in methods)


class Coverage:
    def __init__(self):
        self.by_width = {k: Counter() for k in (0, 1, 2, 3)}
        self.rows = 0

    def add(self, k, intervals):
        self.rows += 1
        need(k in (1, 2, 3) and len(intervals) == len(METHODS), "coverage width")
        results = precision(intervals)
        need(len({p for p, _, _ in results}) == 1, "positive domain agreement")
        for slot in (k, 0):
            row = self.by_width[slot]
            row["checked"] += 1
            row["positive"] += results[0][0]
            for (method, (_, pct, ppm)) in zip(METHODS, results, strict=True):
                row[method + "_pct"] += pct
                row[method + "_ppm"] += ppm

    def result(self):
        return {str(k) if k else "all": dict(sorted(c.items())) for k, c in self.by_width.items()}


def reference_interval(ratio, reference):
    need(type(ratio) is Q and ratio >= 1 and (ratio == 1) == (reference == ZERO), "component reference")
    # Keep the weighted directed reference small when denominators differ.
    unit = 1 << 288
    lo = Q((reference[0]*unit)//1, unit)
    hi = Q(-((-reference[1]*unit)//1), unit)
    need(lo <= reference[0] <= reference[1] <= hi and hi-lo < Q(1, 10**65), "outward grid")
    return lo, hi


def validation(row, counts, conditional):
    mass = [0]*8
    for obs, weight in counts.items():
        if not conditional or obs[-1] == row[-1]:
            pattern = sum(1 << i for i in range(3) if obs[i] == row[i])
            mass[pattern] += weight
    return dict((key, (u, w, ratio)) for key, u, w, ratio in inverted(mass))


def agreement(node, ratio, interval, exact_sign):
    status = sign(interval)
    need(status in ("?", exact_sign), f"wrong interval sign at {node}")
    need(exact_sign == ("+" if ratio > 1 else "-" if ratio < 1 else "0"), "exact product mismatch")
    return status


def compare_log(x, interval):
    return interval[0] - Q(1, 10**12) < x < interval[1] + Q(1, 10**12)


class Stats:
    def __init__(self):
        self.pair, self.best = Counter(), Counter()
        self.simple = {method: Counter() for method in METHODS}

    def add(self, item):
        if positive(item):
            self.pair[item[2]] += 1
            self.best[item[3]] += 1
            for key, cmp in zip(METHODS, item[4], strict=True):
                self.simple[key][cmp] += 1

    def summary(self, n):
        for counter in [self.pair, self.best] + list(self.simple.values()):
            need(sum(counter.values()) == n, "endpoint comparison coverage")
        return {"Taylor_winner": dict(self.pair), "minimum": dict(self.best),
                "one_width_vs_upper": {k: dict(v) for k, v in self.simple.items()}}


def evaluate(samples):
    local, mean, endpoints = Coverage(), Coverage(), Stats()
    keys = list(nodes(3))
    resolved = {method: [] for method in SIGN_METHODS}
    direct, cases, nonzero_refs, touched = [], [], 0, Counter()
    for law, (counts, refs) in samples.items():
        total = sum(counts.values())
        observations = [(n, validation(z, counts, False), validation(z, counts, True))
                        for z, n in counts.items()]
        for key in NODES:
            need(key in keys, "missing evaluation node")
            k = len(nodes(3)[key][2])
            weights = []
            products = [ONE, ONE]
            summed = [[ZERO for _ in METHODS] for _ in range(2)]
            reference = [ZERO, ZERO]
            combined = [ZERO, ZERO]
            for count, first, second in observations:
                weight = Q(count, total)
                weights.append(weight)
                for i, component in enumerate((first, second)):
                    u, widths, classical = component[key]
                    item = box(u, widths)
                    ratio, intervals = item[:2]
                    need(len(widths) == k and ratio == classical, "ordinary inversion")
                    local.add(k, intervals)
                    endpoints.add(item)
                    ref = reference_interval(ratio, item[5])
                    reference[i] = plus(reference[i], ref, weight)
                    products[i] *= ratio**count
                    for j, bounds in enumerate(intervals):
                        summed[i][j] = plus(summed[i][j], bounds, weight)
                signed = first[key][2]/second[key][2]
                for j, terms in enumerate((2, 5)):
                    combined[j] = plus(combined[j], logarithm(signed, terms), weight)
            need(sum(weights) == 1 and len(weights) == len(counts), "complete mean")
            for component, values in enumerate(summed):
                mean.add(k, values)
                l, h = reference[component]
                need(all(lo <= l <= h <= hi for lo, hi in values), "average containment")
            ratio = products[0]/products[1]
            status = "+" if ratio > 1 else "-" if ratio < 1 else "0"
            direct.append(status)
            net = minus(*reference)
            need(sign(net) == status or status == "0" and net[0] <= 0 <= net[1], "directed sign check")
            need(all(compare_log(x, limits) for x, limits in zip(refs[key], (*reference, net), strict=True)),
                 "published decimals")
            recorded = refs[key][2]
            if status == "0":
                nonzero_refs += int(recorded != 0)
            else:
                need((recorded > 0) if status == "+" else (recorded < 0), "reference sign")
            intervals = [minus(a, b) for a, b in zip(*summed, strict=True)] + combined
            marks = {}
            for method, interval in zip(SIGN_METHODS, intervals, strict=True):
                mark = agreement(key, ratio, interval, status)
                need(interval[0] <= net[0] <= net[1] <= interval[1] or
                     method.startswith("net") and interval == ZERO and status == "0", "signed containment")
                resolved[method].append(mark)
                marks[method] = mark
                if mark == "?" and Q(0) in interval:
                    touched[method] += 1
            for old, new in (("convex", "moment"), ("second", "moment"),
                             ("moment", "mixture"), ("log2terms", "log5terms"),
                             ("net2terms", "net5terms")):
                test_position(marks[old], marks[new])
            cases.append([law, key, status, "".join(marks[m] for m in SIGN_METHODS)])
    need(local.rows == 3924 and mean.rows == 504 and len(cases) == 252
         and len({(law, node) for law, node, *_ in cases}) == 252, "evaluation counts")
    actual = resolve(direct)
    totals = {m: resolve(bits) for m, bits in resolved.items()}
    for m in SIGN_METHODS:
        need(len(resolved[m]) == sum(totals[m].values()) == 252, "complete sign coverage")
    need(list(actual.values()) == [89, 15, 148, 0]
         and list(totals["second"].values()) == [45, 4, 148, 55], "original signs")
    for group, expected in ((local, (2085, 957, 313)), (mean, (184, 21, 0))):
        row = group.by_width[0]
        need((row["positive"], row["second_pct"], row["second_ppm"]) == expected, "original thresholds")
        need(row["log2terms_pct"] == row["log5terms_ppm"] == row["positive"], "series guarantees")
    return {"local": local.result(), "average": mean.result(), "exact": actual,
            "nonzero_recorded_for_exact_zero": nonzero_refs, "signed": totals,
            "unresolved_touching_zero": dict(touched), "bounds": endpoints.summary(2085),
            "sign_order": list(SIGN_METHODS), "case_columns": ["law", "node", "exact", "interval_signs"],
            "cases": cases}


def grid():
    totals = []
    for n, expected in enumerate((3, 108, 39366), 1):
        checked, flat, dropped = 0, 0, 0
        comparisons = Stats()
        for data in product((0, 1, 2), repeat=(1 << n)-1):
            for _, u, widths, classical in inverted(data + (1,)):
                checked += 1
                item = box(u, widths)
                need(item[0] == classical, "grid equivalence")
                comparisons.add(item)
                if 0 in widths:
                    flat += 1
                    keep = tuple(w for w in widths if w)
                    if keep:
                        need(alternate(Q(u), keep) > 1 == classical, "deleting a zero width")
                        dropped += 1
        need(checked == expected, "grid count")
        totals.append(dict(sources=n, cases=checked, zero=flat, deleted_failure=dropped,
                           bounds=comparisons.summary(checked-flat)))
    need(sum(row["zero"] for row in totals) == 19159
         and sum(row["deleted_failure"] for row in totals) == 11676, "grid support totals")
    return totals


def example_checks():
    corners = ((5, 5), (1, 9), (2, 8))
    expected = (Q(1, 3), Q(427, 1025), Q(931, 2550))
    details = []
    for widths, c in zip(corners, expected, strict=True):
        d = Q(5, 3)
        example = box(3, widths)
        v = Q(sum(i*i for i in widths), 12)
        m = 3*v*v - Q(sum(i**4 for i in widths), 120)
        need(c == 20*m/(24*v*25), "shape factor")
        need(example[2] == ("paired" if widths == (5, 5) else "second")
             and example[3] == "rectangle", "shape reversal")
        need(example[1] == box(6, tuple(2*w for w in widths))[1], "rescaling")
        left, right = Q(0), Q(20)
        for _ in range(40):
            mid = (left + right) / 2
            diff = switch(2, c, mid)
            need(diff != 0, "bisection found an exact rational root")
            if diff < 0:
                left = mid
            else:
                right = mid
        need(switch(2, c, left) < 0 < switch(2, c, right) and right-left == Q(20, 2**40),
             "strict root bracket")
        details.append(dict(widths=list(widths), c=str(c), d=str(d), test=str(switch(2, c, d)),
                            interval=[str(left), str(right)]))
    need(box(2, (1, 1))[3] == "paired", "paired minimum")
    need(box(1, (2, 2))[3] == "rectangle", "rectangle minimum")
    need(box(3, (5, 5))[4][0] == "<", "simple one-width comparison")
    # Exact equality at a chosen scalar d. No claim about attainability by uniforms.
    need(switch(2, Q(15, 16)/(1+Q(1, 3)**6), ONE) == 0, "scalar tie")
    # Symmetric laws with the wrong fourth moment for one width.
    for d, h in ((4, Q(3, 8)), (6, Q(1, 4))):
        v, m = h*h/3, h**4/3
        need(m == 3*v*v <= v and Q(1, 1+d) + v*d*d < 1 and switch(1, m/(2*v), Q(d)) > 0,
             "single-width shape is essential")
    for a, b in ((Q(0), Q(0)), (ONE, ONE), (Q(1, 2), Q(1, 4)), (Q(1, 2), Q(1, 2))):
        lo, hi = extremes(a, b, lambda x: x**3)
        need(lo == hi == (a**3 if a*a == b else a), "degenerate moment law")
    need(sign((Q(0), ONE)) == sign((-ONE, Q(0))) == "?" and sign(ZERO) == "0", "endpoint contact")
    return details


def compute():
    samples = records(load_data())
    examples = example_checks()
    small = grid()
    empirical = evaluate(samples)
    return {"source_sha256": ARCHIVE, "comparisons": examples, "grid": small, "office": empirical}


def main():
    need(sys.argv[1:] in ([], ["--emit"]), "use --emit for new output or no arguments to compare")
    report = compute()
    encoded = json.dumps(report, indent=2, allow_nan=False, sort_keys=True) + "\n"
    if sys.argv[1:]:
        print(encoded, end="")
        return
    need((HERE / "results.json").read_bytes() == encoded.encode(), "stored results")
    print("39477 grid checks, 3924 local and 504 averaged component intervals, 252 exact signs.")
    print("All six component methods and eight sign comparisons agree with the stored results.")


if __name__ == "__main__":
    main()
