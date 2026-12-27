"""Evaluate the fitted office forecasts on all allowed reports. See AVERAGE-PLAN.md."""

from collections import Counter, defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from math import comb, isfinite
from pathlib import Path
import csv
import io
import json
import runpy
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE / "fault_tolerant_experiment_v3.py"
PRIOR = HERE.parent / "results/experiment-v3.json"
DATA = {
    "training": ("datatraining.txt", 8143, 1, "b2c4d0ce2b9e4e453c476f7125ef31aeec2d1f5c7f5572d0e80de3df6521ab56"),
    "test": ("datatest.txt", 2665, 140, "1b92c7c1b2838963464fa891a610cf3c5db4becb7189189b29b330107a584c7f"),
    "test2": ("datatest2.txt", 9752, 1, "d026d1bd5aeccd4aff4f3b3710d48e40613bd5fc370db7e61bbdcaa50d985095"),
}
SENSORS = ("Temperature", "Humidity", "Light", "CO2", "HumidityRatio")
GROUP = {4: "primary_four_physical_sensors", 5: "secondary_five_sensors"}
BASE = ("consistency", "oblivious", "oblivious_backoff", "subset_ensemble", "single_average", "prior")
EXTRA = ("oracle", "oracle_row_unit")
LEVELS = range(4)
TYPES = ("random", "stuck")


def need(test, reason):
    if not test:
        raise ValueError(reason)


def pinned(source, digest):
    data = source.read_bytes()
    need(sha256(data).hexdigest() == digest, source.name)
    return data


def inputs(root, api):
    raw = {}
    for key, (name, n, first, digest) in DATA.items():
        lines = csv.reader(io.StringIO(pinned(root / name, digest).decode("ascii")))
        need(next(lines) == ["date", *SENSORS, "Occupancy"], "field order")
        values = []
        for i, row in enumerate(lines, first):
            need(len(row) == 8 and int(row[0]) == i and row[-1] in ("0", "1"), "row")
            fields = tuple(map(float, row[2:7]))
            need(all(map(isfinite, fields)), "measurement")
            values.append((fields, int(row[-1])))
        need(len(values) == n, "length")
        raw[key] = values
    columns = list(zip(*(x for x, _ in raw["training"]), strict=True))
    extrema = [(min(c), max(c)) for c in columns]
    need(len(extrema) == 5 and all(hi > lo for lo, hi in extrema), "training range")

    # Use the same binary64 scale and endpoint conventions as version 3.
    # No claim of exact measurement or exact decimal-to-bin arithmetic.
    def level(x, lo, hi):
        if x <= lo:
            return 0
        if x >= hi:
            return 3
        return min(3, int(4 * ((x - lo) / (hi - lo))))

    train = api["load"](root, DATA["training"][0], DATA["training"][-1])
    edges = api["fit_edges"](train)
    for key, values in raw.items():
        encoded = [(tuple(level(v, *bounds) for v, bounds in zip(x, extrema, strict=True)), t)
                   for x, t in values]
        name, _, _, digest = DATA[key]
        need(encoded == api["encode"](api["load"](root, name, digest), edges)[0], "bin mismatch")
        raw[key] = encoded
    need(sum(t for _, t in raw["training"]) == 1729, "training positives")
    return raw


def weight(x, r, k, kind):
    changed = sum(a != b for a, b in zip(x, r, strict=True))
    if kind == "random":
        return int(changed == k)
    need(kind == "stuck", "type")
    if changed > k or any(a != b and b != 3 for a, b in zip(x, r, strict=True)):
        return 0
    return comb(x.count(3), k - changed)


def denominator(m, k, kind):
    need(kind in TYPES and k in (1, 2) and k <= m, "mechanism")
    return comb(m, k) * (3**k if kind == "random" else 1)


def reports(x, k, kind):
    """Enumerate choices. Different stuck-field selections can yield one report."""
    count = Counter()
    for chosen in combinations(range(len(x)), k):
        options = [([v for v in LEVELS if v != x[i]] if kind == "random" else [3])
                   if i in chosen else [x[i]] for i in range(len(x))]
        count.update(product(*options))
    return count


def verify_row(x, k, kind, possibilities, row):
    expected = denominator(len(x), k, kind)
    need(sum(row.values()) == expected, "probability total")
    for r in possibilities:
        need(type(row[r]) is int and row[r] == weight(x, r, k, kind), "report weights")
    need(set(row) <= set(possibilities) and min(row.values()) > 0, "support")


def prior(n, ones):
    return Q(ones + 1, n + 2)


def weighted_forecast(hits, n, choices, fallback):
    total = sum(hits)
    unit = Q(hits[1] + choices, total + 2 * choices)
    # Multiply the count-weighted formula with one average row by n.
    scaled = Q(n * hits[1] + total, (n + 2) * total) if total else fallback
    return unit, scaled


def average(items):
    return sum(items, Q()) / len(items)


def make_rules(m, data, possibilities, model):
    train = Counter((x[:m], t) for x, t in data)
    n = len(data)
    initial = prior(n, sum(t for _, t in data))
    tables = {}
    for size in {1, m - 1, m - 2}:
        tables[size] = {}
        for indices in combinations(range(m), size):
            groups = defaultdict(lambda: [0, 0])
            for (x, t), c in train.items():
                groups[tuple(x[i] for i in indices)][t] += c
            tables[size][indices] = {key: prior(sum(g), g[1]) for key, g in groups.items()}

    def pooled(r, size):
        return average([group.get(tuple(r[i] for i in index), Q(1, 2))
                        for index, group in tables[size].items()])

    forecasters = {}
    max_gap = 0.0
    checks = Counter()
    zero_weight = Counter()
    for r in possibilities:
        bins = [[0, 0] for _ in range(m + 1)]
        for (x, t), c in train.items():
            bins[sum(a != b for a, b in zip(x, r, strict=True))][t] += c
        total = sum(bins[0])
        base = prior(total, bins[0][1])
        for f in (1, 2):
            pos = sum(g[1] for g in bins[: f + 1])
            count = sum(map(sum, bins[: f + 1]))
            values = (prior(count, pos), base, base if total else initial,
                      pooled(r, m - f), pooled(r, 1), initial)
            forecasters[f, 0, "none", r] = values
            for name, val in zip(BASE, values, strict=True):
                test = getattr(model, name)(r, f, 0, "none")
                max_gap = max(max_gap, compare(val, test))
                checks[name] += 1
        for kind, k in product(TYPES, (1, 2)):
            g = [0, 0]
            for (x, t), c in train.items():
                g[t] += c * weight(x, r, k, kind)
            if sum(g) == 0:
                zero_weight[f"{kind}-{k}"] += 1
            pair = weighted_forecast(g, n, denominator(m, k, kind), initial)
            for name, val in zip(EXTRA, pair, strict=True):
                for f in (1, 2):
                    test = getattr(model, name)(r, f, k, kind)
                    max_gap = max(max_gap, compare(val, test))
                    checks[name] += 1
            for f in (1, 2):
                forecasters[f, k, kind, r] = forecasters[f, 0, "none", r] + pair
    need(checks == {name: 4**m * (2 if name in BASE else 8) for name in BASE + EXTRA},
         "version 3 checks")
    return forecasters, dict(version3=dict(checks), max_gap=max_gap,
                             zero_mass_reports=dict(zero_weight))


def compare(q, observed):
    need(isinstance(q, Q) and 0 < q < 1 and set(observed) == {0, 1}, "forecast domain")
    diffs = [abs(float(p) - observed[i]) for i, p in enumerate((1 - q, q))]
    need(all(d <= 1e-12 for d in diffs), "version 3 disagreement")
    return max(diffs)

@lru_cache(maxsize=65536)
def loss(q):
    return D(q.denominator).ln() - D(q.numerator).ln()


def product_of_powers(weights, positive):
    # Balance the products to avoid repeated multiplication by a very large factor.
    parts = [pow(base, abs(e)) for base, e in weights.items()
             if base > 1 and (e > 0 if positive else e < 0)]
    while len(parts) > 1:
        parts = [parts[i] * parts[i + 1] if i + 1 < len(parts) else parts[i]
                 for i in range(0, len(parts), 2)]
    return parts[0] if parts else 1


def sign_of_gain(first, other):
    """Sign of loss(other) minus loss(first) with common integer weights."""
    need(sum(first.values()) == sum(other.values()) > 0, "common denominator")
    weights = Counter()
    for series, direction in ((first, 1), (other, -1)):
        for q, n in series.items():
            need(type(n) is int and n > 0 and type(q) is Q and 0 < q <= 1, "product input")
            weights[q.numerator] += n * direction
            weights[q.denominator] -= n * direction
    a, b = [product_of_powers(weights, d) for d in (True, False)]
    return int(a > b) - int(a < b)


def scenarios(m):
    for f in (1, 2):
        yield f, 0, "none"
        yield f, f, "worst"
        for k, kind in product((1, 2), TYPES):
            yield f, k, kind


def show(x):
    return format(x, ".15f")


def scores(table, rules, m, f, k, kind):
    names = BASE + EXTRA if kind in TYPES else BASE
    series = {key: Counter() for key in names}
    worst_ties = Counter()
    for (x, t), c in table.items():
        if kind == "worst":
            reachable = [r for r in product(LEVELS, repeat=m)
                         if sum(i != j for i, j in zip(r, x, strict=True)) <= k]
            need(len(reachable) == sum(comb(m, i) * 3**i for i in range(k + 1)), "attack size")
            for h, name in enumerate(names):
                ps = [rules[f, 0, "none", r][h] for r in reachable]
                least = min(ps) if t else 1 - max(ps)
                if ps.count(least if t else 1 - least) > 1:
                    worst_ties[name] += c
                series[name][least] += c
        else:
            ways = Counter({x: 1}) if kind == "none" else reports(x, k, kind)
            for r, freq in ways.items():
                for name, p in zip(names, rules[f, k, kind, r], strict=True):
                    series[name][p if t else 1 - p] += c * freq
    n = sum(table.values())
    if kind in TYPES:
        n *= denominator(m, k, kind)
    need(all(sum(row.values()) == n for row in series.values()), "scored assignments")
    need(not worst_ties if kind != "worst" else worst_ties["prior"] == n, "adversary ties")
    avg = {name: sum(loss(q) * count for q, count in row.items()) / n for name, row in series.items()}
    signs = {}
    if m == 4:
        for name in names[1:]:
            delta = avg[name] - avg["consistency"]
            sign = sign_of_gain(series["consistency"], series[name])
            need(int(delta > 0) - int(delta < 0) == sign, "product sign")
            signs[name] = sign
    return avg, {"total": n, "loss": {key: show(x) for key, x in avg.items()},
                 "consistency_wins": signs, "worst_ties": dict(worst_ties)}


def outcome(left, right):
    if left == right == 0:
        return "all ties"
    if min(left, right) > 0:
        return "all wins"
    if max(left, right) < 0:
        return "all losses"
    return ("win above " if right > left else "win below ") + show(left / (left - right))


def study(root, api, old, m):
    data = inputs(root, api)
    possibilities = list(product(LEVELS, repeat=m))
    model = api["Model"](data["training"], tuple(range(m)))
    count_rows = 0
    for x, k, kind in product(possibilities, (1, 2), TYPES):
        verify_row(x, k, kind, possibilities, reports(x, k, kind))
        count_rows += 1
    need(count_rows == 4 * 4**m, "complete channel matrix")
    rules, meta = make_rules(m, data["training"], possibilities, model)
    meta["channel_rows"] = count_rows
    groups = {}
    for split in ("test", "test2"):
        table = Counter((x[:m], t) for x, t in data[split])
        result, now = {}, {}
        earlier = old[GROUP[m]]["recordings"][split]["conditions"]
        for f, k, kind in scenarios(m):
            name = f"f={f},k={k},{kind}"
            avg, row = scores(table, rules, m, f, k, kind)
            need(name not in result, "duplicate condition")
            result[name] = row
            now[f, k, kind] = avg
            orig = earlier[name]
            changes = {}
            for key, value in avg.items():
                if kind in ("none", "worst"):
                    need(abs(value - D(str(orig[key]["mean"]))) < D("1e-11"), "unchanged comparator")
                if key != "consistency":
                    before = D(str(orig[key]["mean"])) - D(str(orig["consistency"]["mean"]))
                    after = value - avg["consistency"]
                    if (before > 0, before == 0) != (after > 0, after == 0):
                        changes[key] = [show(before), show(after)]
            row["changed_order"] = changes
        need(set(result) == set(earlier) and len(result) == 12, "conditions")
        thresholds = {}
        for f, key in product((1, 2), BASE[1:]):
            endpoints = []
            for k, kind in ((0, "none"), (f, "random")):
                obs = earlier[f"f={f},k={k},{kind}"]
                est = now[f, k, kind]
                endpoints.append((D(str(obs[key]["mean"])) - D(str(obs["consistency"]["mean"])),
                                  est[key] - est["consistency"]))
            thresholds[f"{f}-{key}"] = [outcome(a, b) for a, b in zip(*endpoints, strict=True)]
        groups[split] = {"conditions": result, "break_even": thresholds}
    return {"reports": meta, "recordings": groups}


def controls():
    checked = []
    def rejects(reason, function, *args):
        try:
            function(*args)
        except ValueError as exc:
            if str(exc) != reason:
                raise
            checked.append(reason)
            return
        raise ValueError(f"false acceptance for {reason}")

    x = (3, 3, 3, 3)
    all_reports = list(product(LEVELS, repeat=4))
    need(reports(x, 2, "stuck") == Counter({x: 6}), "unchanged")
    need(weight(x, x, 2, "stuck") == 6 and denominator(4, 2, "stuck") == 6, "full weight")
    p = prior(8143, 1729)
    need(weighted_forecast([0, 0], 8143, 12, p) == (Q(1, 2), p) and p != Q(1, 2), "fallback")
    a, b = Q(1, 2), Q(1, 4)
    for delta, sign in ((0, 0), (1, 1), (-1, -1)):
        need(sign_of_gain({a: 2}, {b - Q(delta, 10**80): 1, Q(1): 1}) == sign, "exact tie")
    rejects("probability total", verify_row, x, 2, "stuck", all_reports, Counter({x: 1}))
    rejects("report weights", verify_row, x, 2, "stuck", all_reports, Counter({(0, 3, 3, 3): 6}))
    rejects("report weights", verify_row, x, 2, "stuck", all_reports, Counter({x: 6.0}))
    rejects("version 3 disagreement", compare, p, {0: 0.5, 1: 0.5})
    rejects("version 3 disagreement", compare, p, {0: float(1 - p), 1: float("nan")})
    rejects("forecast domain", compare, p, {0: float(1 - p)})
    rejects("product input", sign_of_gain, {a: True}, {b: 1})
    rejects("common denominator", sign_of_gain, {a: 2}, {b: 1})
    rejects("mechanism", denominator, 4, 0, "random")
    need(len(checked) == 9, "controls")
    return checked


def main(directory):
    pinned(OLD, "26f0e022ffc50972a7eacfaad3a054d2bdd2477e3b176b2f923a65606f46f464")
    old = json.loads(pinned(PRIOR, "7e8ea2ff025bd85dd955f777d81dd77d6deeb71bd31982e15fc91445081022be"))
    api = runpy.run_path(str(OLD))
    with localcontext() as ctx:
        ctx.prec = 60
        loss.cache_clear()
        result = {"controls": controls()}
        for m in (4, 5):
            result[GROUP[m]] = study(directory, api, old, m)
        print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: average.py DATA_DIRECTORY")
    main(Path(sys.argv[1]))
