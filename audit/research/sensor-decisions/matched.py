"""Recount the two 24-case populations. No random samples or fitted data."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product
from math import isclose, log, prod

SIZES = (2, 2, 2, 4, 2, 2, 6, 4)
HITS = ((2, 0, 0, 3, 0, 2, 4, 1), (2, 2, 0, 1, 0, 0, 4, 3))


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def events(i, j, rows):
    return ([t for x, y, t in rows if x == i or y == j],
            [t for x, _, t in rows if x == i],
            [t for _, y, t in rows if y == j],
            [t for x, y, t in rows if x == i and y == j])


def groups(rows, key):
    """Count misses under silence and false alarms under contact in each group."""
    counts = {}
    for i, j, t in rows:
        counts.setdefault(key(i, j), [0, 0])[1-t] += 1
    return counts


def best(table, u):
    return sum(min((1-u)*a, u*b) for a, b in table.values())


def sweep(table):
    ordered = sorted(table)
    return [(sum(table[x][0] for x in ordered[:k]), sum(table[x][1] for x in ordered[k:]))
            for k in range(len(ordered)+1)]


def optimal_product(table):
    return prod(F(2*k, sum(counts))**k for counts in table.values() for k in counts if k)


def verify(rows, system):
    require(len(rows) == 24 and sum(t for _, _, t in rows) == 12, "population")
    local, labelled = Counter(), Counter()
    q, p, ratio, pool = {}, {}, {}, {}
    for i, j, t in rows:
        sets = events(i, j, rows)
        # Each pair of counts has fixed denominators 24 and 12 respectively.
        signature = tuple((len(g), g.count(t)) for g in sets)
        local[i, j, signature] += 1
        labelled[i, j, t, signature] += 1
        u, r, c, exact = sets
        require(2*sum(r) == len(r) and 2*sum(c) == len(c), "one-input prediction")
        q[i, j] = F(sum(u), len(u))
        p[i, j] = F(sum(exact), len(exact))
        ratio[i, j] = F(len(exact), len(u))
        pool[i, j] = (sum(u), len(u))
        require(q[i, j] - F(1, 2) == ratio[i, j] * (F(1, 2) - p[i, j]), "order")
    reports = groups(rows, lambda i, j: q[i, j])
    full = groups(rows, lambda i, j: p[i, j])
    require(Counter(p[i, j] for i, j, _ in rows) ==
            {0: 6, F(1, 4): 4, F(2, 3): 6, F(3, 4): 4, 1: 4}, "posterior mass")
    require(len(reports) == 6 - system, "report alphabet")
    require(reports[F(7, 16)] == [6 - 2*system, 2], "contact counts at 7/16")
    if system == 0:
        require(pool[1, 1] == pool[1, 2] == (7, 16), "pool counts")
        require((p[1, 1], p[1, 2]) == (1, F(2, 3)), "posterior collision")
    pooled = prod((2*q[i, j] if t else 2*(1-q[i, j])) for i, j, t in rows)
    require(pooled == F(367653125, 4076863488), "score product")
    require(optimal_product(full) == 2**12, "joint information")
    decoded = optimal_product(reports)
    require(1 < decoded <= 2**12 and (decoded == 2**12) == bool(system), "information loss")
    print("A" if system == 0 else "B", "reports", " ".join(map(str, q.values())))
    print("gain, report information, joint information (nats)",
          *(log(z)/24 for z in (pooled, decoded, 2**12)))
    cuts = sweep(reports)
    print("increasing cuts (misses, false alarms)", cuts)
    require(min((m + 4*f, m, f) for m, f in cuts) == (12, 12, 0), "increasing")
    require(min((12-m + 4*(12-f), 12-m, 12-f) for m, f in cuts) ==
            (10-2*system, 10-2*system, 0), "decreasing")
    misses = sum(t and q[i, j] < F(1, 2) for i, j, t in rows)
    false = sum(not t and q[i, j] >= F(1, 2) for i, j, t in rows)
    require((misses, false) == (11, 9), "literal half")
    for key, cost in [(lambda i, j: (i, j), 8),
                      (lambda i, j: q[i, j], 10-2*system),
                      (lambda i, j: pool[i, j], 10-2*system),
                      (lambda i, j: (q[i, j], ratio[i, j] > F(1, 4)), 8),
                      (lambda i, j: round(q[i, j], 1), 12),
                      (lambda i, j: round(q[i, j], 2), 10-2*system)]:
        table = groups(rows, key)
        require(5*best(table, F(4, 5)) == cost, ("fixed cost", table))
        require(all(a < 4*b or b == 0 for a, b in table.values()), "all errors are misses")
    # Each group's cheaper action changes at its contact frequency.
    # The two constant rules meet at one half. Increasing cuts can meet elsewhere.
    counts = groups(rows, lambda i, j: pool[i, j])
    bit = groups(rows, lambda i, j: (q[i, j], ratio[i, j] > F(1, 4)))
    tenth = groups(rows, lambda i, j: round(q[i, j], 1))
    fine = groups(rows, lambda i, j: round(q[i, j], 2))
    knots = {F(0), F(1), F(1, 8), F(1, 4), F(1, 2), F(2, 3), F(7, 10), F(3, 4), F(4, 5)}
    for table in (full, reports, counts, bit, tenth, fine):
        knots.update(F(a, a+b) for a, b in table.values())
    for m, f in cuts:
        for a, b in cuts:
            d = f - m - b + a
            if d and 0 <= F(a-m, d) <= 1:
                knots.add(F(a-m, d))
    points = sorted(knots)
    for u in points + [(a+b)/2 for a, b in pairwise(points)]:
        extra = 0 if system else max(0, min(6*u-4, 2-2*u))
        require(best(reports, u) - best(full, u) == extra, ("lookup", u))
        require(min((1-u)*a+u*b for a, b in cuts) == 12*min(u, 1-u), "constant")
        require(best(counts, u) == best(reports, u), ("pool counts", u))
        require(best(bit, u) == best(full, u), ("separating bit", u))
        rounding = max(0, min(6*u-4, 3-4*u) if system else min(4*u, 1-4*u))
        require(best(fine, u) - best(reports, u) == rounding, ("hundredths", u))
        require(best(tenth, u) == min(11*(1-u), 3*u)+min(1-u, 9*u), ("tenths", u))
    return local, labelled, q, pooled, decoded


def compare(rows, q, pooled, decoded):
    import numpy as np
    import pid_core_rs as pid

    x, y, t = [np.array(column, dtype=np.int64).reshape(-1, 1)
               for column in zip(*rows, strict=True)]
    actual = pid.compute_categorical_sxpid2(x, y, t)
    other = pid.compute_categorical_imin_pid2(x, y, t)
    labels = sorted(set(q.values()))
    report = np.array([labels.index(q[i, j]) for i, j, _ in rows],
                      dtype=np.int64).reshape(-1, 1)
    retained = pid.compute_categorical_sxpid2(report, x, t)
    gain = log(pooled)/24
    joint = log(2)/2
    for measured, expected in [(actual.redundancy.net_nats, gain),
                               (actual.unique_s1.net_nats, -gain),
                               (actual.unique_s2.net_nats, -gain),
                               (actual.synergy.net_nats, joint + gain),
                               (actual.mi_s1s2_t_nats, joint),
                               (actual.mi_s1_t_nats, 0), (actual.mi_s2_t_nats, 0),
                               (retained.mi_s1_t_nats, log(decoded)/24),
                               (other.redundancy_nats, 0)]:
        require(isclose(measured, expected, abs_tol=1e-14, rel_tol=0), (measured, expected))
    print("compiled atoms, information and minimum checked")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--compiled", action="store_true", help="also check stable pid_core_rs")
    args = parser.parse_args()
    outcomes = []
    for model, hits in enumerate(HITS):
        cases = [(*divmod(i, 4), int(z < hits[i])) for i, m in enumerate(SIZES) for z in range(m)]
        local, labelled, q, pooled, decoded = verify(cases, model)
        outcomes.append((local, labelled))
        if args.compiled:
            compare(cases, q, pooled, decoded)
    (a, a_tagged), (b, b_tagged) = outcomes
    require(a == b and a_tagged != b_tagged, "scope of event probabilities")
    require(Counter({(i, j, t ^ int(j in (1, 3)), sig): m
                     for (i, j, t, sig), m in a_tagged.items()}) == b_tagged, "bijection")
