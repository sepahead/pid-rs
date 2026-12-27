"""Recompute the finite comparisons directly from individual rows and code classes.

This implementation neither imports compare.py nor calls Rust. The source tables
are shared. A second calculation is not an independent experiment.
"""

from collections import Counter
from decimal import Decimal as D, ROUND_HALF_EVEN, localcontext
from fractions import Fraction as F
from itertools import product
from math import fsum, isfinite, log, prod
import argparse
import json
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
X = list(product((0, 1), repeat=2))
Rows = list(product((0, 1), repeat=3))
P = ("base", "first", "second", "pair", "either")


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def decode(raw):
    def unique(pairs):
        out = {}
        for key, value in pairs:
            check(key not in out, "duplicate key")
            out[key] = value
        return out

    def reject(_):
        raise ValueError("nonfinite token")

    return json.loads(raw, object_pairs_hook=unique, parse_constant=reject)


def shape(value, spec):
    """Distinguish JSON numbers and flags before checking their values.

    A tuple describes a fixed array, a list a sequence of one type, and
    a dictionary the exact field set. Never infer types from the output.
    """
    if type(spec) is dict:
        check(type(value) is dict and value.keys() == spec.keys(), "result fields")
        for key, item in spec.items():
            shape(value[key], item)
    elif type(spec) is tuple:
        check(type(value) is list and len(value) == len(spec), "result length")
        for data, item in zip(value, spec, strict=True):
            shape(data, item)
    elif type(spec) is list:
        check(type(value) is list, "result list")
        for item in value:
            shape(item, spec[0])
    else:
        check(type(value) is spec, "result type")


TWO = (int, int)
ERRORS = (TWO, TWO)
FLAGS = (bool, bool)
INFO = dict(
    mi=(str,) * 3,
    atoms=(str,) * 12,
    contrasts=(str,) * 4,
    signs=(int,) * 19,
    support=int,
)
SCORE = dict(p=(str,) * 4, square=str, log=str, ties=int, false_miss=ERRORS)
BIT = dict(
    refits=[SCORE],
    train_entropy=[str],
    mask=int,
    ties=[int],
    actions={
        m + t: dict(flip=int, mask=int, direct=TWO)
        for m in ("pair", "either")
        for t in "01"
    },
)


def instruments(fish):
    return (*P, "bit", "last") if fish else (*P, "bit")


def case_types(result, fish):
    names = instruments(fish)
    spec = dict(
        train=INFO,
        test=INFO,
        optimal_pair=str,
        excess=str,
        one_bit=BIT,
        scores={m: SCORE for m in names},
        constants=ERRORS,
        unseen=int,
        empty_queries=[int],
        directions={a + "-" + b: TWO for a in names for b in names if a != b},
        codes=list,
    )
    if fish:
        spec["mae"] = [str]
    elif "structural" in result:
        spec["structural"] = [str]
    shape(result, spec)
    for i, record in enumerate(result["codes"]):
        shape(
            record,
            dict(
                places=int if i else type(None),
                inputs=int,
                occupied=int,
                distinct=int,
                loss=str,
                same_rates=bool,
                recover_p=bool,
                lookup=FLAGS,
                threshold=FLAGS,
            ),
        )


def group_types(report, fish):
    names = instruments(fish)
    levels = ["exact", *map(str, range(7))]
    tally = (int, int, int)
    scores = {m: (str, str, ERRORS, int) for m in names}
    scores["constants"] = ERRORS
    spec = dict(
        scores=scores,
        n=int,
        excess=str,
        unseen=int,
        codes={s: (int, int, int, int, TWO, TWO, str) for s in levels},
        beats_singles=TWO,
        gain={a + "-" + b: (tally, tally) for a in names for b in names if a != b},
        train_signs=(tally,) * 19,
        test_signs=(tally,) * 19,
        pair_gain_lost={m: TWO for m in P[:3]},
    )
    if fish:
        spec["mae"] = [str]
    shape(report, spec)


def close(x, y, label):
    u, v = float(x), float(y)
    check(isfinite(u) and isfinite(v) and abs(u - v) < 1e-12, label)


def events(table):
    check(
        type(table) is list
        and len(table) == 8
        and all(type(n) is int and n >= 0 for n in table)
        and 1 <= sum(table) <= 5000,
        "table",
    )
    return [r for r, n in zip(Rows, table, strict=True) for _ in range(n)]


def mask(name, x, r):
    a, b = x
    c, d, _ = r
    return (True, a == c, b == d, (a, b) == (c, d), a == c or b == d)[P.index(name)]


def estimate(rows, test):
    result = []
    for x in X:
        sub = [v for a, b, v in rows if test(x, (a, b, v))]
        result.append(F(sum(sub) + 1, len(sub) + 2))
    return result


def probability(rows, forecast):
    factors = Counter(
        (forecast[X.index((a, b))] if y else 1 - forecast[X.index((a, b))])
        for a, b, y in rows
    )
    return prod(p**n for p, n in factors.items())


def neg_log(rows, forecast):
    return -fsum(
        log(float(forecast[X.index((a, b))] if y else 1 - forecast[X.index((a, b))]))
        for a, b, y in rows
    ) / len(rows)


def counts(rows, bits):
    mistakes = Counter(y for a, b, y in rows if bits[X.index((a, b))] != y)
    return [mistakes[0], mistakes[1]]


def decisions(values, tie):
    return [int(v >= F(1, 2) if tie else v > F(1, 2)) for v in values]


def test_score(result, rows, forecast):
    check([F(v) for v in result["p"]] == forecast, "probabilities")
    squared = sum((forecast[X.index((a, b))] - y) ** 2 for a, b, y in rows) / len(rows)
    check(F(result["square"]) == squared, "squared error")
    close(result["log"], neg_log(rows, forecast), "log loss")
    check(
        result["ties"] == sum(forecast[X.index((a, b))] == F(1, 2) for a, b, _ in rows),
        "tie count",
    )
    check(
        result["false_miss"] == [counts(rows, decisions(forecast, t)) for t in (0, 1)],
        "errors",
    )
    return probability(rows, forecast), squared


def empirical(rows, result):
    checks = Counter(rows)
    check(result["support"] == len(checks), "support")
    sums = [[] for _ in range(19)]
    exact = [F(1)] * 19
    for (a, b, y), count in checks.items():
        subset = [r for r in rows if r[2] == y]
        # Build cumulative terms first, then subtract on the two-source lattice.
        parts = []
        weights = []
        for sample in (rows, subset):
            masses = [
                F(sum(mask(m, (a, b), r) for r in sample), len(sample)) for m in P[1:]
            ]
            # Use empirical event probabilities directly. Products give exact
            # signs, even when two logarithms agree to displayed precision.
            x, z, t, h = masses
            weights.append((1 / h, h / x, h / z, x * z / (h * t)))
            logs = [-log(float(m)) for m in masses]
            u, v, p, r = logs
            parts.append([r, u - r, v - r, p - u - v + r])
        plus, minus = parts
        net = [u - v for u, v in zip(plus, minus, strict=True)]
        r, i, j, _ = net
        entries = [r + i, r + j, fsum(net)] + [
            v for z in zip(plus, minus, net, strict=True) for v in z
        ]
        entries += [entries[2] - entries[0], entries[2] - entries[1], -i, -j]
        positive, negative = weights
        net_ratio = [x / y for x, y in zip(positive, negative, strict=True)]
        r, i, j, _ = net_ratio
        ratios = [r * i, r * j, prod(net_ratio)] + [
            z for row in zip(positive, negative, net_ratio, strict=True) for z in row
        ]
        ratios.extend([ratios[2] / ratios[0], ratios[2] / ratios[1], 1 / i, 1 / j])
        exact = [u * v**count for u, v in zip(exact, ratios, strict=True)]
        for out, value in zip(sums, entries, strict=True):
            out.append(value * count)
    signed = [fsum(s) / len(rows) for s in sums]
    values = result["mi"] + result["atoms"] + result["contrasts"]
    check(len(signed) == len(result["signs"]) == len(values) == 19, "terms")
    for x, y, z, q in zip(signed, values, result["signs"], exact, strict=True):
        close(x, y, "information")
        check(type(z) is int and z == (q > 1) - (q < 1), "atom sign")


def groups(rows, code):
    totals = Counter(code[X.index((a, b))] for a, b, _ in rows)
    pairs = Counter((code[X.index((a, b))], y) for a, b, y in rows)
    return prod(F(n, totals[k]) ** n for (k, _), n in pairs.items()), fsum(
        n * log(totals[k] / n) for (k, _), n in pairs.items()
    ) / len(rows)


def look(code, values):
    return len(set(zip(code, values, strict=True))) == len(set(code))


def increasing(code, d):
    return d in [[int(x >= b) for x in code] for b in sorted(set(code))] + [[0] * 4]


def rounded(v, places):
    if places is None:
        return v
    # Denominators are at most 5,002. This resolves exact half cases and
    # leaves more than enough precision for each nonzero separation.
    with localcontext() as c:
        c.prec = 40
        return F(
            (D(v.numerator) / D(v.denominator)).quantize(
                D(1).scaleb(-places), rounding=ROUND_HALF_EVEN
            )
        )


def storage(rows, results, full, match):
    occupied = {X.index((a, b)) for a, b, _ in rows}
    opt, base = groups(rows, X)
    close(base, results["optimal_pair"], "optimum")
    close(results["excess"], neg_log(rows, match) - groups(rows, match)[1], "excess")
    check(len(results["codes"]) == 8, "precision roster")
    for k, item in zip([None, *range(7)], results["codes"], strict=True):
        code = [rounded(v, k) for v in match]
        like, h = groups(rows, code)
        check(
            k == item["places"]
            and item["distinct"] == len(set(code))
            and item["occupied"] == len({code[j] for j in occupied})
            and item["inputs"] == len(occupied),
            "rounding",
        )
        check((opt == like) == item["same_rates"] and opt >= like, "collision")
        close(item["loss"], h - base, "coding loss")
        check(look(code, full) == item["recover_p"], "reconstruction")
        for t in (0, 1):
            d = decisions(full, t)
            check(
                item["lookup"][t] == look(code, d)
                and item["threshold"][t] == increasing(code, d),
                "action recovery",
            )


def case(item, result):
    case_types(result, "train_last" in item)
    train, test = events(item["train"]), events(item["test"])
    for k, r in (("train", train), ("test", test)):
        empirical(r, result[k])
    p = {m: estimate(train, lambda x, r: mask(m, x, r)) for m in P}
    storage(test, result, p["pair"], p["either"])
    bits = result["one_bit"]
    check(len(bits["refits"]) == len(bits["train_entropy"]) == 8, "masks")
    fits, candidates = {}, {}
    for j in range(8):
        vector = tuple(map(int, format(j, "04b")[::-1]))
        code = (0,) + vector[:3]
        key, h = groups(train, code)
        close(h, bits["train_entropy"][j], "mask objective")
        candidates[j] = key
        fits[j] = estimate(train, lambda x, r: code[X.index(x)] == code[X.index(r[:2])])
        test_score(bits["refits"][j], test, fits[j])
    chosen = max(candidates, key=candidates.get)
    check(
        chosen == bits["mask"]
        and [j for j in candidates if candidates[j] == candidates[chosen]]
        == bits["ties"],
        "training selection",
    )
    p["bit"] = fits[chosen]
    for name in ("pair", "either"):
        for t in (0, 1):
            d = decisions(p[name], t)
            v = bits["actions"][name + str(t)]
            check(
                [v["flip"]] + [v["flip"] ^ int(b) for b in f"{v['mask']:03b}"[::-1]]
                == d
                and v["direct"] == counts(test, d),
                "action bit",
            )
    variants = {m: test for m in p}
    if "structural" in result:
        check(len(result["structural"]) == 2, "structural length")
        for j, m in enumerate(("first", "second")):
            close(result["structural"][j], neg_log(test, p[m]), "constant input")
    if "train_last" in item:
        for rows, field in [(train, "train_last"), (test, "test_last")]:
            check(
                Counter(r[1:] for r in rows)
                == Counter(r[1:] for r in events(item[field])),
                "last target pairs",
            )
        p["last"] = estimate(events(item["train_last"]), lambda x, r: x[0] == r[0])
        variants["last"] = events(item["test_last"])
        check(len(item["mae"]) == len(result["mae"]) == 5, "error roster")
        for a, b in zip(item["mae"], result["mae"], strict=True):
            close(F(a), b, "absolute error")
    check(p.keys() == result["scores"].keys(), "model count")
    metrics = {m: test_score(result["scores"][m], variants[m], f) for m, f in p.items()}
    for x in p:
        for y in p:
            if x != y:
                f, s = metrics[x]
                g, t = metrics[y]
                check(
                    result["directions"][x + "-" + y]
                    == [(f < g) - (f > g), (s > t) - (s < t)],
                    "gain",
                )
    occupied = {r[:2] for r in train}
    check(
        result["constants"] == [counts(test, [j] * 4) for j in (0, 1)]
        and result["empty_queries"] == [X.index(q) for q in X if q not in occupied]
        and result["unseen"] == sum(r[:2] not in occupied for r in test),
        "constants or unseen",
    )


def grouped(cases, observed):
    """Check all printed averages and counts, including the sensitivity analysis."""
    expected = (
        {"fish"} if set(k[0] for k in cases) == {"z"} else {k[0] + k[2:] for k in cases}
    )
    check(expected == observed.keys() and expected, "group roster")
    for group in sorted(expected):
        rows = [r for k, r in cases.items() if group == "fish" or k[0] + k[2:] == group]
        n = len(rows)
        report = observed[group]
        group_types(report, group == "fish")
        check(n == report["n"] == (64 if group == "fish" else 5), "group count")
        names = set(P) | {"bit"}
        if group == "fish":
            names.add("last")
            check(len(report["mae"]) == 5, "error dimensions")
            for j in range(5):
                close(
                    report["mae"][j],
                    fsum(float(r["mae"][j]) for r in rows) / n,
                    "mean absolute error",
                )
        check(report["scores"].keys() == names | {"constants"}, "summary models")
        check(report["unseen"] == sum(r["unseen"] for r in rows), "unseen total")
        close(
            report["excess"], fsum(float(r["excess"]) for r in rows) / n, "mean excess"
        )

        def errors(items):
            return [
                [sum(item[t][j] for item in items) for j in range(2)] for t in range(2)
            ]

        check(
            errors([r["constants"] for r in rows]) == report["scores"]["constants"],
            "constant errors",
        )
        for model in sorted(names):
            vals = [r["scores"][model] for r in rows]
            a, b, c, d = report["scores"][model]
            close(a, fsum(float(s["log"]) for s in vals) / n, "mean log loss")
            close(b, sum(F(s["square"]) for s in vals) / n, "mean squared error")
            check(
                c == errors([s["false_miss"] for s in vals])
                and d == sum(s["ties"] for s in vals),
                "total errors",
            )

        def counts(values):
            tally = Counter(values)
            return [tally[i] for i in [1, 0, -1]]

        for k in ("train", "test"):
            check(
                report[k + "_signs"]
                == [
                    counts(col)
                    for col in zip(*(r[k]["signs"] for r in rows), strict=True)
                ],
                "sign total",
            )
        keys = {a + "-" + b for a in names for b in names if a != b}
        check(
            report["gain"].keys() == keys
            and all(r["directions"].keys() == keys for r in rows),
            "directions",
        )
        for key in sorted(keys):
            check(
                report["gain"][key]
                == [
                    counts(col)
                    for col in zip(*(r["directions"][key] for r in rows), strict=True)
                ],
                "gain total",
            )
        won = {
            label: {
                i
                for i, r in enumerate(rows)
                if r["directions"]["pair-" + label][0] == -1
            }
            for label in ["first", "second", "base"]
        }
        dual = won["first"] & won["second"]
        check(
            report["beats_singles"] == [len(dual), len(dual & won["base"])],
            "joint wins",
        )
        check(report["pair_gain_lost"].keys() == won.keys(), "comparison roster")
        for label in won:
            w = [rows[i]["directions"]["either-" + label][0] for i in won[label]]
            check(
                report["pair_gain_lost"][label] == [len(w) - w.count(-1), w.count(1)],
                "gain lost",
            )
        degrees = ["exact", *map(str, range(7))]
        check(report["codes"].keys() == set(degrees), "decimal roster")
        for k, label in enumerate(degrees):
            pieces = [r["codes"][k] for r in rows]
            a, b, c, d, e, f, g = report["codes"][label]
            check(
                [a, b, c, d]
                == [
                    sum(p["distinct"] == 4 for p in pieces),
                    sum(p["inputs"] == p["occupied"] for p in pieces),
                    sum(p["same_rates"] for p in pieces),
                    sum(p["recover_p"] for p in pieces),
                ],
                "code totals",
            )
            for key, totals in [("lookup", e), ("threshold", f)]:
                check(
                    totals
                    == [sum(v) for v in zip(*(p[key] for p in pieces), strict=True)],
                    "action totals",
                )
            close(g, fsum(float(p["loss"]) for p in pieces) / n, "mean code loss")


def all_cases(name, data, all_scores):
    check(name in ("face-task", "zebrafish"), "study name")
    fields = {"cases", "groups"}
    if name == "face-task":
        fields.update(("first_change", "sensitivity"))
    check(type(all_scores) is dict and set(all_scores) == fields, "study fields")
    cases = all_scores["cases"]
    keys = (
        {f"z{i}{j}" for i in range(9) if i != 3 for j in range(8)}
        if name == "zebrafish"
        else {f"{m}{i}{w}{t}" for i in "12345" for m, w, t in product("ef", "rp", "ai")}
    )
    check(keys == cases.keys() == data.keys(), "case list")
    if name == "face-task":
        electrical = {k for k in keys if k.startswith("e")}
        check(
            electrical
            == set(all_scores["first_change"])
            == {k for k, v in data.items() if "alternative" in v},
            "timing comparisons",
        )
    grouped(cases, all_scores["groups"])
    if name == "face-task":
        grouped(all_scores["first_change"], all_scores["sensitivity"])
    for key in sorted(keys):
        try:
            check(
                ("structural" in cases[key]) == (key.endswith("ra")),
                "structural roster",
            )
            case(data[key], cases[key])
            if key[0] == "e":
                check(
                    ("structural" in all_scores["first_change"][key])
                    == (key.endswith("ra")),
                    "alternate structural roster",
                )
                case(data[key]["alternative"], all_scores["first_change"][key])
        except ValueError as ex:
            raise ValueError(f"{key} {ex}") from ex
    return len(cases)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=("zebrafish", "face-task"))
    parser.add_argument("scores", type=Path)
    args = parser.parse_args()
    raw = (HERE / args.name / "counts.json").read_bytes()
    pins = {
        "zebrafish": "990c423e689bcf8d18e891f45f3e34bc95f60615c666da0e08a88f7016271a0b",
        "face-task": "a092d55f9756134e4a24518f3a5e91c762e956a311878389c6f4b3e50f3dd459",
    }
    check(sha256(raw).hexdigest() == pins[args.name], "counts digest")
    data = decode(raw)
    all_scores = decode(args.scores.read_bytes())
    n = all_cases(args.name, data, all_scores)
    print(args.name, n, "comparisons checked with expanded rows, plus group totals")


if __name__ == "__main__":
    main()
