"""Independent finite calculations. This module does not read the SMT formulas."""
from collections import Counter
from fractions import Fraction as Q
from itertools import chain, combinations, product
from math import prod


def check(ok, what):
    if not ok:
        raise ValueError(what)


def subs(xs):
    return tuple(map(frozenset, chain.from_iterable(combinations(xs, r) for r in range(len(xs) + 1))))


def events():
    ps = subs("xyz")
    families = subs(ps)
    def accept(f):
        return frozenset(q for q in ps if any(x <= q for x in f))

    images = {f: accept(f) for f in families}
    minimal = {f for f in families if not any(a < b for a in f for b in f)}
    check(len(images) == 256 and len(minimal) == 20, "families")
    order = set()
    for f, g in product(families, repeat=2):
        test = all(any(t <= s for t in f) for s in g)
        check(test == (images[g] <= images[f]), "order")
        if test:
            order.add((f, g))
        if f in minimal and g in minimal and images[f] == images[g]:
            check(f == g, "minimal")
    x, y = frozenset("x"), frozenset("y")
    a, b, c, d = (frozenset(f) for f in ([x], [x | y], [x, x | y], [y]))
    check((a, b) in order and (b, a) not in order, "reverse")
    check(a != c and images[a] == images[c], "nonminimal")
    support = {s for s in ps if ("x" in s) == ("y" in s)}
    check(len(support) == 4 and (a, d) not in order and images[a] & support == images[d] & support,
          "restricted")
    count = 0
    for radius in range(3):
        clauses = [k for k in ps if len(k) == 3-radius]
        for ref, row, eq in product(ps, ps, (False, True)):
            agrees = frozenset(i for i in "xyz" if (i in ref) == (i in row))
            h = len(ref ^ row)
            check((agrees in accept(clauses)) == (h <= radius), "radius")
            check((agrees in accept(clauses) and eq) == (h <= radius and eq), "joint")
            count += 1
    ref, row, r = frozenset("xyz"), frozenset("xy"), 1
    closed = accept([s for s in ps if len(s) == 3-r])
    check(count == 384 and row in closed and len(ref ^ row) >= r, "strict")
    sample = [(ref, True), (ref, False), (row, False)]
    pool = [(s, y) for s, y in sample if s in accept([ref])]
    check(len(pool) == 2 and sum(y for _, y in pool) == 1, "lost target")
    count = 0
    for x, j, m in product(range(1, 21), repeat=3):
        if x <= j <= m:
            check(Q(x, 20) <= Q(j, m), "tolerated")
            count += 1
    sample = [("truth", True), ("other", True), ("match", False), ("match", False)]
    pool = [y for s, y in sample if s == "match"]
    check(count == 1540 and Q(sample.count(("truth", True)), len(sample)) > Q(sum(pool), len(pool)), "uncovered")
    pool = [y for s, y in sample if s == "absent"]
    check(len(pool) == sum(pool) == sample.count(("absent", True)) == 0, "empty")
    print("256 families, 65536 ordered pairs, 20 antichains, 384 threshold pairs, 1540 positive triples")


def factors(m):
    # Rows are ordered 00, 01, 10, 11. The input is a vector of counts.
    p, q, r, s = m
    n = sum(m)
    return Q(r+s, n), Q(q+s, n), Q(q, n), Q(s, n)


def masks():
    observed = {}
    ties = False
    count = 0
    for i in range(51):
        for j in range(51-i):
            for k in range(51-i-j):
                m = (i, j, k, 50-i-j-k)
                a, b, backup, joint = factors(m)
                if (a, b) == (Q(4, 5), Q(9, 10)):
                    observed[backup] = m
                if m == (25, 0, 0, 25):
                    check(backup == 0 and b*(1-a) == Q(1, 4), "tied")
                    ties = True
                count += 1
    check(count == 23426 and ties, "mask roster")
    check(set(observed) == {Q(j, 50) for j in range(5, 11)}, "range")
    check(observed[Q(1, 10)] == (5, 5, 0, 40), "minimum")
    check(observed[Q(1, 5)] == (0, 10, 5, 35), "maximum")
    check(observed[Q(9, 50)] == (1, 9, 4, 36) and Q(1, 4) not in observed, "interior")
    idx = subs("ab")
    # Tuple order below is {}, {b}, {a}, {a,b} for the mask counts.
    idx = (idx[0], idx[2], idx[1], idx[3])
    nodes = ((idx[2], idx[1]), (idx[2],), (idx[1],), (idx[3],))
    count = 0
    for bottom, first, second, both in product(range(-1, 2), repeat=4):
        cumulative = (bottom, first, second, both)
        values = {}
        for node, value in zip(nodes, cumulative, strict=True):
            values[node] = value - sum(z for a, z in values.items() if all(any(s <= t for s in a) for t in node))
        r, u, v, s = values.values()
        if cumulative == (1, 0, 0, 0):
            check(v == -1, "negative")
        by_set = {x: sum(z for a, z in values.items() if any(t <= x for t in a)) for x in idx}
        check(list(by_set.values()) == [0, second, first, both] and r == bottom, "lower")
        for m in ((0, 0, 0, 1), (1, 0, 0, 1), (1, 1, 1, 1), *observed.values()):
            a, b, q, j = factors(m)
            full, add1, add2 = [sum(Q(n, sum(m)) * (by_set[x] - (by_set[x - {z}] if z else 0))
                                   for x, n in zip(idx, m, strict=True)) for z in ("", "a", "b")]
            check(full == (a+b-j)*r + a*u + b*v + j*s, "full")
            check(add2 == q*r + b*v + j*s == q*second + j*(both-first), "add2")
            check(add1 == (a-j)*r+a*u+j*s == (a-j)*first+j*(both-second), "add1")
            if j == a*b:
                check(add2 == b*((1-a)*r+v+a*s), "independent")
            if cumulative == (1, 1, 1, 1) and m == (0, 0, 0, 1):
                check(full == 1 and add2 == 0, "always")
            count += 1
    check(count == 729, "weights")
    print("23426 mask tables of size 50, 6 feasible backup counts, 729 signed reconstructions")


def scores():
    bits = tuple(product(range(2), repeat=2))
    for world, want in (([(x, y, int(x != y)) for x, y in bits], (Q(2, 3), Q(2))),
                        ([(x, x, x) for x in (0, 1)], (Q(2), Q(2)))):
        n = len(world)
        for x, y, t in world:
            a = {i for i in range(n) if world[i][0] == x}
            b = {i for i in range(n) if world[i][1] == y}
            target = {i for i in range(n) if world[i][2] == t}
            check(tuple(Q(len(pool & target)*n, len(pool)*len(target)) for pool in (a | b, a & b)) == want,
                  "copy or xor")
    results = []
    for coupled in (False, True):
        table = [(u, int(u != y) if coupled else v, y) for u, v, y in product((0, 1), repeat=3)]
        for i, j in combinations(range(3), 2):
            check(Counter((z[i], z[j]) for z in table) == {k: 2 for k in bits}, "pairwise")
        for extra in (False, True):
            rows = [((a, b, y if extra and b else None), y) for a, b, y in table]
            total = Counter(q for q, _ in rows)
            joint = Counter(rows)
            results.append(prod(Q(joint[q, y], total[q]) for q, y in rows))
    check(results == [Q(1, 256), Q(1, 16), 1, 1], "products")
    print("6 copy and exclusive-or queries, products of 8 assigned probabilities:", *results)


def run():
    events()
    masks()
    scores()


if __name__ == "__main__":
    run()
