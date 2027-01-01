"""Cross-check ten retrospective application summaries from retained inputs."""

import json
import sys
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
from math import fsum, log, prod, sqrt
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


def same_counts(observed, expected):
    """Compare nested integer lists without treating True or 1.0 as 1."""
    if type(expected) is int:
        return type(observed) is int and observed == expected
    return (
        type(observed) is list
        and len(observed) == len(expected)
        and all(same_counts(x, y) for x, y in zip(observed, expected, strict=True))
    )


def count_matrix(m, nr, nc):
    return (
        type(m) is list
        and len(m) == nr
        and all(
            type(row) is list and len(row) == nc and all(type(v) is int and v >= 0 for v in row)
            for row in m
        )
    )


def training_scores(training, names):
    # Rows are predictions. Columns are commands from the teacher.
    actions = range(3)
    scores = training["scores"]
    reference = scores["bound"]["matrix"]
    for k in (*names, "variation"):
        s = scores[k]
        m = s["matrix"]
        need(
            count_matrix(m, 3, 3) and (k == "variation" or m == reference),
            "training matrix",
        )
        actual = list(map(sum, zip(*m, strict=True)))
        predicted = list(map(sum, m))
        n = sum(actual)
        errors = [actual[i] - m[i][i] for i in actions]
        by_start = [r["errors"][k] for r in training["per_start"]]
        need(
            n == 3600
            and actual == [488, 2624, 488]
            and all(
                same_counts(s[key], value)
                for key, value in [
                    ("n", n),
                    ("actual", actual),
                    ("predicted", predicted),
                    ("by_class", errors),
                    ("errors", sum(errors)),
                ]
            )
            and all(type(e) is int and 0 <= e <= 300 for e in by_start)
            and sum(by_start) == sum(errors)
            and (
                k == "variation"
                or by_start == [r["errors"]["bound"] for r in training["per_start"]]
            ),
            "training margins",
        )
        if k == "majority":
            need("one_refit_for_diagnosis" not in s, "majority diagnosis")
            continue
        diagnosis = s["one_refit_for_diagnosis"]
        costs = [n - sum(m[i][p[i]] for i in actions) for p in permutations(actions)]
        optima = [j for j, cost in enumerate(costs) if cost == min(costs)]
        # A training assignment may use each command exactly once.
        # A separate, less restricted decoder can repeat a command.
        need(
            optima == [0]
            and costs[0] == sum(errors)
            and all(
                same_counts(diagnosis[key], value)
                for key, value in [
                    ("table", m),
                    ("costs", costs),
                    ("permutations", optima),
                    ("errors", min(costs)),
                    ("unrestricted_errors", n - sum(map(max, m))),
                    ("unrestricted_actions", [r.index(max(r)) - 1 for r in m]),
                ]
            ),
            "training permutations",
        )
        p, q = products(m)
        for value, key in [(p, "bound"), (q, "variation_bound")]:
            limit = diagnosis[key]
            need(
                type(limit) is int and 0 <= limit <= 2 * n and 4**limit <= value < 4 ** (limit + 1),
                "training limit",
            )
        need(
            diagnosis["bound"] >= min(costs)
            and same_counts(diagnosis["cap"], 2 * n // 3)
            and same_counts(diagnosis["capped"], min(2 * n // 3, diagnosis["bound"])),
            "training cap",
        )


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
    training_scores(training, names)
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
    totals = {0: 446, 1: 1232, 2: 451, 4: 909, 5: 406, 6: 681, 7: 451, 8: 412}
    need(set(counts) == {f"z{i}{j}" for i in totals for j in range(8)}, "fish tables")
    result = Counter()
    checked = 0
    ties = set()
    for name, row in counts.items():
        need(count_matrix([row["train"]], 1, 8), "fish counts")
        low, high = row["train"][::2], row["train"][1::2]
        need(
            len(low) == len(high) == 4 and all(a + b > 0 for a, b in zip(low, high, strict=True)),
            "four input pairs",
        )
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
        need(sum(row["train"]) == totals[int(name[1])], "fish training size")
        actions = [int(a < b) for a, b in zip(low, high, strict=True)]
        ties.update((name, i) for i in range(4) if low[i] == high[i] and actions[i] == 0)
        ok = []
        for digits in [0, 1]:
            reports = [round(x, digits) for x in pooled]
            # One conflict refutes any lookup that only sees this report.
            # Otherwise each report has a unique required action.
            clashes = [
                (i, j)
                for i, j in combinations(range(4), 2)
                if reports[i] == reports[j] and actions[i] != actions[j]
            ]
            codes = sorted(set(reports))
            matches = []
            for assignment in product((0, 1), repeat=len(codes)):
                rule = dict(zip(codes, assignment, strict=True))
                if [rule[x] for x in reports] == actions:
                    matches.append(assignment)
                checked += 1
            need(len(matches) == int(not clashes), "fish decoder")
            ok.append(not clashes)
        result[tuple(ok)] += 1
    need(ties == {("z11", 2), ("z72", 1), ("z75", 2)} and checked == 784, "fish coverage")
    need(
        result == {(True, False): 51, (False, True): 3, (True, True): 4, (False, False): 6},
        "lookup",
    )
    print(3, dict(result), checked, "binary lookups, three tied queries assigned low")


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


def train_fields(run, threads):
    # This identity depends on the uniform block copies in these recordings.
    # Only a replay of the archived events can establish the copy pattern.
    need(type(run) is dict and set(run) == {"train", "bins", "observed", "ids"}, "train record")
    observed = run["observed"]
    need(
        type(observed) is list
        and len(observed) == 7
        and all(type(v) is int and v >= 0 for v in observed),
        "event counts",
    )
    local, received, missing, extra, m_time, e_time, intact = observed
    need(
        local - missing == received - extra >= 0
        and local - m_time == received - e_time
        and m_time <= missing
        and e_time <= extra,
        "event totals",
    )
    train = run["train"]
    need(
        set(train) == {"groups", "literal", "best", "D", "bound", "conditional_bound"}, "train keys"
    )
    groups = train["groups"]
    need(type(groups) is int and groups * threads == 1000, "distinct trains")
    need(intact * threads == 1000, "intact channels")
    need(
        type(train["best"]) is type(train["literal"]) is float
        and train["best"] == (1000 - groups) / 1000
        and train["literal"] == (1000 - intact) / 1000,
        "train errors",
    )
    # Each complete input train has mass 1/1000. Each received train
    # represents exactly 'threads' such inputs. Keep the untruncated bound.
    need(
        all(
            type(train[k]) is float and abs(train[k] - v) < 1e-12
            for k, v in (
                ("D", log(threads)),
                ("bound", {1: 0, 2: 0.5, 4: 1, 8: 1.5}[threads]),
                ("conditional_bound", 1 - 1 / threads),
            )
        ),
        "train limits",
    )
    bins = run["bins"]
    need(
        type(bins) is dict
        and set(bins)
        == {
            "cells",
            "duplicates",
            "D",
            "VI",
            "VI_bound",
            "bound",
            "first",
            "second",
            "best",
            "best_permutation",
            "errors",
            "false_rate",
            "miss_rate",
        },
        "activity keys",
    )
    cells = bins["cells"]
    need(
        type(cells) is list and len(cells) == 4 and all(type(v) is int and v >= 0 for v in cells),
        "activity counts",
    )
    a, b, c, d = cells
    duplicates = bins["duplicates"]
    need(
        type(duplicates) is list
        and len(duplicates) == 2
        and all(type(v) is int and v >= 0 for v in duplicates)
        and duplicates == [local - c - d, received - b - d],
        "event bins",
    )
    # Each active bin contains one event here. In a joint active bin
    # the ticks can differ. The exact match still needs the two raw lists.
    need(
        duplicates == [0, 0]
        and missing + extra >= 1000 - intact
        and (intact == 1000) == (missing == extra == 0)
        and 0 <= missing - c == extra - b <= d
        and received % threads == 0
        and local - missing >= received // threads
        and d >= received // threads,
        "event agreement",
    )
    ids = run["ids"]
    need(
        type(ids) is list
        and len(ids) == 2
        and all(
            type(v) is str and len(v) == 64 and all(c in "0123456789abcdef" for c in v) for v in ids
        )
        and (ids[0] == ids[1]) == (intact == 1000),
        "stream identifiers",
    )
    counts = {"identity": b + c, "reversed": a + d, "silent": c + d, "active": a + b}
    need(
        type(bins["errors"]) is dict
        and all(type(k) is int for k in bins["errors"].values())
        and bins["errors"] == counts
        and bins["best"] == [name for name, v in counts.items() if v == min(counts.values())],
        "binary actions",
    )
    need(
        a + b > 0
        and c + d > 0
        and sum(cells) == 2_000_000
        and all(
            type(bins[k]) is float and bins[k] == v
            for k, v in (
                ("best_permutation", min(b + c, a + d) / 2_000_000),
                ("false_rate", b / (a + b)),
                ("miss_rate", c / (c + d)),
            )
        ),
        "activity rates",
    )


def seed_summaries(runs, summary):
    # Recalculate the five columns from the eight seed values for each form.
    # The sample standard deviation has denominator 7. The two forms repeat
    # the data here. They are never pooled as sixteen independent observations.
    def columns(row):
        bins = row["bins"]
        return {
            **{"train_" + k: v for k, v in row["train"].items()},
            **{"count_" + k: v for k, v in bins["errors"].items()},
            **{
                name + str(i): v
                for name in ("cells", "duplicates")
                for i, v in enumerate(bins[name])
            },
            **{
                name: bins[name]
                for name in (
                    "D",
                    "VI",
                    "VI_bound",
                    "best_permutation",
                    "bound",
                    "false_rate",
                    "first",
                    "miss_rate",
                    "second",
                )
            },
        }

    need(
        type(summary) is dict
        and set(summary) == {f"{n}-{form}" for n in (1, 2, 4, 8) for form in ("each", "list")},
        "summary cases",
    )
    for test, entries in summary.items():
        rows = [columns(runs[f"{seed}-{test}"]) for seed in range(20261025, 20261033)]
        need(type(entries) is dict and set(entries) == set(rows[0]), "summary keys")
        for field, reported in entries.items():
            ordered = sorted(row[field] for row in rows)
            mean = fsum(ordered) / 8
            dev = sqrt(fsum((v - mean) ** 2 for v in ordered) / 7)
            expected = [mean, dev, (ordered[3] + ordered[4]) / 2, ordered[0], ordered[-1]]
            need(
                type(reported) is list
                and len(reported) == 5
                and all(
                    type(x) is type(y) and (x == y if i != 1 else abs(x - y) < 1e-12)
                    for i, (x, y) in enumerate(zip(reported, expected, strict=True))
                ),
                "seed summaries",
            )


def trains(read):
    report = read("partition-agreement/observed.json")
    need(
        type(report) is dict
        and set(report) == {"runs", "summary"}
        and type(report["runs"]) is dict,
        "train report",
    )
    runs = report["runs"]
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
        threads = int(name.split("-")[1])
        train_fields(run, threads)
        a, b, c, d = run["bins"]["cells"]
        total = a + b + c + d
        need(total == 2000000 and c + d > 0, "cell milliseconds")
        # Clipping the limit at 1 can erase strict order. Check that the
        # comparison is below 1 here as well as comparing cell factors.
        p, q, first_part, second_part = 0.0, 0.0, 0.0, 0.0
        for r, s, v in [(a + b, a + c, a), (a + b, b + d, b), (c + d, a + c, c), (c + d, b + d, d)]:
            if v:
                first_part += v * log((r + s - v) / r)
                second_part += v * log((r + s - v) / s)
                p += v * log((r + s - v) ** 2 / (r * s))
                q += v * log(r * s / v**2)
        b1, b2 = [v / (total * log(4)) for v in (p, q)]
        need(
            0 <= b1 <= b2 < 1
            and all(
                type(run["bins"][k]) is float and abs(run["bins"][k] - v) < 1e-12
                for k, v in (
                    ("bound", b1),
                    ("VI_bound", b2),
                    ("D", p / total),
                    ("VI", q / total),
                    ("first", first_part / total),
                    ("second", second_part / total),
                )
            ),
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
        need((b + c > 0) == (threads > 1), "activity by thread count")
        if threads == 4:
            identity.append((b + c) / total)
            missed.append(c / (c + d))
    need(
        all(
            runs[f"{seed}-{threads}-list"] == runs[f"{seed}-{threads}-each"]
            for seed in range(20261025, 20261033)
            for threads in (1, 2, 4, 8)
        ),
        "paired recordings",
    )
    seed_summaries(runs, report["summary"])
    first = runs["20261025-4-each"]
    local, received, *_, intact = first["observed"]
    need(
        received - local == 30
        and first["train"]["groups"] == 250
        and intact == 250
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


def count_width(counts):
    # These retained tables use integer codes and contain occupied cells only.
    need(type(counts) in (dict, Counter) and counts, "count table")
    first = next(iter(counts))
    need(type(first) is tuple and len(first) in (3, 4), "count table")
    need(
        all(
            type(row) is tuple
            and len(row) == len(first)
            and all(type(x) is int for x in row)
            and type(k) is int
            and k > 0
            for row, k in counts.items()
        ),
        "count table",
    )
    return len(first) - 1


def reference_rules(n):
    """Enumerate all increasing match rules independently of decompose."""
    need(type(n) is int and n in (2, 3), "source count")
    full = frozenset(range(n))
    proper = [frozenset(s) for k in range(1, n) for s in combinations(range(n), k)]
    rules = {}
    # A match rule rejects no agreement and accepts complete agreement.
    # Enumerate its values on the remaining 2 or 6 possible patterns.
    for flags in product((False, True), repeat=len(proper)):
        truth = {full} | {s for s, hit in zip(proper, flags, strict=True) if hit}
        if any(a < b and b not in truth for a in truth for b in proper):
            continue
        minimal = [s for s in truth if not any(t < s for t in truth)]
        family = tuple(sorted(sum(2**i for i in s) for s in minimal))
        need(family not in rules, "repeated minimal groups")
        rules[family] = frozenset(truth)
    need(len(rules) == len(set(rules.values())) == (4 if n == 2 else 18), "logical cover")
    return rules


def validate_products(atoms, rules):
    # Python equates 1, True, 1.0 and Fraction(1). Check types before set equality.
    need(
        type(atoms) is dict
        and all(type(f) is tuple and all(type(g) is int for g in f) for f in atoms)
        and atoms.keys() == rules.keys(),
        "family roster",
    )
    for triple in atoms.values():
        need(
            type(triple) is tuple
            and len(triple) == 3
            and all(type(k) is Fraction and k > 0 for k in triple),
            "product type",
        )
        p, q, net = triple
        need(p >= 1 and q >= 1 and p / q == net, "component identity")


def decompose(counts):
    # A group uses its input bits. For each family of incomparable groups
    # form the union of the matches with a single scan per occupied row.
    n = count_width(counts)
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
    validate_products(result, reference_rules(n))
    return result


def sensor_partitions(data):
    # The five daily tables are a partition of one later block. The
    # presence target folds 1, 2 and 3 people into the same class.
    daily = {
        "later_day_" + day: n
        for day, n in [
            ("2017-12-24", 126),
            ("2017-12-25", 1716),
            ("2017-12-26", 1063),
            ("2018-01-10", 997),
            ("2018-01-11", 1048),
        ]
    }
    block = daily | {"later_block": 4950}
    expected = {
        ("UCI357", "original"): {"earlier_exposed": 2665, "later_exposed": 9752},
        ("UCI864", "original"): block,
        ("UCI864", "presence"): block,
    }
    tables = {}
    for s in data["results"]:
        pair = (s["collection"], s["target"])
        need(pair in expected and pair not in tables, "collection and target")
        classes = list(range(4 if pair == ("UCI864", "original") else 2))
        need(
            same_counts(s["classes"], classes)
            and s["source_order"] == ["light", "CO2", "temperature"],
            "sensor variables",
        )
        tables[pair] = {}
        for e in s["evaluations"]:
            key = e["partition"]
            need(key not in tables[pair], "repeated partition")
            d = e["diagnostics"]
            c = rows(d["joint_counts"], 4)
            need(
                key in expected[pair]
                and type(d["n"]) is int
                and sum(c.values()) == d["n"] == expected[pair][key],
                "partition size",
            )
            need(
                all(t in classes and all(i in range(4) for i in (x, y, z)) for x, y, z, t in c)
                and same_counts(
                    d["target_counts"],
                    [sum(v for k, v in c.items() if k[-1] == t) for t in classes],
                ),
                "target counts",
            )
            tables[pair][key] = c
        need(tables[pair].keys() == expected[pair].keys(), "partitions")
    need(tables.keys() == expected.keys(), "sensor tables")
    for target in ("original", "presence"):
        series = tables["UCI864", target]
        pooled = Counter()
        for day in daily:
            pooled.update(series[day])
        need(dict(pooled) == series["later_block"], "sum over days")
    for key in block:
        folded = Counter()
        for (x, y, z, t), v in tables["UCI864", "original"][key].items():
            folded[x, y, z, int(t > 0)] += v
        need(dict(folded) == tables["UCI864", "presence"][key], "presence coding")
    return tables


def stored_values(nodes):
    reference = reference_rules(3)
    stored = {}
    for item in nodes:
        masks = item["source_masks"]
        need(
            type(masks) is list
            and all(type(m) is int for m in masks)
            and tuple(masks) in reference
            and item["key"] == "+".join(f"{m:02d}" for m in masks),
            "source masks",
        )
        need(tuple(masks) not in stored, "repeated masks")
        raw = item["decimal80"]
        need(
            type(raw) is list
            and len(raw) == 6
            and all(type(t) is str and Decimal(t).is_finite() for t in raw),
            "decimal fields",
        )
        stored[tuple(masks)] = raw
    need(reference.keys() == stored.keys(), "stored nodes")
    return stored


def signs(read, *, compute=decompose):
    data = read(ARCHIVE)
    checked = sensor_partitions(data)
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
            counts = checked[key[:2]][partition]
            atoms = compute(counts)
            stored = stored_values(ev["mgw"]["nodes"])
            need(atoms.keys() == stored.keys(), "stored nodes")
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
    print(7, len(seen), dict(result), "four exact zeros in residuals, one signed")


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
    for field, reason in [
        ("train_counts", "training inputs by motion"),
        ("later_counts", "joint inputs"),
    ]:
        coarse, fine = a[field], b[field]
        need(
            count_matrix(coarse, 2, 4)
            and count_matrix(fine, 8, 4)
            and [[sum(v) for v in zip(*fine[i : i + 4], strict=True)] for i in (0, 4)] == coarse,
            reason,
        )
    need(
        a["guesses"] == [0, 0]
        and all(
            same_counts(model["guesses"], [r.index(max(r)) for r in model["train_counts"]])
            for model in (a, b)
        ),
        "motion actions",
    )
    hits = errors = same = total = 0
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
    n = count_width(counts)
    # Construct the entire order before looking at the supplied labels.
    # Include patterns which do not occur in the observed distribution.
    rules = reference_rules(n)
    validate_products(atoms, rules)
    total = sum(counts.values())
    for a, truth in rules.items():
        p = q = Fraction(1)
        for z, k in counts.items():
            same = hits = both = 0
            for y, v in counts.items():
                target = y[n] == z[n]
                match = frozenset(i for i in range(n) if y[i] == z[i]) in truth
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


def product_controls():
    # The two copies below cannot distinguish "either" from "both".
    # An equal-weight parity table can. Each query has three matches
    # and one match with the observed target. The target occurs twice.
    parity = {(x, y, (x + y) % 2): 1 for x, y in product(range(2), repeat=2)}
    atoms = decompose(parity)
    need(
        atoms[1, 2] == (Fraction(4, 3) ** 4, Fraction(2) ** 4, Fraction(2, 3) ** 4)
        and direct_checks(parity, atoms) == 12,
        "overlap control",
    )
    rejected = Counter()

    def reject(counts, changed, reason):
        try:
            direct_checks(counts, changed)
        except ValueError as exc:
            if exc.args != (reason,):
                raise
            rejected[reason] += 1
        else:
            raise RuntimeError(("missed product change", reason))

    for n in (2, 3):
        counts = {tuple([x] * (n + 1)): 1 for x in range(2)}
        good = decompose(counts)
        need(direct_checks(counts, good) == (12 if n == 2 else 54), "copy control")
        for label in [
            (),
            (0,),
            (1 + 2**n,),
            (1 - 2**n,),
            (1, 1),
            (1, 3),
            (True,),
            (1.0,),
            (Fraction(1),),
        ]:
            changed = good.copy()
            item = changed.pop((1,))
            changed[label] = item
            reject(counts, changed, "family roster")
        changed = good.copy()
        changed[2, 1] = changed.pop((1, 2))
        reject(counts, changed, "family roster")
        changed = good.copy()
        del changed[1,]
        reject(counts, changed, "family roster")
        reject(counts, good | {(2**n,): good[1,]}, "family roster")
        for triple in [(True,) * 3, (1.0,) * 3, (Fraction(1),) * 2, (Fraction(0),) * 3]:
            reject(counts, good | {(1,): triple}, "product type")
        reject(counts, good | {(1,): (Fraction(1), Fraction(2), Fraction(1))}, "component identity")
        reject(counts, good | {(1,): (Fraction(2), Fraction(2), Fraction(1))}, "cumulative product")
        for bad in [
            {},
            {(0,): 1},
            counts | {(0,): 1},
            counts | {(2,) * (n + 1): 0},
            counts | {(0,) * (n + 1): -1},
            counts | {(0,) * (n + 1): True},
        ]:
            reject(bad, good, "count table")

    # A constant second input makes the two unique products different.
    # This tests the association between a valid label and its value.
    one = {(0, 0, 0): 1, (1, 0, 1): 1}
    swapped = decompose(one)
    need(
        direct_checks(one, swapped) == 12 and swapped[1,][2] == 4 and swapped[2,][2] == 1,
        "distinct inputs",
    )
    swapped[1,], swapped[2,] = swapped[2,], swapped[1,]
    reject(one, swapped, "cumulative product")
    need(
        rejected
        == {
            "family roster": 24,
            "product type": 8,
            "component identity": 2,
            "cumulative product": 3,
            "count table": 12,
        },
        "product control count",
    )
    print(sum(rejected.values()), "invalid tables, labels or products rejected")
    altered_atoms()


def altered_atoms():
    # Keep both the component products and their quotient plausible.
    # This error cancels at the top. An intermediate cumulative must detect it.
    counts = Counter({(0, 0, 0): 1, (1, 1, 1): 1})
    atoms = decompose(counts)
    need(
        direct_checks(counts, atoms) == 12
        and atoms[1, 2] == (4, 1, 4)
        and all(atoms[label] == (1, 1, 1) for label in [(1,), (2,), (3,)]),
        "two-input control",
    )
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
        product_controls()
    need(
        PINNED.keys() == opened and len(opened) == 16 and len(STUDIES_TO_CHECK) == 10,
        "study coverage",
    )
    print("10 comparisons, 16 inputs, 2 simulator releases")


def coupled_checks():
    source = "partition-agreement/observed.json"
    cases = {
        "all intact": "event agreement",
        "too few": "event agreement",
        "absent": "train record",
        "identifier": "stream identifiers",
        "extra": "activity keys",
        "summary": "seed summaries",
        "top": "train report",
    }
    for case, reason in cases.items():
        data = decode(source, (STUDIES / source).read_bytes())
        if case == "summary":
            data["summary"]["4-each"]["train_groups"][0] = 249.0
        elif case == "top":
            data["unused"] = 0
        else:
            t = 1 if case == "all intact" else 4
            for form in ("each", "list"):
                run = data["runs"][f"20261025-{t}-{form}"]
                if case == "all intact":
                    run["observed"][2:4] = [1, 1]
                elif case == "too few":
                    run["observed"][2:6] = [0, 30, 0, 30]
                elif case == "absent":
                    del run["ids"]
                elif case == "identifier":
                    run["ids"][1] = "g" * 64
                elif case == "extra":
                    run["bins"]["unexpected"] = None
                else:
                    raise RuntimeError(case)
        try:
            trains(lambda name: data)
        except ValueError as exc:
            if exc.args != (reason,):
                raise
        else:
            raise RuntimeError(("accepted change in both forms or summary", case))
    need(len(cases) == 7, "coupled controls")
    print("Two impossible event records and five invalid reports rejected")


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
                old = obj[path[-1]]
                need(
                    (type(old) is not type(value) or old != value) and not changed,
                    "inactive change",
                )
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
    # Corrupt labels and scores after the file identities have passed.
    before_application = rejected
    f = "recorded-imaging/zebrafish/counts.json"

    def renamed(name):
        need(name == f, "wrong study")
        table = decode(name, (STUDIES / name).read_bytes())
        table["wrong-label"] = table.pop("z00")
        return table

    try:
        fish(renamed)
    except ValueError as exc:
        if exc.args != ("fish tables",):
            raise
        rejected += 1
    else:
        raise RuntimeError("renamed training table")
    reject(fish, f, ["z11", "train", 4], 34.0, "fish counts")
    reject(fish, f, ["z75", "train", 4], 13, "fish training size")
    name = "spiking-readout/results/metrics.json"
    where = ["train", "scores", "error"]
    diag = where + ["one_refit_for_diagnosis"]
    reject(steer, name, where + ["matrix", 0, 0], 247, "training matrix")
    reject(steer, name, where + ["matrix", 0, 1], 28.0, "training matrix")
    reject(steer, name, where + ["predicted", 0], 277, "training margins")
    reject(steer, name, diag + ["permutations"], [1], "training permutations")
    reject(steer, name, diag + ["permutations", 0], False, "training permutations")
    reject(steer, name, diag + ["costs", 5], 1027, "training permutations")
    reject(steer, name, diag + ["bound"], 1370, "training limit")
    reject(steer, name, diag + ["cap"], 2399, "training cap")
    name = "recorded-light-and-motion/RESULT.json"
    base = ["forecasts", "light"]
    reject(sensors, name, base + ["train_counts", 0], [2, 0, 0, 1821], "training inputs by motion")
    reject(sensors, name, base + ["guesses", 1], False, "motion actions")
    reject(sensors, name, ["forecasts", "light_motion", "guesses", 2], 3, "motion actions")
    p = ["results", 0, "evaluations", 0]
    reject(signs, ARCHIVE, p + ["mgw", "nodes", 7, "source_masks", 0], True, "source masks")
    reject(signs, ARCHIVE, p + ["mgw", "nodes", 0, "key"], "01+02", "source masks")
    reject(signs, ARCHIVE, p + ["mgw", "nodes", 1, "decimal80", 2], "NaN", "decimal fields")
    reject(signs, ARCHIVE, p + ["diagnostics", "n"], 2665.0, "partition size")
    reject(signs, ARCHIVE, p + ["diagnostics", "target_counts", 0], 1694, "target counts")
    reject(signs, ARCHIVE, ["results", 1, "source_order", 1], "temperature", "sensor variables")
    for collection, day, node, component in [
        (1, 4, 15, 4),
        (1, 4, 17, 4),
        (2, 0, 10, 3),
        (2, 0, 10, 5),
    ]:
        path = [
            "results",
            collection,
            "evaluations",
            day,
            "mgw",
            "nodes",
            node,
            "decimal80",
            component,
        ]
        reject(signs, ARCHIVE, path, "0", "residue locations")
    need(rejected - before_application == 24, "application controls")
    print("24 changes to labels, counts, training decisions and residuals rejected")
    # A name-preserving channel and a distinct sequence happened to give
    # identical counts. Test the original fields separately in every run.
    source = "partition-agreement/observed.json"
    runs = decode(source, (STUDIES / source).read_bytes())["runs"]
    before_changes = rejected
    for name, row in runs.items():
        for group, key, reason in (
            ("train", "groups", "distinct trains"),
            ("observed", 6, "intact channels"),
            ("train", "literal", "train errors"),
            ("train", "best", "train errors"),
            ("train", "D", "train limits"),
            ("train", "bound", "train limits"),
            ("train", "conditional_bound", "train limits"),
        ):
            old = row[group][key]
            new = old - 1 if type(old) is int else old + 0.001
            reject(trains, source, ["runs", name, group, key], new, reason)
    need(rejected - before_changes == 7 * 64, "train control coverage")
    print(rejected - before_changes, "changes to complete spike trains rejected")
    first = ["runs", "20261025-4-each"]
    for field, new, reason in (
        (["observed", 0], 116857, "event totals"),
        (["observed", 6], 250.0, "event counts"),
        (["train", "groups"], 250.0, "distinct trains"),
        (["bins", "cells", 0], 1801372.0, "activity counts"),
        (["bins", "duplicates", 0], 1, "event bins"),
        (["bins", "best"], ["identity"], "binary actions"),
        (["bins", "miss_rate"], 0.0, "activity rates"),
        (["bins", "errors", "identity"], 163509, "binary actions"),
        (["bins", "VI"], 0.0, "activity limits"),
    ):
        reject(trains, source, first + field, new, reason)
    need(rejected - before_changes == 457, "additional spike controls")
    print("Nine further changes to types, events, rates and decisions rejected")
    coupled_checks()
    product_controls()


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"], ["--products"]):
        raise SystemExit("use no argument, --self-test or --products")
    run(products=sys.argv[1:] == ["--products"])
    if sys.argv[1:] == ["--self-test"]:
        self_test()
