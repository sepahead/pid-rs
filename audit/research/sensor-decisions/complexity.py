"""Finite categorical checks of the degree-weighted signed sum and grouped bounds.

Products are exponentials of N times a mean, where N is total integer weight.
For a positive information product J > 1, comparing ratios of natural logs
with the same denominator log(J) only requires comparing their numerators'
products. All such comparisons below are exact. Printed logarithms are not.
"""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import log, prod
from pathlib import Path
import runpy

events = runpy.run_path(str(Path(__file__).with_name("groups.py")))
require = events["require"]
lattice = events["lattice"]
totals = events["totals"]
counts = events["counts"]
invert = events["invert"]
exponential = events["exponential"]


def parts(table):
    n, labels = totals(table)
    lower = lattice(n)
    positive = {}
    negative = {}
    for family in sorted(lower, key=lambda a: len(lower[a])):
        info = misinfo = F(1)
        for x, freq in table.items():
            pooled = counts(table, x, family)
            info *= F(sum(labels), sum(pooled))**sum(freq)
            for k, count in enumerate(freq):
                if count:
                    misinfo *= F(labels[k], pooled[k])**count
        positive[family] = info / prod(positive[b] for b in lower[family])
        negative[family] = misinfo / prod(negative[b] for b in lower[family])
        require(positive[family] >= 1 and negative[family] >= 1, "component sign")
    signed = {a: positive[a]/negative[a] for a in lower}
    require(signed == invert(table), "separate components")
    return positive, negative, signed


def degree(family):
    return min(g.bit_count() for g in family)


def weighted(values):
    return prod(z**degree(a) for a, z in values.items())


def subfamilies(n, k):
    mask = [m for m in range(1, 2**n) if m.bit_count() == k]
    for r in range(1, len(mask)+1):
        yield from combinations(mask, r)


def without_atoms(table):
    """Inclusion-exclusion of lower sets, using direct unions of matching cases."""
    n, labels = totals(table)
    joint = exponential(table, (2**n-1,), labels)
    total = joint**n
    for k in range(1, n):
        for a in subfamilies(n, k):
            total *= exponential(table, a, labels)**((-1)**len(a))
    return total


def coarse_family(a, blocks):
    represented = {sum(1 << j for j, b in enumerate(blocks) if b & mask) for mask in a}
    return tuple(sorted(s for s in represented
                        if not any(t != s and t & s == t for t in represented)))


def group(table, blocks):
    n, _ = totals(table)
    require(sum(blocks) == 2**n-1 and all(blocks) and
            not any(x & y for x, y in combinations(blocks, 2)), "partition")
    def key(s):
        return tuple(tuple(v for j, v in enumerate(s) if (1 << j) & m) for m in blocks)
    # Consecutive integer codes for equality of vectors. No rounding.
    tuples = [key(s) for s in table]
    axes = [sorted(set(values)) for values in zip(*tuples, strict=True)]
    recoded = {tuple(axis.index(v) for axis, v in zip(axes, key(s), strict=True)): freq
               for s, freq in table.items()}
    require(len(recoded) == len(table), "recoding must be injective")
    return recoded


def limits(blocks, positive, negative):
    def max_degree(a):
        return min(sum(b.bit_count() for j, b in enumerate(blocks) if (1 << j) & g)
                   for g in a)

    lower = upper = F(1)
    for a in positive:
        lo, hi = degree(a), max_degree(a)
        lower *= positive[a]**lo / negative[a]**hi
        upper *= positive[a]**hi / negative[a]**lo
    return lower, upper


def compare(table, blocks, fine, compiled):
    grouped = group(table, blocks)
    coarse = parts(grouped)
    for x, y in zip(fine, coarse, strict=True):
        accumulated = {a: F(1) for a in y}
        for family, value in x.items():
            accumulated[coarse_family(family, blocks)] *= value
        require(accumulated == y, "component aggregation")
    low, high = limits(blocks, *coarse[:2])
    require(low <= weighted(fine[2]) <= high, "group bounds")
    if compiled and len(blocks) > 1:
        events["compare_rust"](grouped, coarse[2], coarse[:2])
    return low, weighted(coarse[2]), high


def partitions(n):
    if n == 1:
        yield (1,)
        return
    bit = 1 << (n-1)
    for rest in partitions(n-1):
        yield rest + (bit,)
        for i, mask in enumerate(rest):
            yield rest[:i] + (mask + bit,) + rest[i+1:]


def hand_table(table):
    """Count the factors in the short calculation for the 14-case example."""
    require(totals(table) == (4, (7, 7)), "upper example size")
    product_from_counts = F(16)
    for k in (1, 2, 3):
        factors = Counter()
        for family in subfamilies(4, k):
            for x, freq in table.items():
                a, b = counts(table, x, family)
                if a != b:
                    require(abs(a-b) == 1, "exactly one pure input")
                    factors[sum(freq), min(a, b)] += (-1)**len(family)
        signed = {key: v for key, v in sorted(factors.items()) if v}
        print("group size", k, "(cell size, balanced pairs) to signed count", signed)
        for (size, m), v in signed.items():
            probability_ratio = F(2*m+2, 2*m+1) if size == 1 else 1 - F(1, (2*m+1)**2)
            product_from_counts *= probability_ratio**v
    require(product_from_counts == F(434109375, 389801984)**2 > 1, "upper product")
    return 16*product_from_counts


def cases():
    lower = {(0, 1): (0, 1), (1, 0): (0, 1), (1, 1): (1, 1)}
    # One case at each corner and six balanced pairs, 14 equally likely cases.
    upper = {(0, 0, 0, 0): (1, 0), (1, 1, 0, 0): (0, 1)}
    for head, tail in product(((0, 1), (1, 0)), ((0, 0), (0, 1), (1, 1))):
        upper[head + tail] = (1, 1)
    # A two-block example without constant inputs for the lower comparison.
    alternative = {(0, 0, 0, 0): (0, 1), (1, 0, 1, 0): (1, 1),
                   (1, 0, 1, 1): (0, 1), (1, 1, 0, 0): (0, 1)}
    # The first bit encodes the class. Group the remaining two constants.
    one = {(0, 0, 0): (1, 0), (1, 0, 0): (0, 1)}
    return (("lower", lower, (3,)), ("upper", upper, (3, 12)),
            ("two-block lower", alternative, (3, 12)), ("copy", one, (1, 6)))


def check(compiled):
    comparisons = 0
    for name, table, selected in cases():
        n, labels = totals(table)
        fine = parts(table)
        joint = prod(fine[2].values())
        result = weighted(fine[2])
        require(joint > 1 and result == without_atoms(table), "weighted products")
        if compiled:
            events["compare_rust"](table, fine[2], fine[:2])
        bounds = {b: compare(table, b, fine, compiled and b == selected)
                  for b in partitions(n)}
        require(len(bounds) == {2: 2, 3: 5, 4: 15}[n], "partition count")
        comparisons += len(bounds)
        low, coarse, high = bounds[selected]
        if name == "lower":
            require(joint == F(64, 27) and fine[2][3,] == F(243, 256), "lower products")
            require(result == F(9, 4) < coarse == joint, "lower violation")
        elif name == "upper":
            require(result == hand_table(table) and joint == 4, "upper comparison")
            require(result > coarse**2 and coarse == joint, "upper violation")
        elif name == "two-block lower":
            require(joint == F(3125, 1024) and result == F(375, 128) < coarse == joint,
                    "lower violation for two blocks")
        elif name == "copy":
            require(low == high == result == coarse == joint, "exact grouped bound")
        print(name, sum(labels), "fine, grouped, corrected lower and upper",
              *(log(z)/log(joint) for z in (result, coarse, low, high)))
    require(comparisons == 37, "partition census")
    print("partitions", comparisons, "compiled comparisons", 7 if compiled else 0)
    # Mixing a small positive mass into every cell can preserve a strict failure.
    positive = {s: tuple(1 + 64*v for v in cases()[0][1].get(s, (0, 0)))
                for s in product((0, 1), repeat=2)}
    weights = invert(positive)
    require(1 < weighted(weights) < prod(weights.values()), "positive support")
    print("positive support lower example", log(weighted(weights))/log(prod(weights.values())))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--compiled", action="store_true", help="also check stable pid_core_rs")
    check(parser.parse_args().compiled)
