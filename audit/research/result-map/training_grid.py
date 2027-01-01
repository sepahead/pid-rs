"""Reconstruct the readout training grid from recorded teaching steps.

Retrospective checks. Only the observations at training time determine a
fitted rule. No simulator, feedback, test-path or future-policy validation.
"""

import json
import lzma
import math
import sys
from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "spiking-readout" / "results"
PINS = {
    "training.jsonl.xz": "7684e29bb538763c15d2e34a512cb443510120fa7e685b3c505cf1a5effb0356",
    "ranks.json": "caa2f0d6b0cd5f471f5cc4d8878c2cb2784ee3fc8b96bd523bbea893f6c21736",
    "frozen310.json": "7966d4f0d1bffc50fd4569a2915f5135e6e1ee998cb623c33c952dba46221437",
    "frozen311.json": "4910a12031d7e9b8fa28d4f95326897348078640599206f9d2e0eb67e8bf6479",
    "metrics.json": "d335daa62971c154faace4adc71076885f4b229575e6e076d8b3d77ddcff590c",
}
PLAN = "bec2fb161356dd8b2a5d9e91bf917196d035f33525127a1aa77408f9ba65902c"
METHODS = ("bound", "variation", "information", "error", "majority")
ABC = (-1, 0, 1)
NAMES = tuple(permutations(ABC))
# Equal counts prefer 0, then -1, then +1. If a symbol never occurs,
# the training default is the overall mode, which is 0 on these records.
LOOKUPS = tuple(product((0, -1, 1), repeat=3))


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def compare(got, expected, reason):
    """JSON with distinct numeric types, matching all keys, values and lists."""

    def encode(v):
        return json.dumps(v, sort_keys=True, allow_nan=False)

    need(encode(got) == encode(expected), reason)


def unique(pairs):
    out = dict(pairs)
    need(len(pairs) == len(out), "duplicate key")
    return out


def invalid(token):
    raise ValueError("nonfinite token")


def read(name, raw):
    need(sha256(raw).hexdigest() == PINS[name], "grid file")

    def parse(data):
        return json.loads(data, object_pairs_hook=unique, parse_constant=invalid)

    if name.endswith(".xz"):
        return [parse(line) for line in lzma.decompress(raw).splitlines()]
    return parse(raw)


def grid():
    # Build by sum, not by sorting a list of triples.
    settings = [(0, 0, 0)]
    for total in range(1, 9):
        for i in range(5):
            j = total - i
            if 0 <= j <= 4 and math.gcd(i, j) == 1:
                settings.extend((i, j, h) for h in range(6 * max(i, j) + 1))
    need(len(set(settings)) == len(settings) == 224, "grid")
    return settings


def teacher(episodes):
    start = list(product((-6, -2, 2, 6), (-1, 0, 1)))
    compare([[e["x"], e["v"]] for e in episodes], start, "start order")
    rows = []
    for e in episodes:
        need(
            e["method"] == "teacher" and e["condition"] == "clean" and len(e["rows"]) == 300,
            "teaching run",
        )
        for t, step in enumerate(e["rows"]):
            x, v, mark, spikes, _, a, _, _ = step
            need(
                type(mark) is int
                and mark == int(t != 0)
                and all(type(z) is float and math.isfinite(z) for z in (x, v, a)),
                "reported state",
            )
            # These are the recorded state estimates supplied to the teacher.
            # Compare at the original binary64 thresholds. Ties give zero.
            signal = x + v * 2
            label = 1 if signal < -1 else -1 if signal > 1 else 0
            need(a == 2 * label, "teacher command")
            need(
                type(spikes) is list
                and len(spikes) == 8
                and all(type(c) is int and 0 <= c <= 10 for c in spikes),
                "spikes",
            )
            pair = tuple(sum(spikes[k::4]) - sum(spikes[k + 1 :: 4]) for k in (0, 2))
            rows.append((pair, tuple(spikes), label))
    need(len(rows) == 3600, "training length")
    return rows


def symbol(triple, pair):
    i, j, h = triple
    u = i * pair[0] + j * pair[1]
    return -1 if u < -h else 1 if u > h else 0


def members(labels):
    out = [0, 0, 0]
    for k, j in enumerate(labels):
        out[j + 1] |= 1 << k
    return out


def scores(predicted, truth):
    """One bit per training step. Count both matches and either match directly."""
    n = len(truth)
    left, right = members(predicted), members(truth)
    need(n == len(predicted) and n > 0, "step count")
    m = [[(a & b).bit_count() for b in right] for a in left]
    # The denominator of D and I and numerator of V is the same
    # product of row and column counts raised to their own counts.
    weights = [x.bit_count() for x in left + right if x]
    normalizer = math.prod(t**t for t in weights)
    union = point = 1
    for a, b in product(left, right):
        u = (a | b).bit_count()
        k = (a & b).bit_count()
        if k:
            need(0 < k <= u <= n, "count inclusion")
            point *= k**k
            union *= u**k
    d = Fraction(union * union, normalizer)
    v = Fraction(normalizer, point * point)
    info = Fraction(n**n * point, normalizer)
    # The six assignments and the 27 arbitrary maps are small enough
    # to check completely. Row and column indices both start at -1.
    costs = {
        rule: n
        - sum((group & right[name + 1]).bit_count() for group, name in zip(left, rule, strict=True))
        for rule in LOOKUPS
    }
    best_action = min(LOOKUPS, key=costs.get)
    paired = [costs[p] for p in NAMES]
    least = min(paired)
    optima = [k for k, value in enumerate(paired) if value == least]
    free = costs[best_action]
    need(
        len(costs) == 27
        and len(paired) == 6
        and free == n - sum(map(max, m))
        and 0 <= free <= least <= 2 * n // 3
        and 4**least <= d <= v
        and info >= 1,
        "error or product limits",
    )
    return m, paired, optima, best_action, (d, v, -info, least, free)


def limit(value):
    # Find the adjacent powers of four without taking logarithms.
    top = value.numerator
    bottom = value.denominator
    k = (top.bit_length() - bottom.bit_length()) // 2
    if top < (bottom << (2 * k)):
        k -= 1
    need(k >= 0 and 4**k <= value < 4 ** (k + 1), "integer band")
    return k


def record(i, setting, out):
    m, paired, optima, best_action, values = out
    d, v, negative_info, least, free = values
    cap = 2 * sum(map(sum, m)) // 3
    k = limit(d)
    return dict(
        index=i,
        setting=setting,
        table=m,
        costs=paired,
        permutations=optima,
        errors=least,
        unrestricted_actions=best_action,
        unrestricted_errors=free,
        bound=k,
        variation_bound=limit(v),
        cap=cap,
        capped=min(cap, k),
        products_sha256=[
            sha256(f"{p.numerator:x}/{p.denominator:x}".encode("ascii")).hexdigest()
            for p in (d, v, -negative_info)
        ],
    )


def shown_nats(values, n):
    # Only for the published decimal display. No decision uses this conversion.
    with localcontext() as ctx:
        ctx.prec = 52
        ln2 = Decimal(2).ln()

        def integer_log(x):
            # Keep at most 224 leading bits. If k>0, the omitted part
            # changes the exact log by less than 2^-223. Rounding in
            # Decimal and final float conversion is a separate effect.
            k = max(0, x.bit_length() - 224)
            return Decimal(x >> k).ln() + k * ln2

        return [
            float((integer_log(p.numerator) - integer_log(p.denominator)) / n)
            for p in (values[0], values[1], -values[2])
        ]


def row_check(actual, expected, displays):
    need(set(actual) == set(expected) | {"nats"}, "rank fields")
    for field in expected:
        compare(actual[field], expected[field], "rank " + field)
    need(
        type(actual["nats"]) is list
        and len(actual["nats"]) == 3
        and all(
            type(a) is float and math.isfinite(a) and abs(a - b) <= 1e-12
            for a, b in zip(actual["nats"], displays, strict=True)
        ),
        "display only",
    )


def majority(observations):
    hist = defaultdict(Counter)
    for key, label in observations:
        hist[",".join(map(str, key))][label] += 1
    return {key: max((0, -1, 1), key=lambda t: counts[t]) for key, counts in hist.items()}


def winners(column):
    first = min(column)
    return [i for i, x in enumerate(column) if x == first]


def ranked(rows, recorded):
    truth = [r[2] for r in rows]
    labels = [truth.count(t) for t in ABC]
    need(labels == [488, 2624, 488], "teacher totals")
    observed = sorted({r[0] for r in rows})
    eight = {r[1] for r in rows}
    need((len(observed), len(eight)) == (299, 918), "key counts")
    raw = set()
    actions = set()
    verified = []
    values = []
    menu = grid()
    need(len(recorded["rows"]) == len(menu), "setting count")
    for n, setting in enumerate(menu):
        seen = {pair: symbol(setting, pair) for pair in observed}
        trial = bytes(v + 1 for v in seen.values())
        raw.add(trial)
        for perm in NAMES:
            actions.add(bytes(perm[k] + 1 for k in trial))
        predicted = [seen[p] for p, _, _ in rows]
        out = scores(predicted, truth)
        expected = record(n, setting, out)
        display = shown_nats(out[-1], len(truth))
        row_check(recorded["rows"][n], expected, display)
        verified.append((expected, display))
        values.append(out[-1])

    # Exact comparisons only. Larger mutual information is better, hence
    # the sign change in scores. Retain every tie before choosing a rule.

    best = {k: winners(seq) for k, seq in zip(METHODS, zip(*values, strict=True), strict=True)}
    for k in ("bound", "capped"):
        best[k + "_integer"] = winners([x[k] for x, _ in verified])
    need(
        all(ids == ([46] if k == "variation" else [85]) for k, ids in best.items()), "grid winners"
    )
    meta = dict(
        labels=labels,
        pairs=len(observed),
        eight=len(eight),
        distinct_symbols=len(raw),
        distinct_permuted=len(actions),
        ties=best,
    )
    need((len(raw), len(actions)) == (224, 1341), "distinct vectors")
    compare({k: v for k, v in recorded.items() if k != "rows"}, meta, "rank summary")
    return verified, best


def fit(rows, verified, best):
    rules = {"mode": {"mode": 0}}
    for name in METHODS:
        k = best[name][0]
        data = verified[k][0]
        actions = (
            data["unrestricted_actions"] if name == "majority" else NAMES[data["permutations"][0]]
        )
        rules[name] = {"setting": k, "actions": actions}
    for i, name in enumerate(("pair", "eight")):
        rules[name] = {"mode": 0, "table": majority((r[i], r[2]) for r in rows)}
    return rules


def training(rows, rules, metrics):
    steps = metrics["train"]["per_start"]
    compare(
        [[s["x"], s["v"]] for s in steps], list(product((-6, -2, 2, 6), (-1, 0, 1))), "score order"
    )
    menu = grid()
    results = {}
    for name, rule in rules.items():
        by_start = [0] * 12
        m = [[0] * 3 for _ in ABC]
        for j, (pair, counts, y) in enumerate(rows):
            if name == "mode":
                z = rule["mode"]
            elif "table" in rule:
                key = pair if name == "pair" else counts
                z = rule["table"][",".join(map(str, key))]
            else:
                z = rule["actions"][symbol(menu[rule["setting"]], pair) + 1]
            m[z + 1][y + 1] += 1
            by_start[j // 300] += z != y
        compare(metrics["train"]["scores"][name]["matrix"], m, "training decisions")
        compare([x["errors"][name] for x in steps], by_start, "start errors")
        compare(metrics["train"]["scores"][name]["errors"], sum(by_start), "training errors")
        results[name] = sum(by_start)
    return results


def challenge(episodes, archive, verified):
    # Apply changes downstream of the byte check. Each changed value must be
    # observed and must fail its own test. A crash or arbitrary failure cannot pass.
    import copy

    failures = 0

    def reject(task, label):
        nonlocal failures
        try:
            task()
        except ValueError as exc:
            if exc.args != (label,):
                raise
            failures += 1
        else:
            raise RuntimeError(("missed training change", label))

    reject(lambda: read("ranks.json", b"{}"), "grid file")
    reject(lambda: json.loads('{"row":0,"row":0}', object_pairs_hook=unique), "duplicate key")
    reject(lambda: teacher(episodes[::-1]), "start order")
    short = copy.deepcopy(episodes)
    short[-1]["rows"].pop()
    reject(lambda: teacher(short), "teaching run")
    bad = copy.deepcopy(episodes)
    need(bad[0]["rows"][0][5] == 2.0, "control")
    bad[0]["rows"][0][5] = 0.0
    reject(lambda: teacher(bad), "teacher command")
    bad = copy.deepcopy(episodes)
    bad[0]["rows"][0][3][0] = True
    reject(lambda: teacher(bad), "spikes")
    truncated = dict(archive, rows=archive["rows"][:-1])
    reject(lambda: ranked(teacher(episodes), truncated), "setting count")

    # Mutate every indexed position, including the last non-winner.
    for k, (expected, display) in enumerate(verified):
        actual = archive["rows"][k]

        def altered(field, value):
            need(json.dumps(actual[field]) != json.dumps(value), "inactive rank change")
            reject(lambda: row_check(actual | {field: value}, expected, display), "rank " + field)

        altered("index", False if k == 0 else k - 1)
        altered("setting", archive["rows"][(k + 1) % 224]["setting"])
        for j in range(6):
            costs = actual["costs"].copy()
            costs[j] += 1
            altered("costs", costs)
        for field in ("bound", "unrestricted_errors", "variation_bound"):
            altered(field, actual[field] + 1)
        altered("permutations", actual["permutations"][1:])
        hashes = actual["products_sha256"].copy()
        hashes[2] = "0" * 64
        altered("products_sha256", hashes)
    zero = archive["rows"][0]
    need(
        zero["permutations"] == [0, 5] and zero["unrestricted_actions"] == [0, 0, 0],
        "tied and missing labels",
    )
    for key, value in [
        ("permutations", [5, 0]),
        ("unrestricted_actions", [-1, 0, 1]),
        ("errors", 976.0),
    ]:
        reject(lambda: row_check(zero | {key: value}, *verified[0]), "rank " + key)
    # On this setting D and V differ, so a swap is detectable.
    sample = archive["rows"][85]
    d, v, i = sample["products_sha256"]
    need(d != v, "different products")
    reject(
        lambda: row_check(sample | {"products_sha256": [v, d, i]}, *verified[85]),
        "rank products_sha256",
    )
    reject(lambda: row_check(sample | {"nats": [0.0] * 3}, *verified[85]), "display only")
    need(failures == 7 + 13 * 224 + 5, "training control count")
    # These ratios compare equal after conversion to binary64.
    near = Fraction(2**90 + 1, 2**90)
    need(
        float(near) == 1.0 and winners([near, 1, 1]) == [1, 2] and winners([-near, -1, -1]) == [0],
        "rounded tie",
    )
    print(failures, "grid changes rejected")


def main():
    need(sys.argv[1:] in ([], ["--self-test"]), "options")
    data = {name: read(name, (HERE / name).read_bytes()) for name in PINS}
    episodes = data["training.jsonl.xz"]
    archive = data["ranks.json"]
    need(
        [symbol((2, 1, 3), p) for p in [(-2, 0), (-2, 1), (0, 0), (1, 1), (1, 2)]]
        == [-1, 0, 0, 0, 1],
        "threshold equality",
    )
    rows = teacher(episodes)
    verified, best = ranked(rows, archive)
    rules = fit(rows, verified, best)
    for version, name in [("3.10.0", "frozen310.json"), ("3.11.0", "frozen311.json")]:
        compare(data[name], dict(version=version, revision=PLAN, rules=rules), "frozen rules")
    errors = training(rows, rules, data["metrics.json"])
    print("3600 teaching steps, 224 settings, 1344 permutations, 6048 unrestricted lookups")
    print("exact optima", best)
    print("training errors", errors)
    if sys.argv[1:]:
        challenge(episodes, archive, verified)


if __name__ == "__main__":
    main()
