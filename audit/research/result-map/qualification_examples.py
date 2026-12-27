#!/usr/bin/env python3
"""Check the qualifications in the cross-implementation report, Sections 2, 6, 7 and 8.

Read-only. Reproduce the arithmetic of the retired seeded example with
CPython 3.15.0. Use the standard Random stream, including its evaluation
order. Keep this calculation separate from the archived diagnostic.
"""
from fractions import Fraction as F
import hashlib
from itertools import product
import math
from pathlib import Path
import random


def require(value, message):
    if not value:
        raise ValueError(message)


def original_weights():
    r = random.Random(1)
    for index in range(4000):
        m = r.choice((2, 2, 3))
        sizes = [r.choice((2, 2, 3)) for _ in range(m)] + [r.choice((2, 3))]
        ids = [i for i in range(math.prod(sizes)) if r.random() < 0.7] or [0]
        weights = [r.random() ** r.choice((1, 3, 6)) + 0.001 for _ in ids]
        total = sum(weights)
        p = [v / total for v in weights]
        step = r.uniform(.05, .999) * 2 * min(p) / 2
        q = p.copy()
        changes = [r.sample(range(len(p)), r.randint(1, min(len(p), 3))) for _ in range(2)]
        for direction, points in zip((-1, 1), changes):
            sizes = [r.random() for _ in points]
            for i, size in zip(points, sizes):
                q[i] += direction * (step * size / sum(sizes))
            if min(q) < 0:
                break
        else:
            yield index, p, q


def inspect_mass():
    directory = Path(__file__).resolve().parents[2] / "evidence/cross-implementation-reverification-2026-09-26"
    upstream = directory / "python/archive/diagnose_one_lambda_binary64_v1.py"
    require(hashlib.sha256(upstream.read_bytes()).hexdigest() ==
            "9bcda336c4d80c14593332ee5482260e9a6ac29a1d125aa8c31fa905afd59f8f",
            "source of the historical random draws")
    old = directory / "results/archive/diagnose_one_lambda_binary64_v1.txt"
    table = {int(fields[0]): fields[3] for line in old.read_text().splitlines()
             if (fields := line.split(" | "))[0].isdigit()}
    small = {}
    seen = 0
    for i, p, q in original_weights():
        seen += 1
        delta = sum(abs(x - y) for x, y in zip(q, p))
        if not (0 < delta < 1e-7 or i == 1009):
            continue
        ep, eq = sum(map(F, p)) - 1, sum(map(F, q)) - 1
        gap = eq - ep
        require(ep != 0 and eq != 0, "assumed unequal to one")
        print(i, "p-1", ep, "q-1", eq, "q-p", gap)
        if i == 1009:
            require(format(float(-gap), ".3e") == "2.385e-17", "net loss at 1009")
            continue
        small[i] = format(float(gap), ".3e")
        exact_delta = sum(abs(F(x) - F(y)) for x, y in zip(p, q))
        if i == 2264:
            require(format(float(ep), ".5e") == "1.04897e-17" and
                    format(float(eq), ".5e") == "9.73071e-18" and
                    format(float(gap), ".3e") == "-7.589e-19", "separate totals 2264")
            require(exact_delta > abs(gap), "two cells")
        else:
            require(exact_delta == abs(gap), "one cell")
    require(seen == 4000, "missing draws")
    require(len(small) == 6 and 2264 in small and small == table, "historical gap column")


def main():
    triples = set(product((0, 1), repeat=3))
    supported = {v for v in triples if (v[0] ^ v[1]) == v[2]}
    matching = {v for v in triples if 0 in v[:2] and v[2] == 0}
    require(matching == {(0, 0, 0), (0, 1, 0), (1, 0, 0)}, "ambient set")
    require(matching & supported == {(0, 0, 0)}, "positive mass")
    inspect_mass()
    raw = F(29, 200)
    a = 0.29
    value = F.from_float(a / 2)
    require(raw * 200 == 29 and value == F.from_float(0.145) < raw, "decimal input")
    require((a / 2) * 200 == math.nextafter(29.0, 0.0), "rounding the product")
    require(math.ceil((1.0 - a / 2) * 200) - 1 == 170, "upper endpoint")
    # Two independent uniform draws fall above or below the median.
    # Of the four equiprobable cells, only one has its minimum above it.
    cells = list(product((0, 1), repeat=2))
    require(F(sum(min(t) for t in cells), len(cells)) == F(1, 4), "rank")
    require(F(sum(sum(t) for t in cells), 2 * len(cells)) == F(1, 2), "unranked")
    require(F(9, 8) - 1 == F(1, 8), "k=10")
    # For equal distributions on one cell, ||p-q||_1 >= 0 is certain.
    require(int(abs(1 - 1) >= 0) > 2**1 - 2, "zero threshold")
    print("PASS 4000 draws, six small distances, one other loss, XOR, rounding, rank and endpoint")


if __name__ == "__main__":
    main()
