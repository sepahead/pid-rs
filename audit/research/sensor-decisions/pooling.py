"""Finite challenges to the singleton-union result. All decisions use fractions.

This program enumerates small laws. See the written proof for general statements.
The optional compiled route uses the installed stable extension. It never sets the reference values.
"""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isclose, log


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def rate(rows, t):
    return F(sum(y == t for _, y in rows), len(rows))


def projections(rows, n):
    """Test independence for each deletion as a vector, including repeated cases."""
    totals = Counter(t for _, t in rows)
    for k in range(n):
        projected = [(s[:k] + s[k + 1:], t) for s, t in rows]
        groups = Counter(u for u, _ in projected)
        for (u, t), count in Counter(projected).items():
            if count * len(rows) != groups[u] * totals[t]:
                return False
    # The observed targets exhaust each group's mass, so none can be missing.
    return True


def evaluate(rows):
    """Pool by literal case membership, ignoring the target at selection time."""
    n = len(rows[0][0])
    require(n >= 2 and all(len(s) == n for s, _ in rows), "source shape")
    labels = sorted({t for _, t in rows})
    prior = tuple(rate(rows, t) for t in labels)
    premise = projections(rows, n)
    cells = {}
    for s in sorted({s for s, _ in rows}):
        exact = [r for r in rows if r[0] == s]
        union = [r for r in rows if any(x == y for x, y in zip(s, r[0], strict=True))]
        p = tuple(rate(exact, t) for t in labels)
        q = tuple(rate(union, t) for t in labels)
        c = F(len(exact), len(union))
        cells[s] = (p, q, c)
        if not premise:
            continue
        require(min(q) > 0, ("missing class", s))
        for a, b, d in zip(prior, p, q, strict=True):
            require(d - a == (-1)**(n + 1) * c * (b - a), ("identity", s))
        # Raising the geometric mean to an integer power permits an exact sign.
        ratio = F(1)
        for _, t in exact:
            k = labels.index(t)
            ratio *= q[k] / prior[k]
        require((ratio == 1) == (p == prior), ("equality", s))
        require((ratio - 1) * (-1)**(n + 1) >= 0, ("direction", s))
        if len(labels) >= 2:
            check_actions(prior, p, q, n)
    return premise, cells


def check_actions(prior, p, q, n):
    def risk(cost, law):
        return sum(x * y for x, y in zip(cost, law, strict=True))

    def best(actions, law):
        low = min(risk(a, law) for a in actions)
        return [a for a in actions if risk(a, law) == low]

    if len(prior) == 2:
        # All endpoints where the better action for p, q or the prior can change.
        tasks = [((0, 1 - u), (u, 0)) for u in {0, 1, prior[1], p[1], q[1]}]
    else:
        require(len(prior) == 3, "unexpected target")
        tasks = [((0, 0, 0), (0, 0, 0)), ((0, 1, 1), (1, 0, 1), (1, 1, 0)),
                 ((0, 1, 3), (2, 0, 1), (8, 1, 0), (1, 1, 1))]
    for actions in tasks:
        for a, b in product(best(actions, prior), best(actions, q)):
            change = risk(b, p) - risk(a, p)
            require((-1)**n * change >= 0, ("action", prior, p, q, a, b))


def errors(rows, decide):
    missed = false = 0
    for s, t in rows:
        act = decide(s)
        missed += int(t == 1 and not act)
        false += int(t == 0 and act)
    return missed, false


def binary(rows, premise):
    """A second count route using the row, column and cell, in count units."""
    mass = Counter(s for s, _ in rows)
    hits = Counter(s for s, t in rows if t)
    pi = rate(rows, 1)
    n = len(rows)
    p, q, size, deviation = {}, {}, {}, {}
    independent = True
    for i, j in product(range(2), repeat=2):
        s = i, j
        row = mass[i, 0] + mass[i, 1]
        col = mass[0, j] + mass[1, j]
        x = hits[i, 0] + hits[i, 1]
        y = hits[0, j] + hits[1, j]
        independent &= (x == pi * row and y == pi * col)
        deviation[s] = x + y - pi * (row + col)
        if not mass[s]:
            continue
        size[s] = row + col - mass[s]
        p[s] = F(hits[s], mass[s])
        q[s] = F(x + y - hits[s], size[s])
        union = [r for r in rows if r[0][0] == i or r[0][1] == j]
        require(q[s] == rate(union, 1) and len(union) == size[s], "union count")
        require(deviation[s] == mass[s]*(p[s]-pi) + size[s]*(q[s]-pi), "residual")
    require(independent == premise, "projection test")
    require(sum(deviation.values()) == 0, "Cartesian sum")
    bound = sum(max(z, 0) for z in deviation.values())
    if independent:
        require(errors(rows, lambda s: q[s] <= pi) == errors(rows, lambda s: p[s] >= pi),
                "reverse at prior, including ties")
    checks = 0
    for reports in (q, {s: round(v, 1) for s, v in q.items()}):
        epsilon = max(abs(reports[s] - q[s]) for s in mass)
        # Equality at a report stays together. The final cut is always silent.
        for cut in sorted(set(reports.values()) | {F(2)}):
            misses, false = errors(rows, lambda s: reports[s] >= cut)
            # In each of [0, pi] and [pi, 1] the difference is affine.
            for u in {F(0), pi, F(1)}:
                baseline = n * min(pi*(1-u), (1-pi)*u)
                gain = baseline - ((1-u)*misses + u*false)
                require(gain <= bound + epsilon * sum(size.values()), "sensitivity")
                if independent:
                    require(gain <= 0, "increasing cut")
                checks += 1
    return checks


def sparse_example():
    """An empty input cell can have a positive sum of marginal deviations."""
    sizes = ((0, 2, 0), (2, 7, 3), (0, 3, 13))
    hits = ((0, 2, 0), (2, 3, 0), (0, 0, 8))
    grid = list(product(range(3), repeat=2))
    rows = [((i, j), int(k < hits[i][j])) for i, j in grid for k in range(sizes[i][j])]
    premise, cells = evaluate(rows)
    pi = rate(rows, 1)
    require(not premise and pi == F(1, 2) and len(rows) == 30, "sparse prior")
    differences = {}
    for i, j in grid:
        differences[i, j] = sum((t - pi) * (int(i == x) + int(j == y))
                                for (x, y), t in rows)
    require(sum(differences.values()) == 0 and
            max(differences[s] for s in cells) == 0 and
            sum(max(differences[s], 0) for s in grid) == 4, "include empty cells")
    require(errors(rows, lambda s: cells[s][1][1] >= F(29, 70)) == (3, 11),
            "sparse increasing cut")
    print("thirty cases, misses 3, false alarms 11, constant errors 15, bound on normalized saving 4/30")


def small_counts():
    cases = tuple(product(range(2), repeat=3))
    total = valid = informative = checks = 0
    for counts in product(range(3), repeat=len(cases)):
        rows = [(s[:2], s[2]) for s, k in zip(cases, counts, strict=True) for _ in range(k)]
        if not rows:
            continue
        premise, cells = evaluate(rows)
        checks += binary(rows, premise)
        total += 1
        valid += int(premise)
        informative += int(premise and len({p for p, _, _ in cells.values()}) > 1)
    print("nonempty tables, satisfy premise, informative, cut checks",
          total, valid, informative, checks)
    require((total, valid, informative, checks) == (6560, 352, 82, 144560),
            "small-table census")


def truth_tables():
    for n in (2, 3, 4):
        inputs = list(product(range(2), repeat=n))
        parity = tuple(sum(s) % 2 for s in inputs)
        total = valid = 0
        for outputs in product(range(2), repeat=len(inputs)):
            rows = list(zip(inputs, outputs, strict=True))
            total += 1
            if projections(rows, n):
                valid += 1
                require(len(set(outputs)) == 1 or outputs == parity or
                        outputs == tuple(1 - t for t in parity), "unexpected function")
                require(evaluate(rows)[0], "projection disagreement")
        require((total, valid) == (2**(2**n), 4), "truth-table census")
        print(n, "inputs, functions, satisfy premise", total, valid)


def compare_rust(rows, cells):
    """Check only the all-singleton antichain, with no transfer to other entries."""
    import numpy as np
    import pid_core_rs as pid

    n = len(rows[0][0])
    data = np.array([s + (t,) for s, t in rows], dtype=np.int64)
    x = [data[:, i:i+1].copy() for i in range(n)]
    y = data[:, -1:].copy()
    output = pid.compute_categorical_sxpid(x, y)
    entries = [e.atom for e in output.entries
               if e.antichain.sets == tuple(1 << k for k in range(n))]
    require(len(entries) == 1, "all singleton entry")
    info, joint, gain = F(1), F(1), F(1)
    for s, t in rows:
        p, q, _ = cells[s]
        # All examples sent to Rust have consecutive occupied labels from zero.
        u = sum(any(a == b for a, b in zip(s, x, strict=True)) for x, _ in rows)
        info *= F(len(rows), u)
        joint *= p[t] / rate(rows, t)
        gain *= q[t] / rate(rows, t)
    for actual, ratio in [(entries[0].informative_nats, info),
                          (entries[0].misinformative_nats, info / gain),
                          (entries[0].net_nats, gain), (output.joint_mi_nats, joint)]:
        expected = log(ratio) / len(rows)
        require(isclose(actual, expected, abs_tol=1e-14, rel_tol=0), (actual, expected))
    return output


def examples(compiled):
    comparisons = 0

    def check(rows):
        nonlocal comparisons
        holds, cells = evaluate(rows)
        require(holds, "proper subtuple premise")
        if compiled:
            compare_rust(rows, cells)
            comparisons += 1
        return cells

    for n in (2, 3, 4):
        inputs = list(product(range(2), repeat=n))
        for flips in range(7):
            rows = [(s, sum(s) % 2 ^ int(k < flips)) for s in inputs for k in range(6)]
            cells = check(rows)
            if n == 2 and flips == 2:
                for s in inputs:
                    opposite = 1 - sum(s) % 2
                    p, q, _ = cells[s]
                    require(p[opposite] == F(1, 3) and q[opposite] == F(5, 9),
                            "positive score on a reversed parity label")
            if flips == 0:
                actual = F(1, 2) * (1 + F((-1)**(n + 1), 2**n - 1))
                require(all(cells[s][1][t] == actual for s, t in rows), "parity forecast")
                print(n, "inputs, probability of realized parity", actual)
        # Three classes, zeros, nonuniform prior and tied prior actions.
        counts = ((2, 2, 0), (0, 1, 3))
        check([(s, t) for s in inputs for t, m in enumerate(counts[sum(s) % 2])
               for _ in range(m)])
        # Correlate first and last inputs. A target mass change of alternating
        # sign cancels under every deletion even with this nonuniform input.
        rows = []
        for s in inputs:
            scale = 1 + (s[0] == s[-1])
            delta = (-1)**sum(s)
            for t, m in enumerate((scale+delta, 2*scale-delta, scale)):
                rows.extend([(s, t)] * m)
        check(rows)
        check([(s, sum(s) % 3) for s in product(range(3), repeat=n)])
    bad = [(s, s[0] ^ s[1]) for s in product(range(2), repeat=3)]
    premise, cells = evaluate(bad)
    require(not premise and all(cells[s][1][t] == F(3, 7) for s, t in bad),
            "an irrelevant third bit does not justify the premise")
    sizes = 2, 6, 4, 4, 4, 4
    hits = 2, 1, 3, 1, 4, 1
    rows = [(divmod(i, 3), int(k < hits[i])) for i, m in enumerate(sizes) for k in range(m)]
    cells = check(rows)
    require(cells[0, 0][1][1] == cells[0, 2][1][1] == F(7, 16) and
            cells[0, 0][0][1] == 1 and cells[0, 2][0][1] == F(3, 4), "unequal ratios")
    require(comparisons == (31 if compiled else 0), "compiled census")
    print("noise, multiclass, dependence, weakened premise and equal reports checked")
    print("compiled comparisons", comparisons)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--compiled", action="store_true", help="also check stable pid_core_rs")
    args = parser.parse_args()
    sparse_example()
    small_counts()
    truth_tables()
    examples(args.compiled)
