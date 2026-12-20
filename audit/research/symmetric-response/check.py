"""Finite checks for the symmetric-response result. The analytic proof does not use this grid."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, floor, isfinite, log, log2
from pathlib import Path
import runpy
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
SIGNS = (1, -1)
KEYS = tuple(product(SIGNS, repeat=3))
PAIRS = tuple(product(SIGNS, repeat=2))
A = (14, 2, 9, 7, 5, 11, 4, 12)
B = (12, 4, 11, 5, 7, 9, 2, 14)


def need(ok, what):
    if not ok:
        raise ValueError(what)


def table(cells):
    need(len(cells) == 8 and all(type(n) is int and n >= 0 for n in cells) and sum(cells), "counts")
    return dict(zip(KEYS, cells, strict=True))


def margin(cells, indices):
    out = Counter()
    for key, n in cells.items():
        out[tuple(key[i] for i in indices)] += n
    return out


def products(cells):
    """Integer powers of ratios, in order union, first, second, pair."""
    total = sum(cells.values())
    target = margin(cells, [2])
    both = margin(cells, [0, 1])
    ratios = [F(1)] * 4
    for (r, c, y), n in cells.items():
        if not n:
            continue
        pools = [(total - both[-r, -c], target[y,] - cells[-r, -c, y])]
        for j, v in enumerate([r, c]):
            pools.append((margin(cells, [j])[v,], margin(cells, [j, 2])[v, y]))
        pools.append((both[r, c], n))
        for i, (mass, hits) in enumerate(pools):
            ratios[i] *= F(hits * total, mass * target[y,]) ** n
    return tuple(ratios)


def decision(cells, indices, false_cost=1, miss_cost=1):
    """For each observed value, minimize expected cost. Use silence at equality."""
    pairs = margin(cells, [*indices, 2])
    errors = [0, 0]
    for key in margin(cells, indices):
        pos, neg = (pairs[(*key, y)] for y in SIGNS)
        if neg * false_cost < pos * miss_cost:
            errors[0] += neg
        else:
            errors[1] += pos
    return (*errors, false_cost * errors[0] + miss_cost * errors[1])


def compiled(cells, ratios):
    import numpy as np
    import pid_core_rs as pid

    rows = [key for key, n in cells.items() for _ in range(n)]
    columns = [np.array([int(v == 1) for v in column], dtype=np.int64).reshape(-1, 1)
               for column in zip(*rows, strict=True)]
    sx = pid.compute_categorical_sxpid2(*columns)
    minimum = pid.compute_categorical_imin_pid2(*columns)
    union, first, second, pair = ratios
    result = []
    for value, actual in (
        (union, [getattr(sx, key).net_nats for key in ("redundancy", "unique_s1", "unique_s2", "synergy")]),
        (min(first, second), [getattr(minimum, key + "_nats") for key in
                              ("redundancy", "unique_s1", "unique_s2", "synergy")])):
        for ratio, answer in zip((value, first / value, second / value, pair * value / (first * second)),
                                 actual, strict=True):
            reference = (log(ratio.numerator) - log(ratio.denominator)) / len(rows)
            need(isfinite(answer) and abs(reference - answer) <= 2e-14, "compiled value in nats")
            result.append(abs(reference - answer))
    return max(result)


def symmetric(check):
    totals = Counter()
    neighbors = defaultdict(dict)
    for weight in range(1, 13):
        for a in range(weight + 1):
            for b in range(weight - a + 1):
                for c in range(weight - a - b + 1):
                    d = weight - a - b - c
                    cells = table((a, b, c, d, d, c, b, a))
                    ratios = products(cells)
                    check(cells, ratios)
                    pooled, r, v, joint = ratios
                    ratio = pooled / min(r, v)
                    e1, e2, pair = [decision(cells, index)[2] for index in ([0], [1], [0, 1])]
                    x, h = abs(a - b), abs(c - d)
                    need(pair == min(e1, e2) == weight - x - h, "unit loss")
                    s = F(a + b, weight)
                    totals["tables"] += 1
                    if s in (0, 1):
                        need(ratio == 1 and r == v == joint, "absent group")
                        totals["boundary"] += 1
                        continue
                    u = (s * (2 - s)) ** (-2 * (a + b)) * ((1 - s) * (1 + s)) ** (-2 * (c + d))
                    need(1 <= ratio <= u <= F(4, 3) ** (2 * weight), "bounds")
                    need((ratio == 1) == (joint == 1) == (x == h == 0), "independence")
                    need((ratio == u) == (x + h == weight), "signed copy")
                    need((u == F(4, 3) ** (2 * weight)) == (s == F(1, 2)), "peak")
                    for axis, (vary, fixed) in enumerate(((x, h), (h, x))):
                        values = neighbors[axis, weight, a + b, fixed]
                        need(values.setdefault(vary, ratio) == ratio, "orientation")
    for (axis, _, _, _), cases in neighbors.items():
        sequence = [cases[i] for i in sorted(cases)]
        for lo, hi in zip(sequence[:-1], sequence[1:], strict=True):
            need(lo < hi, "coordinate increase")
            totals["adjacent" + str(axis)] += 1
    need(totals["tables"] == comb(16, 4) - 1 == 1819 and totals["boundary"] == 180, "finite grid")
    need(totals["adjacent0"] == totals["adjacent1"] > 0, "neighbor grid")
    print("Reversal symmetry", dict(totals))


def log_interval(value):
    w = (value - 1) / (value + 1)
    need(isinstance(w, F) and abs(w) < F(1, 2), "series domain")
    centre = sum(2 * w ** k / k for k in range(1, 32, 2))
    remainder = 2 * abs(w) ** 33 / (33 * (1 - w * w))
    return centre - remainder, centre + remainder


def bracket(check):
    """Use actual integer counts, independent of the closed formula for L."""
    divisor = log_interval(F(2))
    values = []
    for q, joint, mgw, saving in [(500, 117144, 63067, 0), (796, 116973, 62547, 13), (797, 117240, 62535, 16)]:
        cells = {(r, c, y): (q + r*y*250 if r == c else 1000-q + r*y*125) for r, c, y in KEYS}
        n = sum(cells.values())
        need(n == 4000 and min(cells.values()) > 0, "positive bracket")
        ratios = products(cells)
        check(cells, ratios)
        values.append(ratios)
        for union, displayed in ((False, joint), (True, mgw)):
            bounds = [F(0), F(0)]
            for (r, c, y), count in cells.items():
                pool = [(key, k) for key, k in cells.items()
                        if ((key[0] == r or key[1] == c) if union else key[:2] == (r, c))]
                interval = log_interval(F(2 * sum(k for key, k in pool if key[2] == y), sum(k for _, k in pool)))
                for i in range(2):
                    bounds[i] += count * interval[i] / n
            need(F(2*displayed-1, 2_000_000) < bounds[0]/divisor[1] <=
                 bounds[1]/divisor[0] < F(2*displayed+1, 2_000_000), "rounded bits")
        need(decision(cells, [0, 1], 4)[2] == 2000 - saving, "bracket loss")
        need(all(decision(cells, [i], 4) == (0, 2000, 2000) for i in range(2)), "baseline")
    a, b, c = values
    need(a[1:3] == b[1:3] == c[1:3] and b[3] < a[3] < c[3] and c[0] < b[0] < a[0], "root bracket")


def unequal(check, second=B):
    tables = [table(A), table(second)]
    a, b = tables
    need(all(margin(a, axes) == margin(b, axes) for axes in [(0, 1), (0, 2), (1, 2)]), "pair tables")
    need(products(a) == products(b), "atoms")
    need(all(a[r, c, y] == b[-r, -c, -y] for r, c, y in KEYS), "reversal")
    for i, cells in enumerate(tables):
        check(cells, products(cells))
        need(all(decision(cells, [j], 4) == (0, 32, 32) for j in range(2)), "single cost")
        need(decision(cells, [0, 1], 4) == ((2, 18, 26), (0, 32, 32))[i], "pair cost")
        need(decision(cells, [0]) == decision(cells, [0, 1]) == (9, 9, 18), "unit loss")
        need(all(cells[r, c, 1] != 4*cells[r, c, -1] for r, c in PAIRS), "alarm tie")
    prev = None
    for k in range(13):
        cells = {(r, c, y): 16 + 4*r*y + k*r*c*y for r, c, y in KEYS}
        reverse = {key: cells[tuple(-v for v in key)] for key in KEYS}
        ratios = products(cells)
        check(cells, ratios)
        need(ratios == products(reverse) and ratios[2] == 1, "fixed pair tables")
        need(ratios[0] > 1 if k <= 3 else ratios[0] < 1, "asymmetric sign")
        need(prev is None or ratios[0] < prev, "asymmetric decrease")
        need(decision(cells, [0, 1])[2] == 64 - 4 * max(4, k), "asymmetric loss")
        prev = ratios[0]


def check_ink(grid, alarm):
    ns = "{http://www.w3.org/2000/svg}"
    def rows(svg):
        return list(ET.fromstring(svg).iter(ns + "text"))
    targets = [n.text for n in rows(grid) if n.get("font-size") == "8.3"]
    expected = []
    for b in reversed(range(5)):
        for a in range(5):
            cells = {(r, c, y): 4 + r*y*(a if r == c else b) for r, c, y in KEYS}
            pool, r, c, _ = products(cells)
            ratio = pool / min(r, c)
            expected.append(f"{log2(ratio) / 32:.3f}")
    need(expected == targets and len(targets) == 25, "map numbers")
    errors = [n.text for n in rows(grid) if n.text.endswith("%")]
    need(errors == ["50%", "50%", "25%", "25%", "0%", "0%"], "accuracy")
    labels = [n.text for n in rows(alarm) if " / 16" in n.text]
    need(labels == [f"{n} / 16" for n in (*A[::2], *B[::2])], "row totals")
    rects = list(ET.fromstring(alarm).iter(ns + "rect"))
    for j, n in enumerate((*A[::2], *B[::2])):
        start = 49 + 190 * (j // 4)
        marks = [(float(r.get("x")), r.get("fill")) for r in rects
                 if r.get("height") == "9.00" and r.get("width") == "6.00" and
                 float(r.get("y")) == 96 + 18 * (j % 4) and start <= float(r.get("x")) < start + 120]
        need(marks == [(start + 7.5*i, "#1F6968" if i < n else "#D2E0E2") for i in range(16)], "marks")
    need([float(r.get("x")) for r in rects if r.get("height") == "72.00" and r.get("fill") == "#743E37"]
         == [137.70, 327.70], "alarm boundaries")
    for line in ("2 false alarms   ·   18 misses   ·   cost 26", "0 false alarms   ·   32 misses   ·   cost 32",
                 "Save 6, pay 4. Buy both.", "Save 0, pay 4. Keep one."):
        need(line in alarm, "cost text")


def check_cost(text):
    """Reconstruct every point and interval from the four-by-two count tables."""
    ns = "{http://www.w3.org/2000/svg}"
    svg = ET.fromstring(text)
    labels = ["".join(el.itertext()) for el in svg.iter(ns + "text")]
    need("Second case   0.796 < q < 0.797" in labels and "First case   q = 1/2" in labels,
         "two populations")
    axis = lambda p: f"{float(58 + 212*p):.2f}"
    alarm = [e for e in svg.iter(ns + "line") if e.get("stroke-dasharray")]
    need(len(alarm) == 1 and alarm[0].get("x1") == alarm[0].get("x2") == axis(F(4, 5))
         and "One miss costs 1 unit. A false alarm costs 4. Sound the alarm above 4/5." in labels,
         "cost threshold")
    circles = [(e.get("cx"), e.get("cy")) for e in svg.iter(ns + "circle")]
    ticks = [(e.get("x1"), e.get("x2"), e.get("y1"), e.get("y2"))
             for e in svg.iter(ns + "line") if e.get("stroke") == "#1F6968"]
    paths = [(e.get("x1"), e.get("x2"), e.get("y1"), e.get("y2"))
             for e in svg.iter(ns + "line") if e.get("stroke") == "#596A73"]
    expected_c, expected_t, expected_p = [("71.00", "66.00")], [("164.00", "164.00", "62.00", "70.00")], []
    for i, (r, c) in enumerate(PAIRS):
        base, left, right = (F(m + r*k, 2*m) for q in (500, 796, 797)
                             for m, k in [(q, 250) if r == c else (1000-q, 125)])
        lo, hi = sorted((left, right))
        row = "(" + ", ".join("+" if x == 1 else "−" for x in (r, c)) + ")"
        at = labels.index(row)
        interval = f"0.{floor(10_000*lo):04d}–0.{ceil(10_000*hi):04d}"
        need(labels[at+1:at+3] == [f"{float(base):.3f}", interval], "outward bounds")
        need(base < F(4, 5) and ((lo > F(4, 5)) if i == 1 else (hi < F(4, 5))),
             "threshold crossing")
        y = 88 + 21.5*i
        dot, tick = axis(base), axis((lo+hi)/2)
        expected_c.append((dot, f"{y:.2f}"))
        expected_t.append((tick, tick, f"{y-4:.2f}", f"{y+4:.2f}"))
        expected_p.append((dot, tick, f"{y:.2f}", f"{y:.2f}"))
    need((circles, ticks, paths) == (expected_c, expected_t, expected_p), "cost coordinates")
    # bracket() verifies the rounding and the two losses by independent counting.
    need("Joint information in both cases   0.117144 bits" in labels and
         "Mean saving from the pair   0 in the first case, 0.00325–0.00400 cost units per observation in the second." in labels,
         "cost footer")


def figures():
    directory = HERE / "figures"
    regenerated = runpy.run_path(str(directory / "draw.py"))["figures"]()
    need(set(regenerated) == {"symmetric-response", "equal-information"}, "figure names")
    for name, text in regenerated.items():
        need(text.encode() == (directory / (name + ".svg")).read_bytes(), "changed SVG")
    grid, alarm = (regenerated[name] for name in ("symmetric-response", "equal-information"))
    check_ink(grid, alarm)
    return grid, alarm


def main():
    need(sys.argv[1:] in [[], ["--compiled"]], "use no argument or --compiled")
    results = []

    def accept(cells, ratios):
        results.append(compiled(cells, ratios) if sys.argv[1:] else None)

    symmetric(accept)
    bracket(accept)
    unequal(accept)
    grid, alarm = figures()
    cost = (HERE / "figures/contextual-cost.svg").read_text()
    check_cost(cost)
    changed = (("map numbers", grid.replace("0.415</text>", "0.414</text>"), alarm),
               ("accuracy", grid.replace("25%", "24%", 1), alarm),
               ("row totals", grid, alarm.replace("14 / 16", "13 / 16")),
               ("marks", grid, alarm.replace('x="49.00" y="96.00"', 'x="50.00" y="96.00"')),
               ("alarm boundaries", grid, alarm.replace('x="137.70"', 'x="130.20"')),
               ("cost text", grid, alarm.replace("18 misses", "17 misses")))
    tests = [(error, check_ink, (g, a)) for error, g, a in changed]
    tests.extend((reason, check_cost, (cost.replace(old, new, 1),)) for reason, old, new in [
        ("two populations", "0.796", "0.795"), ("cost threshold", "4/5", "3/5"),
        ("outward bounds", "0.8063", "0.8064"), ("cost coordinates", "229.11", "227.11"),
        ("cost footer", "0.00325", "0.03250")])
    tests.extend([("counts", table, ((True,) + A[1:],)), ("counts", table, ((1.0,) + A[1:],)),
                  ("pair tables", unequal, (accept, (11, 5) + B[2:])),
                  ("reversal", unequal, (accept, A)), ("series domain", log_interval, (F(3),))])
    for reason, test, arguments in tests:
        try:
            test(*arguments)
        except ValueError as exc:
            need(str(exc) == reason, "unexpected rejection " + str(exc))
        else:
            raise ValueError("missed " + reason)
    need(len(results) == 1837 and len(tests) == 16, "execution counts")
    print(len(results), "tables, six decimal enclosures, three figures and", len(tests), "negative controls")
    if sys.argv[1:]:
        print("Eight atom comparisons per table, maximum absolute difference in nats", max(results))


if __name__ == "__main__":
    main()
