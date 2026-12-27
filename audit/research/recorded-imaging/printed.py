"""Reconstruct the eight printed rows and the distinction between all and exclusive wins."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PINS = {
    "face-task": "a092d55f9756134e4a24518f3a5e91c762e956a311878389c6f4b3e50f3dd459",
    "zebrafish": "990c423e689bcf8d18e891f45f3e34bc95f60615c666da0e08a88f7016271a0b",
}
LABELS = ["EEG and MEG, all", "Initial only", "Earlier, all", "Earlier, initial",
          "MRI, all", "Initial only", "Earlier, all", "Earlier, initial"]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def distinct(entries):
    require(len(dict(entries)) == len(entries), "duplicate case")
    return dict(entries)


def read(name):
    raw = (HERE / name / "counts.json").read_bytes()
    require(sha256(raw).hexdigest() == PINS[name], "frequency input")
    return json.loads(raw, object_pairs_hook=distinct)


def scores(case):
    train, test = case["train"], case["test"]
    for row in (train, test):
        require(len(row) == 8 and all(type(n) is int and n >= 0 for n in row)
                and sum(row) > 0, "counts")
    probabilities = []
    products = [Fraction(1) for _ in range(4)]
    for i in range(4):
        # The low bit is the second input. The high bit is the first.
        # Toggling both bits gives the only pair that matches neither.
        groups = ((i, i ^ 1), (i, i ^ 2), (i,), (i, i ^ 1, i ^ 2))
        for j, group in enumerate(groups):
            zero, one = (1 + sum(train[2 * k + t] for k in group) for t in (0, 1))
            p = Fraction(one, zero + one)
            products[j] *= (1 - p) ** test[2 * i] * p ** test[2 * i + 1]
            if j == 3:
                probabilities.append(p)
    loss = [(Decimal(p.denominator).ln() - Decimal(p.numerator).ln()) / sum(test)
            for p in products]
    return products, loss, len(set(probabilities))


def face_rows(data, alternate=False):
    require(set(data) == {s + str(i) + t + m for s in "ef" for i in range(1, 6)
                          for t in "rp" for m in "ai"}, "human cases")
    printed, winners = [], {}
    for kind in ("e",) if alternate else ("e", "f"):
        for part in ("ra", "ri", "pa", "pi"):
            total = [Decimal(0)] * 4
            won = []
            for person in "12345":
                key = kind + person + part
                case = data[key]
                values, loss, _ = scores(case["alternative"] if alternate else case)
                if values[2] > max(values[0], values[1]):
                    won.append(key)
                total = [a + b for a, b in zip(total, loss, strict=True)]
            winners[kind + part] = won
            cells = [LABELS[len(printed)], *(f"{x / 5:.5f}" for x in total), str(len(won))]
            printed.append("| " + " | ".join(cells) + " |")
    return printed, winners


def fish(data):
    require(set(data) == {f"z{i}{j}" for i in "01245678" for j in range(8)}, "fish cases")
    counts = Counter()
    for case in data.values():
        values, _, size = scores(case)
        pair, either = values[2] > values[0], values[3] > values[0]
        counts[pair, either] += 1
        if pair and not either:
            require(size == 4, "lost input")
    return counts


def check(text, printed, counts):
    require(len(printed) == 8 and text.count("\n".join(printed)) == 1, "human rows")
    require(sum(counts.values()) == 64, "fish total")
    only = counts[True, False]
    both = counts[True, True]
    first = f"the pair beat the recent reading in {only + both} of 64 comparisons."
    second = f"In {only} of those {only + both}, the pooled forecast failed to beat the recent reading."
    require(text.count(first + " " + second) == 1, "fish comparison")


def refuse(message, function, *args):
    try:
        function(*args)
    except ValueError as exc:
        require(str(exc) == message, str(exc))
    else:
        raise ValueError("missed " + message)


def main():
    humans, animals = read("face-task"), read("zebrafish")
    rows, winners = face_rows(humans)
    timing, new_wins = face_rows(humans, True)
    counts = fish(animals)
    print("\n".join(rows))
    print("Human wins", winners)
    print("Alternative timing", new_wins)
    print("Pair and either compared with first", sorted(counts.items()))
    require(winners["fpi"] == ["f2pi"], "earlier MRI wins")
    require(len(new_wins["epi"]) == 2 and timing[0].split("|")[4].strip() == "0.62171"
            and all(len(new_wins[k]) == len(winners[k]) for k in ("era", "eri")), "timing")
    require(counts == {(True, False): 32, (True, True): 10,
                       (False, True): 8, (False, False): 14}, "paired fish outcomes")
    text = (HERE.parents[2] / "audit/formal/latex/mathematical-results-guide-current/print.md.in").read_text()
    check(text, rows, counts)
    refuse("human cases", face_rows, {k: v for k, v in humans.items() if k != "f2pi"})
    refuse("fish cases", fish, {k: v for k, v in animals.items() if k != "z00"})
    refuse("duplicate case", distinct, [("z00", 0), ("z00", 1)])
    refuse("counts", scores, dict(train=[True] * 8, test=[1] * 8))
    refuse("human rows", check, text.replace(rows[-1], rows[-1][:-3] + "0 |"), rows, counts)
    refuse("human rows", check, text.replace("0.64918", "0.64917"), rows, counts)
    refuse("fish comparison", check, text.replace("32 of those 42", "31 of those 42"), rows, counts)
    print("Eight rows, two timings, 64 fish comparisons and seven refusals.")


if __name__ == "__main__":
    with localcontext() as context:
        context.prec = 60
        main()
