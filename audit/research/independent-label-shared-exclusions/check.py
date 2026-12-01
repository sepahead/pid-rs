"""Recreate the finite independent-label study from categorical counts."""

import argparse
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys


BITS = 80
GRID = 1 << BITS
WEIGHTS = ((1,), (1, 1), (1, 3), (3, 2, 1), (1, 1, 1, 1), (4, 1, 1, 1, 1))
NAMES = ("information", "shared", "unique_r", "unique_c", "synergy")


def require(ok, note):
    if not ok:
        raise ValueError(note)


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def series(z):
    """Natural logarithm for 1 <= z <= 2, with a positive tail bound."""
    require(1 <= z <= 2, "range of logarithm series")
    x = (z - 1) / (z + 1)
    power = x
    square = x * x
    total = F(0)
    for j in range(36):
        total += 2 * power / (2 * j + 1)
        power *= square
    return total, total + 2 * power / (73 * (1 - square))


@lru_cache(maxsize=None)
def log_grid(q):
    require(q > 0, "logarithm requires a positive rational")
    if q < 1:
        lo, hi = log_grid(1 / q)
        return -hi, -lo
    k = q.numerator.bit_length() - q.denominator.bit_length()
    if q < 1 << k:
        k -= 1
    lo, hi = series(q / (1 << k))
    if k:
        l2, h2 = log_two()
        lo, hi = lo + k * l2, hi + k * h2
    return floor(lo * GRID), ceil(hi * GRID)


@lru_cache(maxsize=1)
def log_two():
    return series(F(2))


def marginals(rows):
    require(isinstance(rows, dict) and len(rows) > 0, "nonempty joint counts")
    r, c, t, rc, rt, ct = (Counter() for _ in range(6))
    for key, w in rows.items():
        require(isinstance(key, tuple) and len(key) == 3, "joint key arity")
        require(type(w) is int and w > 0, "positive occupied integer count")
        i, j, k = key
        for dest, subkey in ((r, i), (c, j), (t, k), (rc, (i, j)),
                             (rt, (i, k)), (ct, (j, k))):
            dest[subkey] += w
    return sum(r.values()), r, c, t, rc, rt, ct


def is_independent_pair(rows, n, c, rt):
    return all(n * rows.get((r, j, t), 0) == w * cnt
               for (r, t), w in rt.items() for j, cnt in c.items())


def raw_counts(table, weights):
    require(isinstance(table, (tuple, list)) and table, "empty table")
    require(all(isinstance(row, (tuple, list)) and row for row in table),
            "empty table row")
    require(all(len(row) == len(table[0]) for row in table), "ragged table")
    require(all(type(v) is int and v >= 0 for row in table for v in row),
            "nonnegative integer source-target counts")
    require(any(v for row in table for v in row), "zero total")
    require(isinstance(weights, (tuple, list)) and weights
            and all(type(w) is int and w > 0 for w in weights),
            "positive integer relative label weights")
    return {(r, c, t): v * w for r, row in enumerate(table)
            for t, v in enumerate(row) if v for c, w in enumerate(weights)}


def count_factors(rows, require_independence=True):
    n, r, c, t, rc, rt, ct = marginals(rows)
    independent = is_independent_pair(rows, n, c, rt)
    if require_independence:
        require(independent, "label does not factor from the joint source and target")
    products = {name: F(1) for name in NAMES}
    sums = {name: [0, 0] for name in NAMES}
    for (i, j, k), w in rows.items():
        union = r[i] + c[j] - rc[i, j]
        match = rt[i, k] + ct[j, k] - w
        shared = F(n * match, union * t[k])
        info_r = F(n * rt[i, k], r[i] * t[k])
        info_c = F(n * ct[j, k], c[j] * t[k])
        info_both = F(n * w, rc[i, j] * t[k])
        factors = (info_r, shared, info_r / shared,
                   info_c / shared, info_both * shared / (info_r * info_c))
        if require_independence:
            p, q = F(r[i], n), F(c[j], n)
            d = q / (p + (1 - p) * q)
            conditional, target = F(rt[i, k], r[i]), F(t[k], n)
            mixture = (1 - d) * conditional + d * target
            require(F(match, union) == mixture, "event and mixture disagree")
            require(factors[2] == conditional / mixture, "unique ratio orientation")
            require(info_c == 1 and info_r == info_both, "joint factorization")
        for name, ratio in zip(NAMES, factors):
            products[name] *= ratio ** w
            lo, hi = log_grid(ratio)
            sums[name][0] += w * lo
            sums[name][1] += w * hi
    bounds = {}
    for name in NAMES:
        lo, hi = sums[name]
        # An exact unit product gives an exact zero even when local terms cancel.
        bounds[name] = ([0, 0] if products[name] == 1 else
                        [floor(F(lo, n)), ceil(F(hi, n))])
    return n, r, c, t, rt, products, bounds


def summarize(table, weights):
    rows = raw_counts(table, weights)
    n, r, c, t, rt, prods, means = count_factors(rows)
    a, b, l, u = (F(0) for _ in range(4))
    for i, count in r.items():
        p = F(count, n)
        miss = F(sum(target_count for k, target_count in t.items()
                     if (i, k) not in rt), n)
        a += p * miss
        b += miss
        for k, target_count in t.items():
            if (i, k) not in rt:
                continue
            cond = F(rt[i, k], count)
            ratio = F(target_count, n) / cond
            square = cond * (ratio - 1) ** 2 / 2
            l += p * square / max(1, ratio) ** 2
            u += square / (p * min(1, ratio) ** 2)
    s2 = sum(F(x, n) ** 2 for x in c.values())
    s3 = sum(F(x, n) ** 3 for x in c.values())
    lower, upper = a * s2 + l * s3, b * s2 + u * s3
    lo, hi = means["unique_r"]
    require(lower <= F(lo, GRID) <= F(hi, GRID) <= upper, "finite bound")
    require(prods["shared"] == prods["synergy"] == 1 / prods["unique_c"],
            "three shared magnitudes")
    require(prods["information"] == prods["shared"] * prods["unique_r"],
            "two-source information sum")
    if not (a or l):
        require(all(v == 1 for v in prods.values()), "independent case")
    return {
        "table": table, "label_weights": list(weights), "N": n, "occupied": len(rows),
        "regime": ("missing" if a else "full-dependent" if l else "independent"),
        "coefficients": {name: str(v) for name, v in
                         zip(("lower_s2", "lower_s3", "upper_s2", "upper_s3"),
                             (a, l, b, u))},
        "s2": str(s2), "s3": str(s3), "bound": [str(lower), str(upper)],
        "products": {k: str(v) for k, v in prods.items()}, "means": means,
    }


def study():
    tables = [[[a, b], [c, d]] for a, b, c, d in product(range(5), repeat=4)
              if 1 <= a + b + c + d <= 4]
    require(len(tables) == 69, "69 small tables")
    tables.extend(([[9, 1], [1, 9]], [[4, 0, 1], [0, 3, 2]]))
    cases = [summarize(table, weights) for table in tables for weights in WEIGHTS]
    nested = []
    for j in range(5):
        m = 2 ** j
        row = summarize([[1, 0], [0, 1]], [m] + [1] * m)
        n = row["N"]
        require(F(row["products"]["unique_r"]) ==
                (F(3, 2) * (1 + F(1, 2 * m))) ** (n // 2),
                "persistent half label")
        nested.append(row)
    xor = {(i, i ^ k, k): 1 for i in range(2) for k in range(2)}
    n, r, c, t, rc, rt, ct = marginals(xor)
    require(all(n * v == r[i] * c[j] for (i, j), v in rc.items()), "XOR R,C")
    require(all(n * v == c[j] * t[k] for (j, k), v in ct.items()), "XOR C,T")
    require(not is_independent_pair(xor, n, c, rt), "XOR full factorization")
    *_, prods, means = count_factors(xor, require_independence=False)
    require(prods["unique_r"] == F(3, 2) ** n and
            prods["shared"] == F(2, 3) ** n and
            prods["synergy"] == F(4, 3) ** n, "XOR distinct atom factors")
    return {"schema": 1, "dyadic_bits": BITS, "cases": cases, "nested": nested,
            "xor": {"rows": [list(key) + [v] for key, v in sorted(xor.items())],
                    "joint_independence": False, "means": means,
                    "products": {k: str(v) for k, v in prods.items()}}}


def encoded(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode()


def controls(result):
    tagged = []
    for name, table, weights in (
            ("zero total", [[0, 0]], [1]), ("negative count", [[1, -1]], [1]),
            ("boolean count", [[True]], [1]), ("ragged", [[1, 2], [1]], [1]),
            ("empty labels", [[1]], []), ("zero label", [[1]], [0]),
            ("fractional label", [[1]], [F(1, 2)])):
        try:
            summarize(table, weights)
        except ValueError:
            tagged.append(name)
        else:
            raise ValueError("accepted invalid " + name)
    xor = {tuple(row[:3]): row[3] for row in result["xor"]["rows"]}
    try:
        count_factors(xor)
    except ValueError:
        tagged.append("pairwise-only label")
    else:
        raise ValueError("XOR admitted by joint independence check")
    # These exact assertions distinguish wrong formulas on fixed, named data.
    copy = summarize([[1, 0], [0, 1]], [1, 1])
    require(F(copy["products"]["unique_r"]) == F(3, 2) ** 4, "copy check")
    noisy = summarize([[9, 1], [1, 9]], [1, 3])
    swapped = summarize([[9, 1], [1, 9]], [1, 1])
    require(noisy["means"]["unique_r"] != swapped["means"]["unique_r"],
            "unequal and uniform label weights")
    require(noisy["coefficients"]["lower_s2"] == "0" and
            F(noisy["coefficients"]["lower_s3"]) > 0, "common support")
    require(F(copy["coefficients"]["lower_s2"]) > 0, "missing support")
    require(all(row["means"]["unique_r"][0] > 0 for row in result["nested"]),
            "persistent large label")
    return tagged


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--emit", action="store_true", help="write all scientific fields to stdout")
    action.add_argument("--check", metavar="JSON", type=Path,
                        help="compare all reconstructed fields to the given JSON")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    result = study()
    data = encoded(result)
    extra = controls(result) if args.self_test else []
    if args.emit:
        sys.stdout.buffer.write(data)
        return
    receipt = args.check or Path(__file__).with_name("results.json")
    require(receipt.read_bytes() == data, "scientific record differs")
    print(json.dumps({"cases": len(result["cases"]), "nested": len(result["nested"]),
                      "xor_rejected": not result["xor"]["joint_independence"],
                      "refused_controls": extra}, sort_keys=True))


if __name__ == "__main__":
    main()
