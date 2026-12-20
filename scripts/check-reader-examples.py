"""Recount the worked decisions directly from labelled cases. No PID implementation."""
from collections import Counter, defaultdict
import csv
from decimal import Decimal
from fractions import Fraction
import hashlib
from io import TextIOWrapper
from itertools import product
from math import fsum, log
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
STUDIES = ROOT / "audit/research"


def require(truth, message):
    if not truth:
        raise ValueError(message)


def examples(sizes, contacts):
    """Expand a cell table with two touch states in row order."""
    width = len(sizes) // 2
    require(len(sizes) == 2 * width, "odd number of cells")
    rows = []
    for cell, (n, hits) in enumerate(zip(sizes, contacts, strict=True)):
        require(0 <= hits <= n and n > 0, "cell domain")
        rows.extend((*divmod(cell, width), int(k < hits)) for k in range(n))
    pairs = [row[:2] for row in rows]
    outcomes = [row[2] for row in rows]
    reports = []
    for a, b in pairs:
        matches = [target for x, y, target in rows if x == a or y == b]
        reports.append(Fraction(sum(matches), len(matches)))
    return pairs, outcomes, reports


def outcomes_for_cost(readings, target, miss, alarm):
    groups = sorted(set(readings))
    actions = []
    for choices in product((False, True), repeat=len(groups)):
        lookup = dict(zip(groups, choices, strict=True))
        errors = Counter((lookup[r], y) for r, y in zip(readings, target, strict=True))
        cost = miss * errors[False, 1] + alarm * errors[True, 0]
        actions.append((cost, choices))
    return actions


def minimum(readings, target, miss, alarm):
    return min(outcomes_for_cost(readings, target, miss, alarm))[0]


def large(hits):
    pairs, labels, q = examples([17] * 6, hits)
    require(len(q) == 102 and sum(labels) == 45, "large model")
    x, y = zip(*pairs)
    costs = [minimum(z, labels, 3, 2) for z in ([0] * len(q), x, y, pairs)]
    loss = outcomes_for_cost(q, labels, 3, 2)
    calibrated = {}
    for value in set(q):
        counts = [t for t, r in zip(labels, q, strict=True) if r == value]
        calibrated[value] = Fraction(sum(counts), len(counts))
    costs.append(next(c for c, actions in loss if actions ==
                      tuple(v >= Fraction(2, 5) for v in sorted(set(q)))))
    costs.append(min(c for c, a in loss if list(a) == sorted(a)))
    costs.append(min(loss)[0])

    def gain(predicted):
        prior = Fraction(sum(labels), len(q))
        return fsum(log(p / prior if t else (1 - p) / (1 - prior))
                    for p, t in zip(predicted, labels, strict=True)) / len(q)

    literal, refit = gain(q), gain(calibrated[v] for v in q)
    return costs, (literal, refit, refit - literal)


def small():
    pairs = []
    for hits in ((2, 0, 0, 3, 0, 2, 4, 1), (2, 2, 0, 1, 0, 0, 4, 3)):
        raw, y, report = examples((2, 2, 2, 4, 2, 2, 6, 4), hits)
        pairs.append(tuple(minimum(z, y, miss, alarm) for miss, alarm in ((1, 4), (3, 2))
                           for z in (raw, report)))
    require(pairs == [(8, 10, 9, 9), (8, 8, 9, 9)], "small model")


def room():
    path = STUDIES / "recorded-light-and-motion/data/uci864-original.zip"
    require(hashlib.sha256(path.read_bytes()).hexdigest() ==
            "a0db79ee96ea297c22458ac77a28fba20d41246e75d24b2655ca3ab624cc08fd", "archive")
    train, later = [], []
    with zipfile.ZipFile(path) as archive, archive.open("Occupancy_Estimation.csv") as data:
        for record in csv.DictReader(TextIOWrapper(data, encoding="utf-8")):
            key = (int(Decimal(record["S1_Light"]) > 0),
                   int(record["S6_PIR"]), int(record["S7_PIR"]))
            label = int(record["Room_Occupancy_Count"])
            require(set(key) <= {0, 1} and 0 <= label < 4, "room domain")
            block = train if record["Date"] in ("2017/12/22", "2017/12/23") else later
            block.append((key, label))
    require(len(train) == 4241 and len(later) == 5888 and
            {y for _, y in later} == {0, 2, 3}, "room split")
    correct, losses = [], []
    for size in (1, 3):
        scores = defaultdict(lambda: [1, 1, 1, 1])
        for key, label in train:
            scores[key[:size]][label] += 2
        # The factor of two preserves half-counts and exact ties.
        hits = 0
        terms = []
        for key, label in later:
            row = scores[key[:size]]
            hits += row.index(max(row)) == label
            terms.append(log(sum(row) / row[label]))
        losses.append(fsum(terms) / len(later))
        correct.append(hits)
    return (f"Light alone gets {correct[0]:,} right. Light and two motion bits get "
            f"{correct[1]:,} right. Mean log loss falls by {losses[0] - losses[1]:.6f} nats per row.")


def recodings():
    with (STUDIES / "source-coupling-compression/summary.csv").open(newline="") as stream:
        counts = Counter((Decimal(r["D_nats"]) > 0,
                          Decimal(r["component_range_upper_nats"]) < Decimal(r["coupling_upper_nats"]))
                         for r in csv.DictReader(stream))
    require(counts == {(True, True): 21, (False, True): 4, (False, False): 5}, "recodings")


def validate(text, room_report):
    first, second = (9, 8, 1, 16, 1, 10), (16, 1, 1, 9, 8, 10)
    for hits in (first, second):
        require(text.count("`" + ", ".join(map(str, hits)) + "`") == 1, "contacts")
    (p, a), (q, b) = large(first), large(second)
    rows = [line.replace("**", "").strip("|").split("|") for line in text.splitlines()
            if line.startswith("| ")]
    names = ("Always report contact", "Best action for each touch value",
             "Best action at each current level", "Best action for each pair",
             "Act as if it were the true probability. Report contact at or above 2/5",
             "Choose the best single increasing threshold", "Choose the best action for each distinct number",
             "Use the stored probability", "Use the contact rate for each number",
             "Loss due to the discrepancy between these two probabilities")
    results = list(zip(p, q, strict=True)) + list(zip(a, b, strict=True))
    for i, (name, values) in enumerate(zip(names, results, strict=True)):
        pairs = [[v.strip() for v in row[-2:]] for row in rows
                 if len(row) == (4 if i < 7 else 3) and row[-3].strip() == name]
        printed = [str(n) if i < 7 else format(n, "+.6f" if i == 7 else ".6f").replace("-", "−")
                   for n in values]
        require(pairs == [printed], "table " + name)
    for phrase in ("three units for missing contact, two for a false alarm",
                   "one unit for a miss and four for a false alarm",
                   "The full pair costs 8 in each model. The best lookup costs 10 in A and 8 in B.",
                   "the pair and the lookup each cost 9 in both models."):
        require(text.count(phrase) == 1, "loss schedule")
    require(room_report in text and "No later row has exactly one occupant." in text, "room report")
    require("all 21 distributions with a nonzero change and on four of the other nine" in text,
            "recoding comparison")


def main():
    if len(sys.argv) != 1:
        raise SystemExit("no arguments expected")
    text = (ROOT / "README.md").read_text()
    report = room()
    small()
    recodings()
    validate(text, report)
    mutations = (
        ("9, 8, 1, 16", "8, 9, 1, 16", "contacts"),
        ("120 | 131", "131 | 120", "table Act"),
        ("−0.000650", "+0.000650", "table Use"),
        ("10 in A and 8", "8 in A and 8", "loss schedule"),
        ("four for a false alarm", "two for a false alarm", "loss schedule"),
        ("5,738 right", "5,737 right", "room report"),
        ("one occupant.", "two occupants.", "room report"),
        ("four of the other nine", "none of the other nine", "recoding comparison"),
    )
    rejected = 0
    for before, after, reason in mutations:
        require(before in text, "inactive reader example control")
        try:
            validate(text.replace(before, after), report)
        except ValueError as exc:
            if not str(exc).startswith(reason):
                raise
            rejected += 1
        else:
            raise RuntimeError("accepted change " + before)
    require(rejected == 8, "adverse roster")
    print("Two 102-case and two 24-case models, 10129 room rows and 30 recodings checked")
    print(report, rejected, "wrong readings rejected")


if __name__ == "__main__":
    main()
