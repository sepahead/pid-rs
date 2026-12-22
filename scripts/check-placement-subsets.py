#!/usr/bin/env python3
"""Check finite examples in the placement guide. Only the displayed decimals use logs."""

import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
from itertools import combinations, permutations, product
import json
from math import log
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md"
FIXTURE = "82a837415b56c3646386a5c3e6fe28a492906c164edc461249bab7844aa4ebda"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def bits(width):
    return product((0, 1), repeat=width)


def subsets(width):
    return [s for n in range(width + 1) for s in combinations(range(width), n)]


def score(rows, selected):
    """Return exp(N I), false alarms and misses. Zero wins a tied vote."""
    totals = Counter(y for _, y in rows)
    table = Counter((tuple(x[i] for i in selected), y) for x, y in rows)
    ratio, false, missed = Q(1), 0, 0
    for value in {x for x, _ in table}:
        zero, one = (table[value, y] for y in (0, 1))
        if one > zero:
            false += zero
        else:
            missed += one
        for y, count in enumerate((zero, one)):
            if count:
                ratio *= Q(count * len(rows), (zero + one) * totals[y]) ** count
    return ratio, false, missed


def greedy(values, width, budget):
    paths = {()}
    for step in range(budget):
        following = set()
        for path in paths:
            scores = {i: values[tuple(sorted(path + (i,)))][0]
                      for i in range(width) if i not in path}
            best = max(scores.values())
            following.update(path + (i,) for i, value in scores.items() if value == best)
        require(following and all(len(p) == step + 1 for p in following), "empty search")
        paths = following
    return paths


def independent(rows, indices):
    """Test full conditional factorization on binary variables, including absent cells."""
    for y in (0, 1):
        inputs = [x for x, target in rows if target == y]
        require(inputs, "missing target")
        for values in bits(len(indices)):
            pairs = list(zip(indices, values, strict=True))
            joint = sum(all(x[i] == v for i, v in pairs) for x in inputs)
            rhs = 1
            for i, v in pairs:
                rhs *= sum(x[i] == v for x in inputs)
            if joint * len(inputs)**(len(indices) - 1) != rhs:
                return False
    return True


def parity_rows():
    return [(x + (y ^ (trial < 3),), y)
            for x in bits(3) for y in (sum(x) % 2,) for trial in range(8)]


def parity(rows):
    require(len(rows) == 64 and Counter(x[:3] for x, _ in rows) ==
            Counter({x: 8 for x in bits(3)}), "wrong parity counts")
    require(all(sum(x[:3]) % 2 == y for x, y in rows), "wrong parity target")
    require(Counter(x[:3] for x, y in rows if x[3] != y) ==
            Counter({x: 3 for x in bits(3)}), "wrong flip counts")
    pairs = [independent(rows, ij) for ij in combinations(range(4), 2)]
    require(pairs == [True] * 6 and not independent(rows, (0, 1, 2, 3)),
            "pairwise and mutual independence")
    values = {s: score(rows, s) for s in subsets(4)}
    low = Q(5, 4)**40 * Q(3, 4)**24
    require(1 < low and low**20 < 2**64, "greedy ratio")
    expected = Counter({(2**64, 0, 0): 2, (low, 12, 12): 7, (1, 0, 32): 7})
    require(Counter(values.values()) == expected, "subset results")
    for s, value in values.items():
        goal = (2**64, 0, 0) if s[:3] == (0, 1, 2) else (
            (low, 12, 12) if 3 in s else (1, 0, 32))
        require(value == goal, "subset identity")
    paths = greedy(values, 4, 3)
    require(paths == {(3,) + p for p in permutations(range(3), 2)}, "greedy ties")
    return log(low) / 64


def xor():
    rows = [(x, x[0] ^ x[1]) for x in bits(2)]
    values = {s: score(rows, s) for s in subsets(2)}
    require([values[s][0] for s in subsets(2)] == [1, 1, 1, 16], "XOR gains")
    require(greedy(values, 2, 2) == {(0, 1), (1, 0)}, "XOR still optimal")
    # Randomly recording one sensor cannot identify the pair.
    null = [(x, y) for x in bits(2) for y in (0, 1)]
    for i in (0, 1):
        require(Counter((x[i], y) for x, y in rows * 2) ==
                Counter((x[i], y) for x, y in null), "single-sensor match")
    require(score(null, (0, 1))[0] == 1, "joint independence")
    noise = [((z, z), y) for z, y in bits(2)]
    require(not independent(noise, (0, 1)) and
            [score(noise, s)[0] for s in subsets(2)] == [1] * 4, "flat submodular example")


def acquisition():
    rows = [((int(i == 0), y if i == 0 else 0), y) for y in (0, 1) for i in range(4)]
    gains = []
    for h in (0, 1):
        group = [(x, y) for x, y in rows if x[0] == h]
        # Gains in products for the whole population. A purchase costs ln(2)/2 per row.
        gains.append(score(group, (1,))[0] / (2 ** (len(group) // 2)))
    require(gains == [Q(1, 8), 2] and gains[0] * gains[1] == Q(1, 4),
            "conditional purchase")
    require(score(rows, (0, 1))[0] / score(rows, (0,))[0] == 4, "average before cost")


def overlap():
    # The target is a pair. Count the MGW matching union once at every supported query.
    for copy in (False, True):
        table = [(pair[0], pair if copy else 0, pair) for pair in bits(2)]
        for a, b, t in table:
            pooled = [y for u, v, y in table if u == a or v == b]
            shared = Q(pooled.count(t) * 4, len(pooled))
            exact = [y for u, v, y in table if u == a and v == b]
            added = Q(exact.count(t) * 2, len(exact))
            require((shared, added) == ((2, 2) if copy else (1, 1)), "shared and added")


def fixture(path):
    require(path.is_file() and not path.is_symlink(), "expected direct fixture file")
    raw = path.read_bytes()
    require(len(raw) == 64218 and hashlib.sha256(raw).hexdigest() == FIXTURE, "fixture identity")

    def unique(pairs):
        require(len(dict(pairs)) == len(pairs), "duplicate fixture key")
        return dict(pairs)

    rows = json.loads(raw, object_pairs_hook=unique)["rows"]
    result = []
    for index, row in enumerate(rows):
        xyz = row["truth_enu_m"]
        bits3 = row["sources"]
        targets = (row["horizontal_incursion"], row["volumetric_incursion"])
        ids = row["cell_index"], row["replicate_index"]
        require(type(bits3) is list and len(bits3) == 3 and
                all(type(v) is int and v in (0, 1) for v in (*bits3, *targets)) and
                all(type(v) is int for v in ids) and ids == divmod(index, 8), "typed fixture")
        require(type(xyz) is list and len(xyz) == 3 and
                all(type(v) is float for v in xyz), "truth shape")
        east, north, up = xyz
        horizontal = int(east <= 50 and north <= 1)
        require(targets == (horizontal, int(horizontal == 1 and up <= 1)), "truth thresholds")
        result.append((*bits3, *targets))
    require(len(result) == 64, "fixture length")
    return result


def read_printed_table(text):
    start = text.index("Every source cell appears eight times:")
    end = text.index("The producer reports", start)
    lines = [line for line in text[start:end].splitlines() if line.startswith("|")]
    require(len(lines) == 10 and lines[0] == "| `V` | `R` | `A` | `T_H` | `T_V` | Repetitions |",
            "source and target order")
    rows = []
    for line in lines[2:]:
        require(re.fullmatch(r"\|(?: [01] \|){5} 8 \|", line), "table field")
        rows.extend([tuple(map(int, line.split("|")[1:6]))] * 8)
    return rows


def compare_targets(rows):
    require(len(rows) == 64 and [r[:3] for r in rows] ==
            [x for x in bits(3) for _ in range(8)], "fixture cells")
    require(all((h, z) == (v * r, v * r * a) for v, r, a, h, z in rows), "fixture labels")
    observations = []
    for k in (3, 4):
        law = [(r[:3], r[k]) for r in rows]
        pair = score(law, (0, 1))[0]
        triple = score(law, (0, 1, 2))[0]
        p = Q(1, 4 if k == 3 else 8)
        m = int(64 * p)
        require(triple == p**(-m) * (1 - p)**(m - 64), "entropy of fixed target")
        require(triple / pair == (1 if k == 3 else 2**16), "acoustic increment")
        if k == 3:
            radar = score(law, (1,))[0]
            given_visual = pair / score(law, (0,))[0]
            require(not independent(law, (0, 1)) and radar < given_visual == 2**32,
                    "horizontal increasing returns")
            require(f"{log(radar) / 64:.6f}" == "0.215762", "radar display")
        observations.append((log(pair) / 64, log(triple) / 64))
    return observations


def claims(text):
    for statement in (
        "A random choice of one device per trial or a crossover study at different times can miss the dependence.",
        "same single-device tables with their exclusive OR as target as with an independent fair target.",
        "Measure jointly or justify the joint law",
        "Single readings need not identify the joint law | Measure sets together or justify the model",
        "Adding the acoustic bit leaves horizontal information unchanged.",
        r"the acoustic gain is $(\ln 2)/4$ nats",
        r"$0.562335145-(\ln 2)/2\simeq0.215762$ nats",
        "Greedy still obtains both bits with budget two.",
        r"independent flip of probability $3/8$",
        "Pairwise conditional independence holds, but mutual conditional independence fails",
        r"g=\tfrac58\ln(5/4)+\tfrac38\ln(3/4)<\tfrac1{20}\ln 2.",
        r"$((5/4)^5(3/4)^3)^{20}<2^8$",
        "All six greedy orders", "12 false alarms and 12 misses in 64 cases",
        r"At cost $(\ln2)/2$ nats, always buying loses $(\ln2)/4$.",
        r"Buying only at $H=1$ gains $(\ln2)/8$",
        r"Categorical MGW redundancy also rises from zero to $\ln 2$.",
    ):
        require(" ".join(text.split()).count(statement) == 1, f"source statement: {statement}")


def rejects(reason, function, *args):
    try:
        function(*args)
    except ValueError as error:
        if str(error) == reason:
            return 1
        raise
    raise ValueError(f"accepted error: {reason}")


def test(source, table):
    checked = 0
    for old, new in (("Measure jointly or justify the joint law",
                      "Declare the coupling or collect a crossover design"),
                     ("Measure sets together or justify the model",
                      "Require crossover data or a validated counterfactual model"),
                     ("can miss the dependence", "captures all dependence"),
                     ("same single-device tables", "different single-device tables"),
                     ("3/8", "1/8"), ("12 misses", "11 misses"),
                     ("All six greedy", "All three greedy"), ("0.215762", "0.215761"),
                     ("buying loses", "buying gains"), ("mutual conditional independence fails",
                                                       "mutual conditional independence holds"),
                     (r"(\ln 2)/4", r"(\ln 2)/2"), (r"\tfrac1{20}", r"\tfrac1{21}")):
        aligned = " ".join(source.split())
        altered = aligned.replace(old, new)
        require(altered != aligned, "inactive statement control")
        try:
            claims(altered)
        except ValueError as error:
            require(str(error).startswith("source statement: ") and old in str(error),
                    "wrong statement failure")
            checked += 1
        else:
            raise ValueError(f"missed altered statement: {old}")
    checked += rejects("table field", read_printed_table,
                       source.replace("| 0 | 0 | 0 | 0 | 0 | 8 |", "| 0 | 0 | 0 | 0 | 0 | 9 |"))
    checked += rejects("source and target order", read_printed_table,
                       source.replace("| `T_H` | `T_V` |", "| `T_V` | `T_H` |"))
    checked += rejects("fixture labels", compare_targets, [(0, 0, 0, 1, 0)] + table[1:])
    checked += rejects("fixture cells", compare_targets, table[::-1])
    rows = parity_rows()
    checked += rejects("wrong parity counts", parity, rows[:-1])
    checked += rejects("wrong parity target", parity, [(rows[0][0], 1)] + rows[1:])
    checked += rejects("wrong flip counts", parity, rows[1:] + [rows[3]])
    require(checked == 19, "incomplete negative controls")
    print(f"Rejected {checked} changes to counts, readings, conclusions and targets.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, help="CREBAIN or Galadriel JSON at the cited revision")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    source = GUIDE.read_text(encoding="utf-8")
    table = read_printed_table(source)
    claims(source)
    results = compare_targets(table)
    print("Guide table, nats (visual and radar, then all three) for horizontal and volumetric:", results)
    if args.fixture is not None:
        require(fixture(args.fixture) == table, "table differs from pinned raw observations")
        print("Matched 64 pinned rows including both targets and truth thresholds.")
    xor()
    gain = parity(parity_rows())
    acquisition()
    overlap()
    print(f"XOR, 16 subsets, six greedy orders ({gain:.9f} nats), purchase and MGW examples passed.")
    if args.self_test:
        test(source, table)


if __name__ == "__main__":
    main()
