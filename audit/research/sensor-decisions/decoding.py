"""Exact finite checks for the two published 102-case contact models.

A report is the integer numerator of the pooled probability with denominator
68. Contacts come first in each tuple. Floating-point logs are for display.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log, prod


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def reports(contacts):
    cases = [(i // 3, i % 3, k < count)
             for i, count in enumerate(contacts) for k in range(17)]
    require(len(cases) == 102 and sum(t for _, _, t in cases) == 45, "prior")
    counts = Counter()
    for x, y, target in cases:
        matched = [t for a, b, t in cases if x == a or y == b]
        require(len(matched) == 68, "match size")
        counts[sum(matched), target] += 1
    return {u: (counts[u, True], counts[u, False]) for u in sorted({u for u, _ in counts})}


def gain_product(table, decode):
    """Exponential of 102 times mean log saving over the prior, as a fraction."""
    result = F(1)
    for u, (hits, zeros) in table.items():
        probability = F(hits, hits + zeros) if decode else F(u, 68)
        result *= (probability / F(45, 102))**hits
        result *= ((1 - probability) / F(57, 102))**zeros
    return result


def error_counts(table, active):
    """A rule reports contact at the report values in active."""
    misses = sum(h for u, (h, _) in table.items() if u not in active)
    alarms = sum(z for u, (_, z) in table.items() if u in active)
    return misses, alarms


def rules(table, ordered):
    labels = sorted(table)
    if ordered:
        return [error_counts(table, labels[k:]) for k in range(len(labels) + 1)]
    return [error_counts(table, {u for u, yes in zip(labels, mask) if yes})
            for mask in product((False, True), repeat=len(labels))]


def cost(errors, miss, alarm):
    return errors[0] * miss + errors[1] * alarm


def verify_intervals(a, b, ordered):
    """Each cost is affine in the false-alarm share. Check every possible crossing."""
    left, right = rules(a, ordered), rules(b, ordered)
    lines = [(m, f - m) for m, f in left + right]
    cuts = {F(0), F(1), F(11, 34), F(8, 17), F(1, 17), F(7, 17), F(16, 17)}
    for (m, slope), (n, other) in product(lines, repeat=2):
        if slope != other:
            x = F(n - m, slope - other)
            if 0 < x < 1:
                cuts.add(x)
    points = sorted(cuts)
    for t in points + [(a + b) / 2 for a, b in zip(points, points[1:])]:
        first = min(cost(pair, 1 - t, t) for pair in left)
        second = min(cost(pair, 1 - t, t) for pair in right)
        if ordered:
            require((first < second) == (F(7, 17) < t < F(16, 17)), ("P cut", t))
            require((second < first) == (F(1, 17) < t < F(7, 17)), ("Q cut", t))
        else:
            require(first <= second, ("simulation", t))
            require((first < second) == (F(11, 34) < t < F(8, 17)), ("lookup", t))
    print("ordered", ordered, "rules", len(left), len(right), "endpoints", len(cuts))


def verify_map(a, b, conversion):
    require(set(conversion) == set(a) and set(conversion.values()) == set(b), "map labels")
    for v in b:
        for index in (0, 1):
            total = sum(row[index] for u, row in a.items() if conversion[u] == v)
            require(total == b[v][index], ("joint count", v, index))


def check():
    first = (9, 8, 1, 16, 1, 10)
    second = (16, 1, 1, 9, 8, 10)
    a, b = reports(first), reports(second)
    require(a == {19: (8, 9), 28: (11, 23), 34: (9, 8), 35: (1, 16), 36: (16, 1)}, a)
    require(b == {26: (1, 16), 27: (16, 1), 28: (19, 32), 43: (9, 8)}, b)
    conversion = {19: 28, 28: 28, 34: 43, 35: 26, 36: 27}
    verify_map(a, b, conversion)
    # A wrong map can have the correct frequencies of all reports.
    try:
        verify_map(a, b, {**conversion, 34: 26, 35: 43})
    except ValueError as exc:
        require(exc.args[0][0] == "joint count", "wrong reason for rejection")
    else:
        raise ValueError("target-blind check accepted a swapped map")

    full = prod((F(s, 17) / F(45, 102))**s * (F(17 - s, 17) / F(57, 102))**(17 - s)
                for s in first)
    require(sorted(first) == sorted(second), "full pair")
    require(gain_product(a, False) < 1 < gain_product(b, False) <
            gain_product(b, True) < gain_product(a, True) < full, "exact gain order")
    for counts, table, best, cuts, direct, errors in (
        (first, a, 72, [114, 120, 107, 118, 89, 135], 120, (19, 25)),
        (second, b, 78, [114, 85, 131, 124, 135], 131, (36, 8)),
    ):
        require(sum(min(3*s, 2*(17-s)) for s in counts) == 56, "full cost")
        require(len(set(counts)) == 5, "distinct pair probabilities")
        for groups, size, costs in (([counts[:3], counts[3:]], 51, [54, 48]),
                                    ([counts[i::3] for i in range(3)], 34, [18, 27, 33])):
            require([min(3*sum(g), 2*(size-sum(g))) for g in groups] == costs,
                    "single-sensor costs")
        # Thousandths of the original units. The added mass comes from zeros.
        changed = tuple(1000*s + 2**i for i, s in enumerate(counts))
        require(all(0 < s < 17000 for s in changed), "interior weights")
        values = [sum(s for j, s in enumerate(changed)
                      if i // 3 == j // 3 or i % 3 == j % 3) for i in range(6)]
        require(len(set(values)) == 6, "exact report distinguishes all pairs")
        rounded = [(u + 500)//1000 for u in values]
        require(rounded == [sum(s for j, s in enumerate(counts)
                                if i // 3 == j // 3 or i % 3 == j % 3)
                            for i in range(6)], "nearest integer restores groups")
        require(error_counts(table, [u for u in table if u >= 34]) == errors, "half")
        raw = error_counts(table, [u for u in table if 5*u >= 2*68])
        require(cost(raw, 3, 2) == direct, "direct use")
        require(min(cost(pair, 3, 2) for pair in rules(table, False)) == best, "lookup")
        require([cost(pair, 3, 2) for pair in rules(table, True)] == cuts, "cuts")
        literal, decoded = [gain_product(table, use) for use in (False, True)]
        print("literal, decoded, calibration cost, lost information (nats)",
              *(log(value)/102 for value in (literal, decoded, decoded/literal, full/decoded)))
        print("lookup cost", best, "increasing cuts", cuts)
    for ordered in (False, True):
        verify_intervals(a, b, ordered)


if __name__ == "__main__":
    check()
