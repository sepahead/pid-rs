#!/usr/bin/env python3
"""Check the equality example in the support-change report using integer powers.

All rows have J single-coordinate groups. The optional last source is
unobserved by the rule. The target is always the last coordinate. The
calculation omits cells of probability zero under both laws.
"""
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path
import runpy


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def rows(j, k, mode):
    """Denominator 16j. The donor moves k/16 to the centre."""
    centre = (0,) * j
    donor = (j + 1,) * j
    leaves = [tuple(0 if i == h else h + 1 for i in range(j)) for h in range(j)]
    keys = [centre, *leaves, donor]
    if mode == "extra":
        keys = [x + (i,) for i, x in enumerate(keys)]
    require(mode in ("fixed", "raw", "extra", "target"), "mode")
    triples = [(x + (int(mode == "target" and i == 0),),
                k * j if i == j + 1 else 0 if i == 0 else 16 - k,
                k * j if i == 0 else 0 if i == j + 1 else 16 - k)
               for i, x in enumerate(keys)]
    if j == 1 and mode == "fixed":
        c, leaf, z = triples
        require(c[0] == leaf[0], "one-source collision")
        return [(c[0], c[1] + leaf[1], c[2] + leaf[2]), z]
    return triples


def verify(j, k, mode, triples, *, match=any, linear=False, endpoint=False):
    n = 16 * j
    eta = F(k, 16)
    keys = [x for x, _, _ in triples]
    require(len(keys) == len(set(keys)), "duplicate key")
    require(len(keys) == (2 if mode == "fixed" and j == 1 else j + 2), "missing leaf")
    require(all(len(x) == j + 1 + (mode == "extra") for x in keys), "width")
    require(all(type(v) is int and v >= 0 for _, u, w in triples for v in (u, w)), "count")
    p = {x: u for x, u, _ in triples}
    q = {x: w for x, _, w in triples}
    require(sum(p.values()) == sum(q.values()) == n, "normalization")
    r = {x: min(p[x], q[x]) for x in keys}
    a = {x: p[x] - r[x] for x in keys}
    b = {x: q[x] - r[x] for x in keys}
    require(sum(r.values()) == (16 - k) * j and
            sum(a.values()) == sum(b.values()) == k * j, "overlap")
    require(a[keys[-1]] == b[keys[0]] == k * j, "residual location")
    near = {x: {y for y in keys if match(x[i] == y[i] for i in range(j))}
            for x in keys}
    for x in keys:
        expected = ({x} if x == keys[-1] else set(keys[:-1]) if x == keys[0]
                    else {keys[0], x})
        require(near[x] == expected, "membership")
        require(all(y in near[x] for y in keys if x[:j] == y[:j]), "joint match")

    def mass(h, x):
        return sum(h[y] for y in near[x])

    def load(d):
        return sum((F(r[x], n) * F(mass(d, x), mass(r, x)) for x in keys if r[x]), F(0))

    require(load(a) == 0, "donor load")
    expected = (j - int(linear)) * eta if k != 16 or endpoint else F(0)
    require(load(b) == expected, "centre load")
    require(sum(r[x] > 0 for x in keys) == (j if k != 16 else 0), "positive overlap")
    for x in keys:
        if r[x]:
            require(mass(p, x) == 16 - k and mass(q, x) == 16 - k + k * j,
                    "leaf masses")

    # Exponentiate n times a quantity in nats. Empty products equal one.
    def exponential(h, weights):
        return prod((F(n, mass(h, x)) ** weights[x] for x in keys if weights[x]), start=F(1))

    def entropy(d):
        return prod((F(n, v) ** v for v in d.values() if v), start=F(1))

    residual = F(16, k) ** (k * j) if k else F(1)
    common = F(16 - k + j * k, 16 - k) ** ((16 - k) * j) if k != 16 else F(1)
    require(entropy(a) == entropy(b) == residual, "residual entropy")
    require(exponential(p, a) == residual and exponential(q, b) == 1, "residual part")
    require(exponential(p, r) / exponential(q, r) == common, "overlap part")
    require(exponential(p, p) / exponential(q, q) == residual * common, "direction")
    if mode != "target":
        require(len({x[-1] for x in keys}) == 1, "constant target")
    else:
        require(keys[0][-1] == 1 and all(x[-1] == 0 for x in keys[1:]), "target contrast")
    return residual, common


def reject(reason, call):
    try:
        call()
    except ValueError as exc:
        require(str(exc) == reason, f"wrong refusal for {reason}: {exc}")
    else:
        raise ValueError(f"accepted {reason}")


def main():
    record = Counter()
    for j in range(1, 9):
        for k in range(17):
            raw = rows(j, k, "raw")
            if j == 1:
                reject("duplicate key", lambda: verify(j, k, "raw", raw))
                record["collision"] += 1
            else:
                verify(j, k, "raw", raw)
                record["distinct"] += 1
            values = []
            for mode in ("fixed", "extra", "target"):
                values.append(verify(j, k, mode, rows(j, k, mode)))
                record[mode] += 1
            require(values.count(values[0]) == 3, "different source-event changes")
    require(record == Counter(fixed=136, extra=136, target=136, collision=17, distinct=119),
            "grid coverage")
    base = rows(2, 8, "fixed")
    c, x, y, z = base
    reject("missing leaf", lambda: verify(2, 8, "fixed", [c, x, z]))
    reject("duplicate key", lambda: verify(2, 8, "fixed", [c, x, (x[0], *y[1:]), z]))
    reject("membership", lambda: verify(2, 8, "fixed", base, match=all))
    reject("overlap", lambda: verify(2, 8, "fixed", [c, (x[0], 0, 8), (y[0], 16, 8), z]))
    reject("centre load", lambda: verify(2, 8, "fixed", base, linear=True))
    reject("normalization", lambda: verify(2, 8, "fixed", [c, x, y, (z[0], 15, 0)]))
    reject("centre load", lambda: verify(2, 16, "fixed", rows(2, 16, "fixed"), endpoint=True))
    reject("count", lambda: verify(2, 8, "fixed", [(c[0], False, 16), x, y, z]))
    # A separate check against the actual deduplication rule in the fixture generator.
    root = Path(__file__).resolve().parents[3]
    gen = runpy.run_path(str(root / "scripts/generate-support-change-tolerant-sxpid-oracle.py"))
    try:
        gen["cached_system"](((0, 0), (0, 0), (1, 0)), 1)
    except gen["OracleError"] as exc:
        require(str(exc) == "duplicate ambient realization", "wrong oracle refusal")
    else:
        raise ValueError("the generator accepted duplicate Cartesian keys")
    width, keys, node = gen["sharp_star_realizations"](1)
    require((width, keys, node) == (2, ((0, 0, 0), (0, 1, 0), (1, 2, 0)), (1,)),
            "changed one-branch fixture")
    require(len(gen["cached_system"](keys, width)[0]) == 4, "fixture lattice")
    print("PASS 136 equality cases on each of three constructions, 119 distinct originals,")
    print("17 original collisions, 8 refusals, actual generator duplicate and two-source controls")


if __name__ == "__main__":
    main()
