"""Recount finite matching events and check all categorical source groups.

Each table maps an input tuple to a pair of target counts (zeros, ones).
For each source group the j-th bit indicates inclusion of the j-th input,
numbering from zero. The optional compiled comparison needs the stable wheel.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache, reduce
from itertools import combinations, product
from math import comb, fsum, isclose, log, prod
from operator import or_


def require(value, reason):
    if not value:
        raise ArithmeticError(reason)


def below(a, b):
    """The redundancy order. Every member of b contains some member of a."""
    return all(any(x & y == x for x in a) for y in b)


@lru_cache(maxsize=4)
def lattice(n):
    def extend(prefix, allowed):
        if prefix:
            yield prefix
        for i, mask in enumerate(allowed):
            yield from extend(prefix + (mask,), tuple(
                g for g in allowed[i+1:] if mask & g not in (mask, g)))
    require(1 <= n <= 4, "reference supports one through four sources")
    rules = tuple(extend((), tuple(range(1, 2**n))))
    require(len(set(rules)) == len(rules) == (1, 4, 18, 166)[n-1], "family count")
    return {a: tuple(b for b in rules if b != a and below(b, a)) for a in rules}


def coefficient(n, family):
    whole = 2**n - 1
    covers = sum((-1)**(r+1) for r in range(1, len(family)+1)
                 for subset in combinations(family, r) if reduce(or_, subset) == whole)
    differences = sum((-1)**(n-mask.bit_count()) for mask in range(2**n)
                      if any(mask & g == g for g in family))
    require(covers == differences, "coefficient")
    if set(family) == {m for m in range(1, 2**n) if m.bit_count() == family[0].bit_count()}:
        k = family[0].bit_count()
        require(covers == (-1)**(n-k)*comb(n-1, k-1), "threshold")
    return covers


def match(x, y, family):
    return any(all(a == b for j, (a, b) in enumerate(zip(x, y, strict=True))
                   if g & (1 << j)) for g in family)


def counts(table, x, family):
    selected = [freq for y, freq in table.items() if match(x, y, family)]
    return tuple(map(sum, zip(*selected, strict=True)))


def totals(table):
    require(bool(table), "empty table")
    length = len(next(iter(table)))
    require(all(len(s) == length and len(freq) == 2 and sum(freq) > 0 and
                all(type(c) is int and c >= 0 for c in freq) for s, freq in table.items()),
            "input counts")
    labels = tuple(map(sum, zip(*table.values(), strict=True)))
    require(min(labels) > 0, "tests require both target labels")
    return length, labels


def exponential(table, family, labels):
    """Return exp(N R) for natural-log cumulative score R and total count N."""
    result = F(1)
    for x, freq in table.items():
        union = counts(table, x, family)
        for k, multiplicity in enumerate(freq):
            if multiplicity:
                result *= F(union[k]*sum(labels), sum(union)*labels[k])**multiplicity
    return result


def invert(table):
    n, labels = totals(table)
    lower = lattice(n)
    atoms = {}
    for family in sorted(lower, key=lambda a: len(lower[a])):
        atoms[family] = (exponential(table, family, labels) /
                         prod(atoms[b] for b in lower[family]))
    require(prod(atoms.values()) == exponential(table, (2**n-1,), labels), "joint total")
    return atoms


def compare_rust(table, expected, components=None):
    """Check all atoms in nats. Sum over the order to retest cumulative values."""
    import numpy as np
    import pid_core_rs as pid

    n, labels = totals(table)
    rows = [s + (t,) for s, freq in table.items() for t in (0, 1) for _ in range(freq[t])]
    x = np.array(rows, dtype=np.int64)
    data = pid.compute_categorical_sxpid([x[:, i:i+1].copy() for i in range(n)], x[:, -1:].copy())
    values = {e.antichain.sets: e.atom.net_nats for e in data.entries}
    require(len(data.entries) == len(values) and values.keys() == expected.keys(), "Rust nodes")
    if components is not None:
        positive, negative = components
        for e in data.entries:
            for number, products in [(e.atom.informative_nats, positive),
                                     (e.atom.misinformative_nats, negative)]:
                reference = log(products[e.antichain.sets])/len(rows)
                require(isclose(number, reference, rel_tol=0, abs_tol=1e-13),
                        ("Rust component", number, reference))
    for a, smaller in lattice(n).items():
        recon = fsum([values[a]] + [values[b] for b in smaller])
        for number, fraction in [(values[a], expected[a]),
                                 (recon, exponential(table, a, labels))]:
            target = log(fraction) / len(rows)
            require(isclose(number, target, rel_tol=0, abs_tol=1e-13),
                    ("Rust", a, number, target))


def cube(n, group=None, origin=1, outside=1):
    """Even parity has target 1. Add equal numbers of both targets at a cell."""
    out = {}
    zero = (0,)*n
    for s in product((0, 1), repeat=n):
        w = origin if s == zero else outside if group and not match(zero, s, group) else 1
        require(w > 0 and w % 2, "odd weight required")
        out[s] = (w//2 + sum(s)%2, w//2 + 1 - sum(s)%2)
    return out


def challenge(table):
    n, labels = totals(table)
    require(labels[0] == labels[1], "balanced prior")
    for i in range(n):
        projected = Counter()
        for x, (a, b) in table.items():
            projected[x[:i] + x[i+1:]] += b-a
        require(not any(projected.values()), "deletion failed")
    census = Counter()
    for family in lattice(n):
        k = coefficient(n, family)
        census[k] += 1
        for x, (a, b) in table.items():
            c, d = counts(table, x, family)
            require(d-c == k*(b-a), "pooled deviation")
            if k <= 2:
                score = F(2*c, c+d)**a * F(2*d, c+d)**b
                # This check requires a balanced prior. A cell with equal
                # label counts reports that prior even when k is nonzero.
                expected = 0 if a == b else (k > 0)-(k < 0)
                require((score > 1)-(score < 1) == expected, "conditional sign")
    return dict(sorted(census.items()))


def cost(table, group, miss, alarm):
    lost = false = 0
    for x, (a, b) in table.items():
        c, d = counts(table, x, group)
        if miss*d >= alarm*c:
            false += a
        else:
            lost += b
    return lost, false, miss*lost + alarm*false


def equality_cases():
    flat = {x: (1, 1) for x in product(range(2), repeat=2)}
    mixed = {(0, 0): (2, 1), (0, 1): (1, 2), (1, 0): (1, 2), (1, 1): (2, 1), (2, 0): (1, 1)}
    for rows in (flat, mixed, {(-7 + 4*i, 9-j): pair for (i,j),pair in mixed.items()},
                 {x: (2*a, 2*b) for x, (a,b) in mixed.items()}, {(0,): (1, 1)}):
        expect = {1: 1} if len(rows) == 1 else {-1: 1, 0: 2, 1: 1}
        require(challenge(rows) == expect, "equality census")
    for data, reason in (({}, "empty table"),
                         ({(0, 0): (1, 0), (1, 1): (0, 1)}, "deletion failed"),
                         ({(0, 0): (2, 1)}, "balanced prior")):
        try:
            challenge(data)
        except ArithmeticError as exc:
            require(str(exc) == reason, "unexpected rejection")
        else:
            raise ArithmeticError("invalid input accepted")


def check(compiled):
    equality_cases()
    for n in (2, 3, 4):
        parity = cube(n)
        histogram = challenge(parity)
        print(n, "inputs, coefficient frequencies", histogram)
        if compiled:
            compare_rust(parity, invert(parity))
    require(histogram == {-3: 1, -2: 10, -1: 38, 0: 68, 1: 38, 2: 10, 3: 1}, "census")
    require(coefficient(4, (3, 6, 12)) == 0, "neighbouring pairs")
    zero = (0,)*4
    for k, probability in enumerate((F(7, 15), F(7, 11), F(1, 5), F(1)), 1):
        votes = tuple(i for i in range(1, 16) if i.bit_count() == k)
        a, b = counts(parity, zero, votes)
        require(F(b, a+b) == probability, "parity majority")
    group = (1, 6, 10, 12)
    two = cube(4, group, origin=13, outside=15)
    require(coefficient(4, group) == 2 and challenge(two) == histogram, "two")
    require(two[zero] == (6, 7) and counts(two, zero, group) == (11, 13), "prior switch")
    require(cost(two, group, 23, 27) == (35, 6, 967), "literal cost")
    require(totals(two)[1] == (42, 42) and 42*23 == 966, "prior cost")
    if compiled:
        compare_rust(two, invert(two))
    group = (3, 5, 6, 9, 10, 12)
    three = cube(4, group, origin=51, outside=5001)
    require(coefficient(4, group) == 3 and challenge(three) == histogram, "three")
    require(counts(three, zero, group) == (29, 32), "two of four")
    require(all(sum(counts(three, s, group)) >= 5001 for s in three if s != zero),
            "all other pools include an outside case")
    require(totals(three)[1] == (12533, 12533), "large case count")
    require(exponential(three, group, totals(three)[1]) < 1 <
            exponential(parity, group, totals(parity)[1]), "opposite mean signs")
    print("deletion, coverage, votes, literal costs, sign reversal checked")
    print("compiled tables", 4 if compiled else 0)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--compiled", action="store_true", help="also check stable pid_core_rs")
    check(parser.parse_args().compiled)
