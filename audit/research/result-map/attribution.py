"""Cross-check ten retrospective application summaries from retained inputs."""

import json
import sys
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
from math import fsum, log, prod
from operator import eq
from pathlib import Path

STUDIES = Path(__file__).resolve().parents[1]
ARCHIVE = "../archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/data/component-bound-screen-20261011/input-analysis.json.txt"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def unique(pairs):
    out = dict(pairs)
    need(len(out) == len(pairs), "duplicate key")
    return out


def command(read):
    data = read("wrist-command/observations.json")
    keep = ((2, 3), (0, 3), (0, 1, 2), (0, 1, 2, 3))

    def level(u, v):
        return min(100, 50 - u + 10 * v)

    domain = [
        (u, v, v, level(u, v))
        for u in [10 * t + x for t in range(5) for x in range(6)] + [50]
        for v in range(6)
    ]
    need(len(set(domain)) == 186, "projected count model")
    # Rank the distinct command numbers and keep the remainder on division by 31.
    # An equal u or v is enough for ambiguity with a common code in this model.
    labels = sorted({row[3] for row in domain})
    code = {q: r % 31 for r, q in enumerate(labels)}
    fixed_drive = {code[q] for u, v, w, q in domain if v == 0}
    conflicts = [
        (a, b)
        for a, b in combinations(domain, 2)
        if a[3] != b[3] and (a[0] == b[0] or a[1] == b[1])
    ]
    need(
        len(conflicts) == 3255
        and len(fixed_drive) == len(set(code.values())) == 31
        and all(code[a[-1]] != code[b[-1]] for a, b in conflicts)
        and sum(a[3] % 32 == b[3] % 32 for a, b in conflicts) == 48,
        "code comparison",
    )
    need(len(data) == 392, "command runs")
    for version in ("3.10.0", "3.11.0"):
        for u, v, w, q in domain:
            (tick,) = data[f"{version}-u{u:02}-v{v}"]["ticks"]
            need(tick[3:] == [u, v, w, q], "single step")
        tests = []
        late_only = 0
        for i in range(10):
            ticks = data[f"{version}-{i:02}"]["ticks"]
            need(len(ticks) == 64, "steps")
            rows = []
            for x, y, brakes, *row in ticks:
                u, v = min(50, 10 * brakes + x), min(10, y)
                late_only += min(100, max(0, 50 - 10 * brakes - x + 10 * y)) != row[-1]
                need(row == [u, v, v, level(u, v)] and tuple(row) in domain, "projected record")
                rows.append(row)
            for before, current in zip(rows[:-1], rows[1:], strict=True):
                for fields in keep:
                    report = tuple((current if j in fields else before)[j] for j in range(4))
                    tests.append((report, tuple(current)))
        possible = {}
        for r in {item[0] for item in tests}:
            possible[r] = {
                d[-1] for d in domain if any(all(r[j] == d[j] for j in group) for group in keep)
            }
        need(late_only == 256, "late limit")
        restricted = {r: set() for r in possible}
        for report, current in tests:
            restricted[report].add(current[-1])
        need(sum(len(restricted[r]) > 1 for r, _ in tests) == 564, "previous-step restriction")
        results = Counter()
        for r, original in tests:
            u, v, w, q = r
            results["changed"] += r != original
            results["request"] += q != original[-1]
            mismatch = level(u, v) != q
            results["agreement"] += mismatch
            results["counts"] += mismatch and v == w
            need(original[-1] in possible[r], "incompatible assignment")
            results["all"] += len(possible[r]) > 1
            if not mismatch or v != w:
                need(possible[r] == {q} and q == original[-1], "wrong simple acceptance")
            if len(possible[r]) == 1 and mismatch and v == w:
                results["corrections"] += 1
                need(q != original[-1], "recovery of an unchanged request")
        got = (
            len(tests),
            len(possible),
            *(
                results[k]
                for k in ("changed", "request", "agreement", "counts", "all", "corrections")
            ),
        )
        need(got == (2520, 120, 1073, 369, 1062, 749, 728, 21), ("substitutions", got))
        histories = read(f"wrist-command/returns-{version}.json")
        need(len(histories) == 40, "feedback runs")
        costs = []
        for i in range(10):
            runs = [
                histories[f"{version}-{i:02}-{a}{b}"]["rows"] for a, b in product((0, 1), repeat=2)
            ]
            need(
                all(
                    [step[0] for step in run] == list(range(1, 65))
                    and all(len(step[2]) == 9 for step in run)
                    for run in runs
                ),
                "history length",
            )
            for end in range(1, 65):
                east, west, pair = [], [], []
                for run in runs:
                    east.append(tuple(tuple(step[2][:3]) for step in run[:end]))
                    west.append(tuple(tuple(step[2][3:]) for step in run[:end]))
                    pair.append((east[-1], west[-1]))
                for x, y in pair:
                    a, b, d = east.count(x), west.count(y), pair.count((x, y))
                    need(a * b == d * (a + b - d), "nonzero local synergy")
            costs.append([4 - len(set(t)) for t in (east, west, pair)])
        fixed = [sum(v) for v in zip(*costs, strict=True)]
        adaptive = [
            sum(c[k] for c, k in zip(costs, choices, strict=True))
            for choices in product(range(2), repeat=10)
        ]
        need(
            fixed == [12, 14, 10] and min(adaptive) == 10 and adaptive.count(10) == 128,
            "switch costs",
        )
        print(1, version, got, fixed, adaptive.count(10))


def products(table):
    # Return the two positive rational products whose logs, divided by the
    # number of rows, give the two comparison scores in nats.
    marginals = list(map(sum, table))
    columns = list(map(sum, zip(*table, strict=True)))
    need(min(marginals + columns) > 0, "missing label")
    p = q = Fraction(1)
    for i, row in enumerate(table):
        for j, v in enumerate(row):
            if v:
                a, b = marginals[i], columns[j]
                p *= Fraction((a + b - v) ** 2, a * b) ** v
                q *= Fraction(a * b, v**2) ** v
    return p, q


def steer(read):
    metrics = read("spiking-readout/results/metrics.json")
    training = metrics["train"]

    def starts(data):
        return [(s["x"], s["v"]) for s in data["per_start"]]

    need(starts(training) == list(product([-6, -2, 2, 6], [-1, 0, 1])), "training inputs")
    evaluated = list(product([-8, -4, -1, 1, 4, 8], [-0.5, 0.5]))
    names = ["bound", "error", "information", "majority"]
    indices = [training["methods"].index(k) for k in names]
    need(
        all(training["action_differences"][i][j] == 0 for i, j in combinations(indices, 2)),
        "training agreement",
    )
    score = training["scores"]["bound"]
    m = score["matrix"]
    p, _ = products(m)
    need(
        sum(map(sum, m)) == 3600
        and 3600 - sum(m[i][i] for i in range(3)) == 536
        and 4**1371 <= p < 4**1372,
        "fitted errors and limit",
    )
    drop = metrics["evaluation"]["drop"]
    need(
        starts(drop["matched"]) == evaluated
        and all(starts(drop["physical"][k]) == evaluated for k in ("bound", "variation", "sign")),
        "unmatched test inputs",
    )
    matched = drop["matched"]["per_start"]
    need(len(matched) == 12 and all(row["exposure"]["n"] == 270 for row in matched), "held starts")
    errors = [sum(row["errors"][k] for row in matched) for k in ("bound", "variation", "pair")]
    rms = [
        [start["measure"]["rms"] for start in drop["physical"][k]["per_start"]]
        for k in ("bound", "variation", "sign")
    ]
    means = [round(fsum(v) / 12, 3) for v in rms]
    need(
        all(len(v) == 12 for v in rms)
        and errors == [552, 580, 530]
        and means == [2.561, 2.472, 2.257]
        and all(x > y for x, y in zip(*rms[:2], strict=True)),
        "flight",
    )
    print(2, errors, means)


def fish(read):
    counts = read("recorded-imaging/zebrafish/counts.json")
    need(len(counts) == 64, "fish tables")
    result = Counter()
    for name, row in counts.items():
        low, high = row["train"][::2], row["train"][1::2]
        need(len(low) == len(high) == 4, "four input pairs")
        pooled = [
            Fraction(1 + sum(high) - high[j], 2 + sum(high) + sum(low) - high[j] - low[j])
            for j in reversed(range(4))
        ]
        if name == "z00":
            need(
                low[1:3] == [34, 11]
                and high[1:3] == [12, 31]
                and pooled[1:3] == [Fraction(27, 58), Fraction(104, 201)],
                "pooled fractions",
            )
        actions = [a < b for a, b in zip(low, high, strict=True)]
        ok = []
        for digits in [0, 1]:
            reports = [round(x, digits) for x in pooled]
            ok.append(
                all(
                    reports[i] != reports[j] or actions[i] == actions[j]
                    for i, j in combinations(range(4), 2)
                )
            )
        result[tuple(ok)] += 1
    need(
        result == {(True, False): 51, (False, True): 3, (True, True): 4, (False, False): 6},
        "lookup",
    )
    print(3, dict(result))


def office_faults(read):
    data = read("fault-tolerant-shared-exclusions/results/average.json")
    recordings = data["primary_four_physical_sensors"]["recordings"]
    need(set(recordings) == {"test", "test2"}, "recordings")
    tests, channels = [], []
    for recording in recordings.values():
        for k, kind in product([1, 2], ["random", "stuck"]):
            loss = recording["conditions"][f"f={k},k={k},{kind}"]["loss"]
            value = Decimal(loss["consistency"])
            tests.extend(
                Decimal(loss[n]) - value
                for n in (
                    "oblivious",
                    "oblivious_backoff",
                    "prior",
                    "single_average",
                    "subset_ensemble",
                )
            )
            channels.extend(Decimal(loss[n]) - value for n in ("oracle", "oracle_row_unit"))
    need(
        len(tests) == 40
        and len(channels) == 16
        and min(map(abs, tests + channels)) > Decimal("1e-10")
        and sum(v > 0 for v in tests) == 39
        and sum(v < 0 for v in channels) == 9,
        "loss order",
    )
    print(4, sum(v > 0 for v in tests), sum(v < 0 for v in channels))


def trains(read):
    runs = read("partition-agreement/observed.json")["runs"]
    need(
        set(runs)
        == {
            f"{s}-{w}-{m}"
            for s in range(20261025, 20261033)
            for w in [1, 2, 4, 8]
            for m in ("each", "list")
        },
        "spike sources",
    )
    identity, missed = [], []
    improved = 0
    for name, run in runs.items():
        a, b, c, d = run["bins"]["cells"]
        total = a + b + c + d
        need(total == 2000000 and c + d > 0, "cell milliseconds")
        # Clipping the limit at 1 can erase strict order. Check that the
        # comparison is below 1 here as well as comparing cell factors.
        p, q = 0.0, 0.0
        for r, s, v in [(a + b, a + c, a), (a + b, b + d, b), (c + d, a + c, c), (c + d, b + d, d)]:
            if v:
                p += v * log((r + s - v) ** 2 / (r * s))
                q += v * log(r * s / v**2)
        b1, b2 = [v / (total * log(4)) for v in (p, q)]
        need(
            0 <= b1 <= b2 < 1
            and abs(b1 - run["bins"]["bound"]) < 1e-12
            and abs(b2 - run["bins"]["VI_bound"]) < 1e-12,
            "activity limits",
        )
        if b + c:
            # Compare the factors at each cell before taking any logarithm.
            strict = False
            for r, s, count in [
                (a + b, a + c, a),
                (a + b, b + d, b),
                (c + d, a + c, c),
                (c + d, b + d, d),
            ]:
                if count:
                    need((r + s - count) * count <= r * s, "match comparison")
                    strict |= (r + s - count) * count < r * s
            need(strict and b2 - b1 > 1e-6, "strict gain")
            improved += 1
        if name.split("-")[1] == "4":
            identity.append((b + c) / total)
            missed.append(c / (c + d))
    first = runs["20261025-4-each"]
    local, received, *_, distinct = first["observed"]
    need(
        received - local == 30
        and distinct == 250
        and first["train"]["bound"] == 1
        and first["train"]["best"] == 0.75,
        "complete trains",
    )
    need(
        first["bins"]["cells"] == [1801372, 81770, 81740, 35118]
        and [round(100 * first["bins"][k], 2) for k in ["bound", "VI_bound"]] == [23.48, 29.42],
        "first activity",
    )
    pct = [round(100 * fsum(x) / len(x), 2) for x in [identity, missed]]
    need(improved == 48 and len(identity) == 16 and pct == [8.20, 70.23], "activity")
    print(5, improved, pct)


def robot(read):
    table = read("partition-agreement/robot/counts.json")["ordered"]["counts"]
    need(len(table) == 5 and all(len(r) == 4 for r in table), "robot table")
    rows = list(map(sum, table))
    cols = list(map(sum, zip(*table, strict=True)))
    need(sum(rows) == 47 and min(rows + cols) > 0, "transfers")
    best = max(sum(table[i][j] for j, i in enumerate(order)) for order in permutations(range(5), 4))
    actual = [47 - best, 47 - sum(map(max, table)), 47 - sum(map(max, zip(*table, strict=True)))]
    p, q = products(table)
    need(actual == [16, 11, 16] and 4**21 <= p < 4**22 and 4**37 <= q < 4**38, "robot errors")
    print(6, actual, 21, 37)


def rows(data, width):
    need(
        all(len(v) == width + 1 and all(type(k) is int for k in v) and v[-1] > 0 for v in data),
        "cells",
    )
    result = {tuple(v[:-1]): v[-1] for v in data}
    need(result and len(result) == len(data), "duplicate cell")
    return result


def before(a, b):
    return all(any(x & y == x for x in a) for y in b)


def decompose(counts):
    # A group uses its input bits. For each family of incomparable groups
    # form the union of the matches with a single scan per occupied row.
    n = len(next(iter(counts))) - 1
    need(n in (2, 3) and all(len(v) == n + 1 for v in counts), "alphabet dimension")
    fs = [
        s
        for k in range(1, 2**n)
        for s in combinations(range(1, 2**n), k)
        if all(a & b not in (a, b) for a, b in combinations(s, 2))
    ]
    need(len(fs) == (4 if n == 2 else 18), "family count")
    total = sum(counts.values())
    cells = {}
    for z, k in counts.items():
        mass = Counter()
        for x, v in counts.items():
            mask = sum(1 << i for i in range(n) if x[i] == z[i])
            mass[mask, x[-1] == z[-1]] += v
        cells[z] = k, mass, sum(v for (_, same), v in mass.items() if same)
    lower = {a: [b for b in fs if b != a and before(b, a)] for a in fs}
    # Collect powers of each integer count. Subtract the lower
    # exponents before constructing any large rational products.
    powers = {}
    for a in sorted(fs, key=lambda a: len(lower[a])):
        p = Counter()
        q = Counter()
        for k, mass, marginal in cells.values():
            hits = [(same, v) for (mask, same), v in mass.items() if any(g & mask == g for g in a)]
            p[total] += k
            p[sum(v for _, v in hits)] -= k
            q[marginal] += k
            q[sum(v for same, v in hits if same)] -= k
        for b in lower[a]:
            p.subtract(powers[b][0])
            q.subtract(powers[b][1])
        powers[a] = p, q

    def value(exponents):
        need(0 not in exponents, "zero event mass")
        top = prod(k**x for k, x in exponents.items() if x > 0)
        bottom = prod(k ** (-x) for k, x in exponents.items() if x < 0)
        return Fraction(top, bottom)

    result = {}
    for a, pair in powers.items():
        p, q = map(value, pair)
        need(p >= 1 and q >= 1, "negative component")
        result[a] = p, q, p / q
    return result


def signs(read, *, compute=decompose):
    data = read(ARCHIVE)
    wanted = {("presence", "later_block", (3, 5, 6), i) for i in (0, 2)}
    wanted |= {("original", "later_day_2018-01-10", (j,), 1) for j in (5, 7)}
    result = Counter()
    seen = set()
    for study in data["results"]:
        for ev in study["evaluations"]:
            target, partition = study["target"], ev["partition"]
            key = study["collection"], target, partition
            need(key not in seen, "repeated partition")
            seen.add(key)
            counts = rows(ev["diagnostics"]["joint_counts"], 4)
            need(sum(counts.values()) == ev["diagnostics"]["n"], "partition size")
            atoms = compute(counts)
            stored = {tuple(x["source_masks"]): x["decimal80"] for x in ev["mgw"]["nodes"]}
            need(len(ev["mgw"]["nodes"]) == 18 and atoms.keys() == stored.keys(), "stored nodes")
            for a, triple in atoms.items():
                for j, factor in enumerate(triple):
                    display = Decimal(stored[a][3 + j])
                    small = 0 < abs(display) < Decimal("1e-40")
                    disputed = (
                        study["collection"] == "UCI864" and (target, partition, a, j) in wanted
                    )
                    need(small == disputed, "residue locations")
                    if disputed:
                        expected = "-1e-80" if a == (7,) else "1e-80"
                        need(display == Decimal(expected) and factor == 1, "nonzero residue")
                        wanted.remove((target, partition, a, j))
                    else:
                        need(
                            (display > 0) - (display < 0) == (factor > 1) - (factor < 1),
                            "stored sign",
                        )
                result[(triple[2] > 1) - (triple[2] < 1)] += 1
    need(len(seen) == 14 and not wanted and result == {0: 148, 1: 89, -1: 15}, "sign totals")
    print(7, len(seen), dict(result))


def nats(ratio, total):
    # Display check only. The sign comparisons above use fractions.
    return (log(ratio.numerator) - log(ratio.denominator)) / total


def stimulus(read, *, compute=decompose):
    data = read("dendritic-stimulus-resolution/products-and-predictions.json")
    observations = [v[:3] for v in data["10"]["withheld"]["basal"]]
    need(
        len(observations) == 651
        and [(x, y) for x, y, _ in observations]
        == list(product(range(0, 301, 10), range(0, 201, 10))),
        "stimulus grid",
    )
    for width in (10, 50, 100):

        def key(x, y):
            return x // width, y // width, int(x > y)

        if width == 100:
            case = [
                (x > y, t == 2) for x, y, t in observations if 100 <= x <= 190 and 100 <= y <= 190
            ]
            need(
                Counter(case)
                == {(False, True): 31, (True, True): 39, (False, False): 24, (True, False): 6},
                "stimulus range",
            )
            atoms = compute(Counter((*key(x, y), t) for x, y, t in observations))
            net = {a: k[2] for a, k in atoms.items() if all(g & 4 for g in a)}
            need(
                len(net) == 5
                and net[4,] < 1
                and sum(v > 1 for v in net.values()) == 4
                and round(nats(net[4,], 651), 6) == -0.059624
                and round(nats(prod(net.values()), 651), 6) == 0.011554,
                "extra information",
            )
            for h in (2, 3):
                groups = {key(x, y)[:h] for x, y, t in observations}
                votes = Counter((key(x, y)[:h], t) for x, y, t in observations)
                need(sum(max(votes[g, t] for t in range(3)) for g in groups) == 486, "class count")
        scores = []
        for axis, length in product((0, 1), (2, 3)):
            counts = Counter()
            excluded = Counter()
            for row in observations:
                x, y, t = row
                group = key(x, y)[:length]
                counts[group, t] += 1
                excluded[row[axis], group, t] += 1
            right = 0
            losses = []
            for row in observations:
                x, y, t = row
                group = key(x, y)[:length]
                w = [1 + counts[group, j] - excluded[row[axis], group, j] for j in range(3)]
                right += w.index(max(w)) == t
                losses.append(log(sum(w) / w[t]))
            scores.append((right, round(fsum(losses) / 651, 6)))
        expected = {
            10: [(163, 1.098612)] * 4,
            50: [(515, 0.420428), (506, 0.433094), (519, 0.412885), (519, 0.421415)],
            100: [(465, 0.623236), (464, 0.621634), (461, 0.597830), (454, 0.596610)],
        }
        need(scores == expected[width], ("held levels", width, scores))
        print(8, width, scores)


def add_one(train, test, classes, rule=eq, target=None, tie_up=True):
    losses = []
    correct = observations = 0
    for (*x, t), times in test.items():
        if target is not None and t != target:
            continue
        votes = [1] * classes
        for (*y, u), k in train.items():
            if rule(x, y):
                votes[u] += k
        action = max(range(classes), key=lambda i: (votes[i], i if tie_up else -i))
        correct += times * (action == t)
        observations += times
        losses.append(times * log(sum(votes) / votes[t]))
    return fsum(losses) / observations, correct


def sensors(read, *, compute=decompose):
    origin = read(
        "../evidence/real-occupancy-sensors-example-2026-09-08/descriptive-comparisons.json"
    )
    tables = []
    for key, size in zip(
        ["datatraining.txt", "datatest.txt", "datatest2.txt"], [8143, 2665, 9752], strict=True
    ):
        table = rows(
            [
                [x["light_bin"], x["co2_bin"], x["occupancy"], x["count"]]
                for x in origin["files"][key]["shannon"]["joint_counts"]
            ],
            3,
        )
        need(sum(table.values()) == size, "office size")
        tables.append(table)

    def light(x, y):
        return x[0] == y[0]

    def either(x, y):
        return light(x, y) or x[1] == y[1]

    for i, t in enumerate(tables):
        exact = add_one(tables[0], t, 2)
        first = add_one(tables[0], t, 2, light)
        union = add_one(tables[0], t, 2, either)
        need(union[0] > max(exact[0], first[0]), "either match")
        if i:
            need((first[0] > exact[0]) == (i == 1), "pair ordering")
    atoms = compute(tables[2])
    net = [round(nats(atoms[k,][2], 9752), 6) for k in (2, 3)]
    need(
        net == [-0.178691, 0.180249]
        and exact[1] - first[1] == 4
        and add_one(tables[0], tables[2], 2, tie_up=False)[1]
        == add_one(tables[0], tables[2], 2, light, tie_up=False)[1],
        "later office",
    )
    models = read("recorded-light-and-motion/RESULT.json")["forecasts"]
    a, b = [models[k] for k in ["light", "light_motion"]]
    need(
        a["guesses"] == [0, 0] and b["guesses"] == [r.index(max(r)) for r in b["train_counts"]],
        "motion actions",
    )
    hits = errors = same = total = 0
    need(
        len(b["later_counts"]) == 8
        and [[sum(v) for v in zip(*b["later_counts"][i : i + 4], strict=True)] for i in [0, 4]]
        == a["later_counts"],
        "joint inputs",
    )
    for group, guess in zip(b["later_counts"], b["guesses"], strict=True):
        need(group[1] == 0, "missing class")
        total += sum(group)
        if guess == 0:
            same += group[0]
        else:
            hits += group[guess]
            errors += group[0]
    need(
        (total, hits, errors, same + errors, same + hits) == (5888, 149, 5, 5594, 5738),
        "motion changes",
    )
    print(9, net, hits, errors)


def storage(read, *, compute=decompose):
    for place, size in [("office", 2), ("room", 4)]:
        data = []
        for split in ("train", "test"):
            obj = read(f"source-coupling-compression/evidence/campaign/laws/{place}-{split}.json")
            old = rows(obj["counts"], 4)
            mapped = Counter()
            for (x, a, b, t), v in old.items():
                mapped[x, a * b, a * b, t] += v
            need(mapped == rows(obj["mapped_counts"], 4), "coding")
            data.append([old, mapped])
        losses = [round(add_one(tr, te, size)[0], 6) for tr, te in zip(*data, strict=True)]
        if place == "room":
            need(losses == [0.204922, 0.258447], ("room", losses))
        else:
            occupied = [
                round(add_one(tr, te, 2, target=1)[0], 6) for tr, te in zip(*data, strict=True)
            ]
            need(
                losses == [0.312825, 0.267742] and occupied == [0.148113, 0.188528],
                ("office", losses, occupied),
            )
            need({(a, b) for _, a, b, _ in old} == {(1, 0), (1, 1)}, "office pair support")
            f, g = map(compute, data[1])
            wire = obj["wire"]
            need(
                [(w["mode"], w["total_bytes"]) for w in wire]
                == [("fixed", 3949), ("lossless", 2721), ("lossy", 2718)]
                and all(w["payload_bytes"] + w["header_bytes"] == w["total_bytes"] for w in wire),
                "storage bytes",
            )
            changes = {a: f[a][2] / g[a][2] for a in f}
            need(prod(changes.values()) == 1, "joint change")
            movement = prod(max(v, 1 / v) for v in changes.values())
            cuts = [
                prod(v for b, v in changes.items() if before(b, (mask,))) for mask in range(1, 8)
            ]
            cut = max(max(v, 1 / v) ** 2 for v in cuts)
            values = [round(nats(v, sum(old.values())), 6) for v in (movement, cut)]

            # F7 maximizes the sum of absolute changes along a nested chain.
            # Enumerate its six orders. Check whether a single subset suffices.
            def chain(order):
                x = [Fraction(1), cuts[order[0] - 1], cuts[order[0] + order[1] - 1], cuts[-1]]
                return prod(max(p / q, q / p) for p, q in zip(x[:-1], x[1:], strict=True))

            best = max(chain(v) for v in permutations([1, 2, 4]))
            need(
                movement >= best == cut and values == [0.582280, 0.291415],
                ("subset comparison", values),
            )
            print(10, "office occupied", occupied, "movement and simple bound", values)
        print(10, place, losses)


STUDIES_TO_CHECK = (
    command,
    steer,
    fish,
    office_faults,
    trains,
    robot,
    signs,
    stimulus,
    sensors,
    storage,
)
# Inputs relative to audit/research, reviewed at 7f698533fe66ae8cdc8f44bd8db9a2e0f2ad168c.
PINNED = {
    "wrist-command/observations.json": "311e6cbcb83478faee1050baa56e8e155e71eb3472faa762d136836af02cb0ce",
    "wrist-command/returns-3.10.0.json": "27519fd882ddedfc1aaf67902db255461048553ebf9069c18116a030d57284d9",
    "wrist-command/returns-3.11.0.json": "c25c7b1d2e2b221047c4ea2194f393c3a9f3b4b3e6b967880b1eb9c8815ad34e",
    "spiking-readout/results/metrics.json": "d335daa62971c154faace4adc71076885f4b229575e6e076d8b3d77ddcff590c",
    "recorded-imaging/zebrafish/counts.json": "990c423e689bcf8d18e891f45f3e34bc95f60615c666da0e08a88f7016271a0b",
    "fault-tolerant-shared-exclusions/results/average.json": "4759be1b569371ca5276bc949dbd3e125fbf79555fcd3c61dd4331d84ee8833e",
    "partition-agreement/observed.json": "4cb17fbf4d37112acb1aeac87b7a48e5dce3d1987a48d0a81fa675c3bffee82b",
    "partition-agreement/robot/counts.json": "7519ab28fa5b9a6aa2903056e121bc8c210bf16c3a2b668dbf27a1747e7f96e0",
    "../archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/data/component-bound-screen-20261011/input-analysis.json.txt": "b9061eb4c84ff9d3a5372ce359df5b78524cb23b44e89177e4947ce7bfba633c",
    "dendritic-stimulus-resolution/products-and-predictions.json": "c4cff8933d60c93e52dc501fc2a2bdc48433443da10f3e73875761a53e247ae1",
    "../evidence/real-occupancy-sensors-example-2026-09-08/descriptive-comparisons.json": "15798710c848225b45276134fa26ae5c04f9ffb0535f2bea23e33a4e19cd3487",
    "recorded-light-and-motion/RESULT.json": "452bd766540d8bec7647b8961634b449ece6d35ccec61892c79df3700f7b679e",
    "source-coupling-compression/evidence/campaign/laws/office-train.json": "45ffd4e3ed0d7d4e803c9cf34008a1a79e87577c0041343506774aed672b5e82",
    "source-coupling-compression/evidence/campaign/laws/office-test.json": "a22d503b0dac0dc6e940284172bc6b5a2627552238fdf6cbb68efd66f56888e0",
    "source-coupling-compression/evidence/campaign/laws/room-train.json": "4910dad4176ed180c5ddea7f9f8095babd15921ab46f12384e375da6eaed769e",
    "source-coupling-compression/evidence/campaign/laws/room-test.json": "35a608c33c60e8b2496ee23f2bc09b9a54d1815f838a63d1cffa5065666048d6",
}


def decode(name, raw):
    need(sha256(raw).hexdigest() == PINNED[name], "study input changed")
    return json.loads(raw, object_pairs_hook=unique)


def direct_checks(counts, atoms):
    """Check all cumulative products by matching tuples and by logical implication."""
    n = len(next(iter(counts))) - 1
    # Retain exact agreement patterns on all coordinates, including those
    # missing from the observed law. Logical implication cannot use only
    # the patterns present in the file.
    patterns = list(product((False, True), repeat=n))

    def event(groups, matches):
        return any(all(matches[i] for i in group) for group in groups)

    rules = {}
    for family in atoms:
        groups = [tuple(i for i in range(n) if (mask // 2**i) % 2) for mask in family]
        rules[family] = frozenset(s for s in patterns if event(groups, s))
    need(
        n in (2, 3) and len(atoms) == len(set(rules.values())) == (4 if n == 2 else 18),
        "logical cover",
    )
    total = sum(counts.values())
    for a, truth in rules.items():
        p = q = Fraction(1)
        for z, k in counts.items():
            same = hits = both = 0
            for y, v in counts.items():
                target = y[n] == z[n]
                match = tuple(y[i] == z[i] for i in range(n)) in truth
                same += v * target
                hits += v * match
                both += v * (target and match)
            need(0 < both <= min(hits, same), "unsupported match")
            p *= Fraction(total, hits) ** k
            q *= Fraction(same, both) ** k
        # The match for a implies every match with a superset of its truth table.
        factors = [atoms[b] for b, other in rules.items() if truth <= other]
        expected = (p, q, p / q)
        actual = tuple(prod(parts) for parts in zip(*factors, strict=True))
        need(actual == expected, "cumulative product")
    return 3 * len(rules)


def altered_atoms():
    # Keep both the component products and their quotient plausible.
    # This error cancels at the top. An intermediate cumulative must detect it.
    counts = Counter({(0, 0, 0): 1, (1, 1, 1): 1})
    atoms = decompose(counts)
    need(direct_checks(counts, atoms) == 12, "two-input control")
    changed = dict(atoms)
    for a, scale in [((1, 2), Fraction(1, 2)), ((1,), Fraction(2))]:
        p, q, r = atoms[a]
        changed[a] = p * scale, q, r * scale
    need(
        all(p >= 1 and q >= 1 and p / q == r for p, q, r in changed.values())
        and tuple(map(prod, zip(*changed.values(), strict=True)))
        == tuple(map(prod, zip(*atoms.values(), strict=True))),
        "inactive cancellation",
    )
    try:
        direct_checks(counts, changed)
    except ValueError as exc:
        if exc.args != ("cumulative product",):
            raise
    else:
        raise RuntimeError("missed cancelling changes")
    print("Two-input cancelling change rejected below the total")


def run(products=False):
    opened = set()
    totals = []

    def compute(counts):
        atoms = decompose(counts)
        totals.append(direct_checks(counts, atoms))
        return atoms

    def read(name):
        need(name not in opened, "repeated study input")
        opened.add(name)
        return decode(name, (STUDIES / name).read_bytes())

    for check in STUDIES_TO_CHECK:
        if products and check in (signs, stimulus, sensors, storage):
            check(read, compute=compute)
        else:
            check(read)
    if products:
        need(totals == [54] * 15 + [12] + [54] * 2 and sum(totals) == 930, "direct coverage")
        print(len(totals), "tables,", sum(totals), "cumulative products verified")
        altered_atoms()
    need(
        PINNED.keys() == opened and len(opened) == 16 and len(STUDIES_TO_CHECK) == 10,
        "study coverage",
    )
    print("10 comparisons, 16 inputs, 2 simulator releases")


def self_test():
    # Exercise the actual comparisons after loading the original input.
    # An unrelated error (including a byte mismatch) is a test failure.
    rejected = 0

    def reject(check, name, path, value, reason):
        nonlocal rejected
        changed = False

        def read(study):
            nonlocal changed
            data = decode(study, (STUDIES / study).read_bytes())
            if name == study:
                obj = data
                for item in path[:-1]:
                    obj = obj[item]
                need(obj[path[-1]] != value and not changed, "inactive change")
                obj[path[-1]] = value
                changed = True
            return data

        try:
            check(read)
        except ValueError as exc:
            if not changed or exc.args != (reason,):
                raise
            rejected += 1
        else:
            raise RuntimeError(("accepted change", name, path))

    name = "wrist-command/observations.json"
    try:
        decode(name, (STUDIES / name).read_bytes() + b" ")
    except ValueError as exc:
        if exc.args != ("study input changed",):
            raise
        rejected += 1
    else:
        raise RuntimeError("unregistered bytes")
    try:
        json.loads('{"count": 3, "count": 3}', object_pairs_hook=unique)
    except ValueError as exc:
        if exc.args != ("duplicate key",):
            raise
        rejected += 1
    else:
        raise RuntimeError("duplicate key")
    reject(command, name, ["3.10.0-00", "ticks", 1, -1], 41, "projected record")
    reject(
        command,
        "wrist-command/returns-3.10.0.json",
        ["3.10.0-00-00", "rows", 0, 0],
        2,
        "history length",
    )
    name = "spiking-readout/results/metrics.json"
    reject(steer, name, ["train", "action_differences", 1, 4], 1, "training agreement")
    reject(
        steer,
        name,
        ["evaluation", "drop", "physical", "sign", "per_start", 0, "v"],
        0,
        "unmatched test inputs",
    )
    reject(
        steer,
        name,
        ["evaluation", "drop", "matched", "per_start", 0, "errors", "bound"],
        69,
        "flight",
    )
    reject(
        fish, "recorded-imaging/zebrafish/counts.json", ["z00", "train", 2], 35, "pooled fractions"
    )
    reject(
        office_faults,
        "fault-tolerant-shared-exclusions/results/average.json",
        [
            "primary_four_physical_sensors",
            "recordings",
            "test",
            "conditions",
            "f=1,k=1,random",
            "loss",
            "consistency",
        ],
        "3",
        "loss order",
    )
    reject(
        trains,
        "partition-agreement/observed.json",
        ["runs", "20261025-4-each", "bins", "bound"],
        1,
        "activity limits",
    )
    reject(
        robot, "partition-agreement/robot/counts.json", ["ordered", "counts", 0, 0], 48, "transfers"
    )
    reject(
        signs,
        ARCHIVE,
        ["results", 0, "evaluations", 0, "diagnostics", "joint_counts", 0, 0],
        True,
        "cells",
    )
    reject(
        signs,
        ARCHIVE,
        ["results", 0, "evaluations", 0, "mgw", "nodes", 0, "decimal80", 5],
        "1e-80",
        "residue locations",
    )
    reject(
        stimulus,
        "dendritic-stimulus-resolution/products-and-predictions.json",
        ["10", "withheld", "basal", 0, 1],
        10,
        "stimulus grid",
    )
    reject(
        sensors,
        "recorded-light-and-motion/RESULT.json",
        ["forecasts", "light", "later_counts", 0, 0],
        4021,
        "joint inputs",
    )
    reject(
        storage,
        "source-coupling-compression/evidence/campaign/laws/office-test.json",
        ["wire", 0, "total_bytes"],
        2718,
        "storage bytes",
    )
    need(rejected == 16, "wrong control count")
    print(rejected, "alterations rejected for the expected reasons")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"], ["--products"]):
        raise SystemExit("use no argument, --self-test or --products")
    run(products=sys.argv[1:] == ["--products"])
    if sys.argv[1:] == ["--self-test"]:
        self_test()
