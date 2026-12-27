"""Reproduce the F5 ratios and test the change of target with the same prior."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
import json

DEN = 1 << 32
LIMITS = (("0.6", "2.209"), ("0.4", "2.306"), ("0.2", "2.432"),
          ("0.1", "2.522"), ("0.05", "2.588"), ("0.02", "2.652"), ("0.005", "2.717"))
TAIL = ((2, "2.579"), (4, "2.766"), (6, "2.839"), (8, "2.877"))
ZERO = (Q(0), Q(0))


def need(condition, reason):
    if condition is not True:
        raise ValueError(reason)


def plus(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(x, a):
    return (x*a[0], x*a[1]) if x >= 0 else (x*a[1], x*a[0])


def odd(x):
    need(Q(1) <= x <= 2, "series argument")
    z = (x - 1)/(x + 1)
    power = z
    lower = Q(0)
    for i in range(24):
        lower += 2*power/(2*i+1)
        power *= z*z
    return lower, lower + (2*power)/(49*(1-z*z))


LN2 = odd(Q(2))


def log(x):
    need(type(x) is Q and x > 0, "positive fraction")
    if x < 1:
        return scale(-1, log(1/x))
    exponent = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 1 << exponent:
        exponent -= 1
    y = x/(1 << exponent)
    need(exponent >= 0 and 1 <= y < 2, "normalization")
    return plus(scale(exponent, LN2), odd(y))


def entropy(p):
    need(type(p) is Q and 0 <= p <= Q(1, 2), "probability")
    if not p:
        return ZERO
    return plus(scale(p-1, log(1-p)), scale(-p, log(p)))


def witness(floor):
    left, right = 0, DEN//2
    for _ in range(31):
        mid = (left + right) // 2
        lo, hi = entropy(Q(mid, DEN))
        if hi < floor:
            left = mid
        elif lo >= floor:
            right = mid
        else:
            raise ValueError("ambiguous bisection")
    need(right == left+1, "search length")
    return Q(right, DEN)


def formula(p, floor=None):
    h = entropy(p)
    need(h[0] > 0, "positive entropy for ratio")
    if floor is not None:
        need((DEN*p).denominator == 1 and h[0] >= floor, "floor")
        need(entropy(p-Q(1, DEN))[1] < floor, "previous point")
    big = scale(p-1, log(1-p/2))
    rare = scale(p, log(2/(1+p)))
    ell = plus(big, rare)
    need(0 <= ell[0] <= ell[1] <= h[0], "entropy bound")
    ratio = (3-2*ell[1]/h[0], 3-2*ell[0]/h[1])
    atoms = (plus(ell, scale(-1, h)), plus(LN2, scale(-1, ell)),
             plus(h, scale(-1, ell)), ell)
    after = (ZERO, plus(LN2, scale(-1, h)), ZERO, ZERO)
    return h, ratio, atoms, after


def rounding(interval, shown):
    half = Q(1, 2000)
    need(Q(shown)-half < interval[0] <= interval[1] < Q(shown)+half, "rounding cell")


def dec(q):
    return D(q.numerator)/D(q.denominator)


def inside(value, bounds, name):
    tol = D("1e-72")
    need(dec(bounds[0])-tol <= value <= dec(bounds[1])+tol, name)


# Recompute the four mean signed atoms with integer frequencies. The order
# of the keys is X, C, T. A constant replacement may merge several rows.
def table(p, response):
    n, m = p.denominator, p.numerator
    return {(x, c, response(x, c)): (m if c else n-m) for x in (0, 1) for c in (0, 1)}


def project(a, indices):
    out = {}
    for key, w in a.items():
        small = tuple(key[i] for i in indices)
        out[small] = out.get(small, 0) + w
    return out


def replace(a):
    return {(x, 0, t): w for (x, t), w in project(a, (0, 2)).items()}


def same_target(a, b):
    need(sum(a.values()) == sum(b.values()), "lost count")
    need(project(a, (0, 2)) == project(b, (0, 2)), "retained source and target")
    need(all(c == 0 for x, c, t in b), "replacement")


def atoms(a):
    n = sum(a.values())
    need(n > 0 and all(type(w) is int and w > 0 for w in a.values()), "positive counts")
    means = [D(0)]*4
    for (x, c, t), weight in a.items():
        target = sum(w for (_, _, v), w in a.items() if v == t)
        for k, rule in enumerate((lambda u, v: u or v, lambda u, v: u,
                                  lambda u, v: v, lambda u, v: u and v)):
            size = good = 0
            for (s, r, v), w in a.items():
                if rule(s == x, r == c):
                    size += w
                    if v == t:
                        good += w
            need(0 < good <= size <= n, "positive matching counts")
            means[k] += D(weight) / n * (D(good*n)/D(size*target)).ln()
    r, x1, c1, both = means
    return r, x1-r, c1-r, both-x1-c1+r


def discrete_entropy(counts):
    n = sum(counts.values())
    return -sum(D(v)/n*(D(v)/n).ln() for v in counts.values())


def norm(before, after):
    return sum(abs(x-y) for x, y in zip(before, after, strict=True))


def compare_atoms(actual, bounds):
    need(len(actual) == len(bounds) == 4, "four atoms")
    for number, (x, interval) in enumerate(zip(actual, bounds, strict=True), 1):
        inside(x, interval, "atom " + str(number))


def downward(a, d):
    return a.numerator*d//a.denominator


def enclose(a):
    d = 10**17
    return [downward(a[0], d), -downward(-a[1], d)]


def check(p, shown, floor=None):
    h, ratio, original, collapsed = formula(p, floor)
    rounding(ratio, shown)
    a = table(p, lambda x, c: x ^ c)
    b = replace(a)
    same_target(a, b)
    left, right = atoms(a), atoms(b)
    compare_atoms(left, original)
    compare_atoms(right, collapsed)
    nats = discrete_entropy(project(a, (1,)))
    inside(nats, h, "count entropy")
    inside(norm(left, right)/nats, ratio, "direct ratio")
    h_grid, r_grid = enclose(h), enclose(ratio)
    rounding(tuple(Q(v, 10**17) for v in r_grid), shown)
    if floor is not None:
        need(Q(h_grid[0], 10**17) >= floor, "printed floor")
    return {"p": str(p), "floor": str(floor) if floor else None, "rows": sum(a.values()),
            "h": h_grid, "ratio": r_grid, "shown": shown}


def other_targets():
    const = table(Q(1, 2), lambda x, c: 0)
    copy = table(Q(1, 2), lambda x, c: x)
    need(project(copy, (0, 1)) == project(const, (0, 1)), "same prior")
    for a in (const, copy):
        b = replace(a)
        same_target(a, b)
        inside(discrete_entropy(project(b, (0, 1))), LN2, "surviving joint entropy")
        inside(discrete_entropy(project(b, (1,))), ZERO, "constant second bit")
    inside(norm(atoms(const), atoms(replace(const))), ZERO, "constant target")
    inside(norm(atoms(copy), atoms(replace(copy))), scale(4, log(Q(4, 3))), "copy target")


def reject():
    p = Q(1, 4)
    a = table(p, lambda x, c: x ^ c)
    b = replace(a)
    wrong = table(p, lambda x, c: x)
    actual = atoms(a)
    flip = (-actual[0], *actual[1:])
    cases = (
        (lambda: formula(Q(0)), "positive entropy for ratio"),
        (lambda: log(Q(0)), "positive fraction"),
        (lambda: rounding(formula(Q(1, 100))[1], "2.578"), "rounding cell"),
        (lambda: formula(p, Q(3, 5)), "floor"),
        (lambda: same_target(a, replace(wrong)), "retained source and target"),
        (lambda: same_target(a, dict(list(b.items())[1:])), "lost count"),
        (lambda: compare_atoms(flip, formula(p)[2]), "atom 1"),
    )
    outcomes = []
    for test, reason in cases:
        try:
            test()
        except ValueError as ex:
            need(str(ex) == reason, "wrong control diagnostic")
            outcomes.append(reason)
        else:
            raise ValueError("accepted " + reason)
    need(len(set(outcomes)) == 7, "control roster")
    return outcomes


def run():
    with localcontext() as ctx:
        ctx.prec = 90
        other_targets()
        rejected = reject()
        rows = [check(witness(Q(h)), r, Q(h)) for h, r in LIMITS]
        rows.extend(check(Q(1, 10**k), r) for k, r in TAIL)
        need(len(rows) == len({row["p"] for row in rows}) == 11, "witness roster")
        print(json.dumps({"unit": "1e-17", "records": rows, "rejected": rejected},
                         indent=2, sort_keys=True))


if __name__ == "__main__":
    run()
