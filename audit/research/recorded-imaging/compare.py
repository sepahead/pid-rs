"""Exact finite comparisons for two-bit instruments. No fitting on test rows."""

import argparse
import hashlib
import json
import subprocess
from collections import defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALL = tuple(range(4))
MODELS = ("base", "first", "second", "pair", "either")
BITS = tuple(product(range(2), repeat=3))
# Data files and pinned claims are checked separately from recomputing the scores.
FACE = "a092d55f9756134e4a24518f3a5e91c762e956a311878389c6f4b3e50f3dd459"
FISH = "990c423e689bcf8d18e891f45f3e34bc95f60615c666da0e08a88f7016271a0b"


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def law(values):
    need(
        type(values) is list
        and len(values) == 8
        and all(type(x) is int and 0 <= x <= 5000 for x in values),
        "cell counts",
    )
    need(0 < sum(values) <= 5000, "table size")
    return tuple(zip(values[::2], values[1::2], strict=True))


def select(q, model):
    return {
        "base": ALL,
        "first": (q & 2, (q & 2) + 1),
        "second": (q & 1, (q & 1) + 2),
        "pair": (q,),
        "either": tuple(i for i in ALL if i != 3 - q),
    }[model]


def vector(table, keys):
    return tuple(sum(table[q][y] for q in keys) for y in range(2))


def pooling(table, groups, pseudo):
    p = []
    for group in groups:
        n, h = vector(table, group)
        p.append(F(h + pseudo, n + h + 2 * pseudo) if n + h or pseudo else None)
    return tuple(p)


def fitted(table, model, pseudo=1):
    return pooling(table, [select(q, model) for q in ALL], pseudo)


def recode(table, code, pseudo):
    need(len(code) == 4, "incomplete code")
    return pooling(table, [[i for i in ALL if code[i] == v] for v in code], pseudo)


def sign(x):
    return int(x > 0) - int(x < 0)


@lru_cache(maxsize=16384)
def ln(x):
    need(x > 0, "log domain")
    return D(x.numerator).ln() - D(x.denominator).ln()


def as_decimal(x):
    return D(x.numerator) / D(x.denominator)


def fmt(x):
    if isinstance(x, F):
        x = as_decimal(x)
    return format(x if x else D(0), ".32f")


def frequency(table, code):
    """Likelihood under a forecast. The exact product fixes every comparison."""
    need(len(code) == 4, "incomplete probability")
    like = F(1)
    weights = defaultdict(int)
    square = F(0)
    for (n, h), p in zip(table, code, strict=True):
        if not n + h:
            continue
        need(p is not None and 0 <= p <= 1, "forecast range")
        for weight, prob in ((n, 1 - p), (h, p)):
            if weight:
                need(prob > 0, "zero observed probability")
                like *= prob**weight
                weights[prob] += weight
                square += weight * (1 - prob) ** 2
    size = sum(map(sum, table))
    loss = -sum((weights[prob] * ln(prob) for prob in sorted(weights)), D(0))
    return like, loss / size, square / size


def action(table, actions):
    need(len(actions) == 4 and all(z in (0, 1) for z in actions), "actions")
    return [
        sum(c[0] for c, a in zip(table, actions, strict=True) if a),
        sum(c[1] for c, a in zip(table, actions, strict=True) if not a),
    ]


def decide(p, tie):
    need(tie in (0, 1), "tie choice")
    return tuple(int(2 * z > 1 or (2 * z == 1 and tie == 1)) for z in p)


def score(table, p):
    like, loss, sq = frequency(table, p)
    return (
        like,
        loss,
        sq,
        {
            "p": [str(z) for z in p],
            "log": fmt(loss),
            "square": str(sq),
            "false_miss": [action(table, decide(p, t)) for t in (0, 1)],
            "ties": sum(sum(table[q]) for q in ALL if 2 * p[q] == 1),
        },
    )


def atom_ratios(z):
    a, b, joint, either = z
    return either, a / either, b / either, joint * either / (a * b)


def empirical(t):
    # Each term is an integer-weighted log of a positive rational. Record its
    # product before the logarithm, so that zero and both signs are decidable.
    n = sum(map(sum, t))
    totals = vector(t, ALL)
    local = {}
    factors = [F(1)] * 15
    sums = [D(0)] * 15
    for q in ALL:
        cells = [vector(t, select(q, model)) for model in MODELS[1:]]
        for y, count in enumerate(t[q]):
            if not count:
                continue
            plus = [F(n, sum(pair)) for pair in cells]
            minus = [F(totals[y], pair[y]) for pair in cells]
            ratios = [a / b for a, b in zip(plus[:3], minus[:3], strict=True)]
            for u, v in zip(atom_ratios(plus), atom_ratios(minus), strict=True):
                need(u >= 1 and v >= 1, "negative component")
                ratios += [u, v, u / v]
            local[q * 2 + y] = [ln(x) for x in ratios[3:]]
            for j, ratio in enumerate(ratios):
                factors[j] *= ratio**count
                sums[j] += count * ln(ratio)
    # A separate computation scores the empirical posterior at each actual query.
    likes = {k: frequency(t, fitted(t, k, 0))[0] for k in MODELS}
    direct = [likes[k] / likes["base"] for k in MODELS[1:]]
    means = [v / n for v in sums]
    need(factors[:3] + [factors[5]] == direct, "empirical score identity")
    a, b, pair = factors[:3]
    shared, u, v, joint = factors[5::3]
    need(
        a == shared * u and b == shared * v and pair == shared * u * v * joint,
        "reconstruction",
    )
    need(
        pair / a == v * joint and pair / b == u * joint and pair >= max(a, b),
        "conditional identity",
    )
    aux = [
        (pair / a, means[2] - means[0]),
        (pair / b, means[2] - means[1]),
        (shared / a, means[5] - means[0]),
        (shared / b, means[5] - means[1]),
    ]
    checks = list(zip(factors, means, strict=True)) + aux
    need(
        all(
            abs(v) < D("1e-42") if x == 1 else sign(v) == sign(x - 1) for x, v in checks
        ),
        "numeric signs",
    )
    report = {
        "support": len(local),
        "mi": list(map(fmt, means[:3])),
        "atoms": list(map(fmt, means[3:])),
        "contrasts": [fmt(v) for _, v in aux],
        "signs": [sign(x - 1) for x, _ in checks],
    }
    return report, means, local


def rounded(p, places):
    if places is None:
        return p
    scale = 10**places
    return tuple(F(round(x * scale), scale) for x in p)


def functional(code, target):
    return all(
        v != w or a == b
        for v, a in zip(code, target, strict=True)
        for w, b in zip(code, target, strict=True)
    )


def monotone(code, actions):
    return all(
        v > w or a <= b
        for v, a in zip(code, actions, strict=True)
        for w, b in zip(code, actions, strict=True)
    )


def storage(t, pair, either):
    empirical_pair = fitted(t, "pair", 0)
    optimum, full_loss, _ = frequency(t, empirical_pair)
    used = [q for q in ALL if sum(t[q])]
    choices = [decide(pair, j) for j in (0, 1)]
    reports = []
    for places in (None, *range(7)):
        code = rounded(either, places)
        best = recode(t, code, 0)
        like, risk, _ = frequency(t, best)
        ok = functional([code[q] for q in used], [empirical_pair[q] for q in used])
        need(optimum >= like and (optimum == like) == ok, "information loss")
        need(
            sign(optimum - like) == sign(risk - full_loss)
            if not ok
            else abs(risk - full_loss) < D("1e-42"),
            "risk difference",
        )
        reports.append(
            {
                "places": places,
                "distinct": len(set(code)),
                "occupied": len({code[i] for i in used}),
                "inputs": len(used),
                "loss": fmt(D(0) if ok else risk - full_loss),
                "same_rates": ok,
                "recover_p": functional(code, pair),
                "lookup": [functional(code, d) for d in choices],
                "threshold": [monotone(code, d) for d in choices],
            }
        )
    q, e, _ = frequency(t, either)
    like, h, _ = frequency(t, recode(t, either, 0))
    need(like >= q, "optimal report")
    return reports, fmt(e - h), fmt(full_loss)


def partition(mask):
    return (0, mask & 1, (mask >> 1) & 1, (mask >> 2) & 1)


def bits(training, test, models):
    ranks, results = [], []
    for mask in range(8):
        code = partition(mask)
        ranks.append(frequency(training, recode(training, code, 0)))
        results.append(score(test, recode(training, code, 1))[3])
    criterion = max(row[0] for row in ranks)
    ties = [i for i, row in enumerate(ranks) if row[0] == criterion]
    chosen = ties[0]
    extra = {}
    for model in ("pair", "either"):
        for t in range(2):
            actions = decide(models[model], t)
            m = sum((actions[i] ^ actions[0]) << (i - 1) for i in range(1, 4))
            need(
                score(test, recode(training, actions, 1))[3] == results[m],
                "label refit",
            )
            extra[model + str(t)] = {
                "mask": m,
                "flip": actions[0],
                "direct": action(test, actions),
            }
    return {
        "ties": ties,
        "mask": chosen,
        "train_entropy": [fmt(row[1]) for row in ranks],
        "refits": results,
        "actions": extra,
    }


def compare(train, test, last=None):
    models = {k: fitted(train, k) for k in MODELS}
    data = bits(train, test, models)
    models["bit"] = recode(train, partition(data["mask"]), 1)
    if last is not None:
        models["last"] = fitted(last[0], "first")
    results = {m: score(last[1] if m == "last" else test, p) for m, p in models.items()}
    roster = [(x, y) for x in models for y in models if x != y]
    gains = {}
    for x, y in roster:
        p, a, c, _ = results[x]
        q, b, d, _ = results[y]
        g = sign(q - p)
        need(sign(a - b) == g if g else abs(a - b) < D("1e-42"), "score direction")
        gains[x + "-" + y] = [g, sign(c - d)]
    reports, excess, floor = storage(test, models["pair"], models["either"])
    return {
        "scores": {m: item[3] for m, item in results.items()},
        "directions": gains,
        "empty_queries": [i for i in ALL if not sum(train[i])],
        "unseen": sum(sum(test[i]) for i in ALL if not sum(train[i])),
        "constants": [action(test, [t] * 4) for t in (0, 1)],
        "codes": reports,
        "excess": excess,
        "optimal_pair": floor,
        "one_bit": data,
    }


def roster(dataset):
    if dataset == "zebrafish":
        return {f"z{c}{g}" for c in "01245678" for g in range(8)}
    need(dataset == "face-task", "dataset")
    return {
        f"{m}{p}{w}{k}" for m in "ef" for p in range(1, 6) for w in "rp" for k in "ai"
    }


def read(name, digest):
    raw = (HERE / name / "counts.json").read_bytes()
    need(hashlib.sha256(raw).hexdigest() == digest, "counts digest")
    rows = json.loads(raw)
    need(rows.keys() == roster(name), "study roster")
    return rows


def expected_inputs(dataset):
    """Derive each required Rust table from pinned rows before scoring.

    This path uses neither analyse(), select(), nor the fitted forecasts.
    The second input of a structural control is fixed at zero. The first
    is one of the measured bits. The target stays in the last position.
    """
    raw = read(dataset, FISH if dataset == "zebrafish" else FACE)
    required = {}
    for key, entry in raw.items():
        variants = [(key, entry)]
        if key.startswith("e"):
            variants.append(("alt" + key, entry["alternative"]))
        for name, sample in variants:
            for split in ("train", "test"):
                cells = sample[split]
                law(cells)
                required[name + split] = tuple(cells)
                if key.endswith("ra"):
                    for axis, side in enumerate(("first", "second")):
                        control = [0] * 8
                        for idx, n in enumerate(cells):
                            bit = (idx >> (2 - axis)) & 1
                            control[4 * bit + (idx & 1)] += n
                        required[name + side + split] = tuple(control)
    totals = (len(required), sum(n > 0 for t in required.values() for n in t))
    need(
        totals == {"zebrafish": (128, 897), "face-task": (180, 1199)}[dataset],
        "input coverage",
    )
    return required


def require_coverage(tables, required):
    need(tables.keys() == required.keys() and bool(required), "requested tables")
    occupied = 0
    for name, (cells, means, local) in tables.items():
        need(
            tuple(cells) == required[name] and all(type(n) is int for n in cells),
            "requested counts",
        )
        keys = {i for i, n in enumerate(required[name]) if n > 0}
        need(
            keys == local.keys() and all(type(i) is int for i in local),
            "requested support",
        )
        need(
            len(means) == 15 and all(len(row) == 12 for row in local.values()),
            "requested terms",
        )
        occupied += len(keys)
    return occupied


def check_rust(rust, tables, dataset):
    count = require_coverage(tables, expected_inputs(dataset))
    text = "".join(
        f"{key} " + " ".join(map(str, row[0])) + "\n" for key, row in tables.items()
    )
    run = subprocess.run(
        [rust], input=text, capture_output=True, text=True, timeout=180, check=True
    )
    need(not run.stderr, "Rust diagnostic")
    seen = check_reply(run.stdout, tables)
    need(seen == len(tables) + count, "returned support")
    return seen


def check_reply(output, tables):
    expected = {}
    for key, (cells, means, local) in tables.items():
        expected[key, "mean"] = (sum(cells), D(1), means)
        for k, atoms in local.items():
            expected[key, str(k)] = (cells[k], D(cells[k]) / sum(cells), atoms)
    visited = set()
    for line in output.splitlines():
        key, index, n, probability, *numbers = line.split()
        record = key, index
        need(record in expected and record not in visited, "Rust roster")
        visited.add(record)
        count, mass, values = expected[record]
        need(
            int(n) == count and abs(D(probability) - mass) < D("1e-14"),
            "Rust frequencies",
        )
        need(
            len(numbers) == len(values)
            and all(
                abs(v - D(w)) <= D("1e-11")
                for v, w in zip(values, numbers, strict=True)
            ),
            "Rust values",
        )
    need(visited == set(expected) and bool(expected), "Rust coverage")
    return len(visited)


def analyse(entries, dataset):
    need(entries.keys() == roster(dataset), "cases")
    reports = {}
    tables = {}
    for key, item in sorted(entries.items()):
        train, test = (law(item[k]) for k in ("train", "test"))
        last = None
        if key.startswith("z"):
            last = (law(item["train_last"]), law(item["test_last"]))
            for pair, alt in zip((train, test), last, strict=True):
                need(
                    all(
                        vector(pair, (i, i + 2)) == vector(alt, (i, i + 2))
                        for i in (0, 1)
                    ),
                    "last alignment",
                )
        record = compare(train, test, last)
        for name, table in (("train", train), ("test", test)):
            report, means, local = empirical(table)
            tables[key + name] = item[name], means, local
            record[name] = report
        if last:
            record["mae"] = [fmt(F(x)) for x in item["mae"]]
        elif key[2:] == "ra":
            # Pair one original input with the person's fixed T1 voxel count.
            controls = []
            for side in ("first", "second"):

                def collapse(t):
                    return (
                        vector(t, select(0, side)),
                        (0, 0),
                        vector(t, select(3, side)),
                        (0, 0),
                    )

                ct, cv = collapse(train), collapse(test)
                for label, t in (("train", ct), ("test", cv)):
                    result, avg, cells = empirical(t)
                    tables[key + side + label] = (
                        [x for cell in t for x in cell],
                        avg,
                        cells,
                    )
                    need(
                        [result["signs"][i] for i in (1, 5, 11, 14, 15)] == [0] * 5,
                        "structural zero",
                    )
                need(
                    all(
                        fitted(ct, "pair")[j] == fitted(ct, "first")[j] for j in (0, 2)
                    ),
                    "structural input",
                )
                need(
                    all(
                        fitted(ct, "either")[j] == fitted(ct, "base")[j] for j in (0, 2)
                    ),
                    "structural match",
                )
                exact = score(cv, fitted(ct, "pair"))
                plain = fitted(train, side)
                need(
                    all(
                        fitted(ct, "pair")[2 * (j // 2 if side == "first" else j % 2)]
                        == v
                        for j, v in enumerate(plain)
                    ),
                    "structural probability",
                )
                direct = score(test, plain)
                need(
                    exact[:3] == direct[:3]
                    and exact[3]["false_miss"] == direct[3]["false_miss"]
                    and exact[3]["ties"] == direct[3]["ties"],
                    "structural forecast",
                )
                controls.append(exact[3]["log"])
            record["structural"] = controls
        reports[key] = record
    return reports, tables


def summarise(reports):
    size = len(reports)
    need(size in (5, 64), "summary count")
    models = list(reports[0]["scores"])
    comparisons = {}
    for model in models:
        block = [r["scores"][model] for r in reports]
        ll = sum(D(x["log"]) for x in block) / size
        sq = sum(F(x["square"]) for x in block) / size
        counts = [
            [sum(x["false_miss"][j][k] for x in block) for k in (0, 1)] for j in (0, 1)
        ]
        comparisons[model] = [fmt(ll), fmt(sq), counts, sum(x["ties"] for x in block)]
    comparisons["constants"] = [
        [sum(r["constants"][j][k] for r in reports) for k in (0, 1)] for j in (0, 1)
    ]
    comp = {}
    for name in reports[0]["directions"]:
        comp[name] = [
            [sum(r["directions"][name][j] == s for r in reports) for s in (1, 0, -1)]
            for j in (0, 1)
        ]

    def directions(r, k):
        return r["directions"][k][0]

    extra = {}
    for k in ("first", "second", "base"):
        extra[k] = [
            sum(
                directions(r, k + "-pair") > 0 and directions(r, k + "-either") <= 0
                for r in reports
            ),
            sum(
                directions(r, k + "-pair") > 0 and directions(r, k + "-either") < 0
                for r in reports
            ),
        ]
    wins = [
        sum(all(directions(r, s + "-pair") > 0 for s in keys) for r in reports)
        for keys in (("first", "second"), ("first", "second", "base"))
    ]
    codes = {}
    for idx in range(8):
        items = [r["codes"][idx] for r in reports]
        codes["exact" if idx == 0 else str(items[0]["places"])] = [
            sum(x["distinct"] == 4 for x in items),
            sum(x["occupied"] == x["inputs"] for x in items),
            sum(x["same_rates"] for x in items),
            sum(x["recover_p"] for x in items),
            [sum(x["lookup"][j] for x in items) for j in (0, 1)],
            [sum(x["threshold"][j] for x in items) for j in (0, 1)],
            fmt(sum(D(x["loss"]) for x in items) / size),
        ]
    result = {
        "n": size,
        "scores": comparisons,
        "gain": comp,
        "pair_gain_lost": extra,
        "beats_singles": wins,
        "codes": codes,
        "unseen": sum(r["unseen"] for r in reports),
        "excess": fmt(sum(D(r["excess"]) for r in reports) / size),
    }
    for part in ("train", "test"):
        choices = [r[part]["signs"] for r in reports]
        result[part + "_signs"] = [
            [sum(r[j] == s for r in choices) for s in (1, 0, -1)] for j in range(19)
        ]
    if size == 64:
        result["mae"] = [
            fmt(sum(D(r["mae"][j]) for r in reports) / size) for j in range(5)
        ]
    return result


def grouped(reports, dataset):
    if dataset == "zebrafish":
        return {"fish": summarise(list(reports.values()))}
    by_group = defaultdict(list)
    for k, r in reports.items():
        by_group[k[0] + k[2:]].append(r)
    return {k: summarise(v) for k, v in by_group.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", choices=("zebrafish", "face-task"))
    parser.add_argument("--rust", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    name = args.dataset
    entries = read(name, FISH if name == "zebrafish" else FACE)
    with localcontext() as ctx:
        ctx.prec = 60
        results, tables = analyse(entries, name)
        output = {"cases": results, "groups": grouped(results, name)}
        if name == "face-task":
            need(
                {k for k, v in entries.items() if "alternative" in v}
                == {k for k in entries if k.startswith("e")},
                "timing comparisons",
            )
            both = {
                k: v["alternative"] if k.startswith("e") else v
                for k, v in entries.items()
            }
            alt, extra = analyse(both, name)
            output["first_change"] = {k: r for k, r in alt.items() if k.startswith("e")}
            output["sensitivity"] = {
                k: r for k, r in grouped(alt, name).items() if k.startswith("e")
            }
            for k, record in extra.items():
                if k.startswith("e"):
                    tables["alt" + k] = record
        n = check_rust(args.rust.resolve(), tables, name)
    raw = json.dumps(output, sort_keys=True, indent=1).encode() + b"\n"
    if args.output:
        with args.output.open("xb") as file:
            file.write(raw)
    else:
        need((HERE / name / "results.json").read_bytes() == raw, "retained comparisons")
    print(
        name,
        len(results),
        "comparisons",
        len(tables),
        "tables",
        n - len(tables),
        "occupied cells",
        hashlib.sha256(raw).hexdigest(),
    )


if __name__ == "__main__":
    main()
