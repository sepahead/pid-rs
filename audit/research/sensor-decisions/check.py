"""Exact event comparisons and a numerical sampling bound. No random draws."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import log, prod, sqrt
from pathlib import Path
import runpy


def require(value):
    if not value:
        raise ValueError("unexpected finite result")


def measures(weights, hits):
    """Report each posterior distribution with its mass, plus the joint counts."""
    cells = tuple(divmod(i, len(weights)//2) for i in range(len(weights)))
    require(len(weights) == len(hits) and len(weights) in (4, 6))
    require(all(type(s) is int and type(n) is int and 0 <= s <= n
                for n, s in zip(weights, hits)))
    n = sum(weights)
    require(0 < sum(hits) < n)

    def totals(indices):
        return (sum(hits[j] for j in indices), sum(weights[j] for j in indices))

    def observe(mask):
        keys = [tuple(z[k] for k in range(2) if mask & (1 << k)) for z in cells]
        counts = tuple(totals([i for i, key in enumerate(keys) if key == z]) for z in sorted(set(keys)))
        mass = Counter()
        for s, m in counts:
            if m:
                mass[F(s, m)] += F(m, n)
        return counts, mass

    prior = F(sum(hits), n)
    score, squared = F(1), F(0)
    forecast = []
    for (x, y), h, m in zip(cells, hits, weights):
        if not m:
            continue
        a, b = totals([j for j, (u, v) in enumerate(cells) if u == x or v == y])
        q = F(a, b)
        forecast.append((a, b))
        score *= (q/prior)**h * ((1-q)/(1-prior))**(m-h)
        squared += (h*((1-prior)**2-(1-q)**2)+(m-h)*(prior**2-q**2))/n
    return tuple(map(observe, range(4))), score, squared, forecast


def compare(m, a, b, low, high):
    p, e, s, u = measures(m, a)
    q, f, t, v = measures(m, b)
    require(p[:3] == q[:3] and p[3][1] == q[3][1])
    require(low < e*100 < low+1 and high < f*100 < high+1)
    print("counts", m, a, b, "products", e, f, "nats", log(e)/sum(m), log(f)/sum(m))
    return s, t, u, v


def gains():
    a, b = (9,8,1,16,1,10), (16,1,1,9,8,10)
    s, t, u, v = compare((17,)*6, a, b, 93, 107)
    require(s == t == F(5, 13872))
    for h, union in ((a,u), (b,v)):
        require(tuple(2*k > 17 for k in h) == (True,False,False,True,False,True))
        require(sum(min(k,17-k) for k in h) == 26)
        require(union == [((18,27)[i//3]+(25,9,11)[i%3]-k,68) for i,k in enumerate(h)])
        print("union", union)
    require(sum(k*s for k,s in zip((3,9,12),(25,9,11))) == 16*18)
    require(sum((3,9,12))*34 == 16*51)
    compare((6,8,3,6,8,0), (1,2,2,2,1,0), (2,1,2,1,2,0), 100, 99)
    p, e, _, _ = measures((6,3,3,6), (0,2,2,2))
    q, f, _, _ = measures((6,3,3,6), (2,0,0,4))
    require(p[:3] == q[:3] and p[3][1] == q[3][1])
    require(e == F(88209,250000) and f == F(531441,1638400))
    p, e, _, _ = measures((18,20,10,8), (5,9,3,1))
    q, f, _, _ = measures((18,20,10,8), (7,7,1,3))
    require(p[:3] == q[:3] and p[3][1] != q[3][1] and e < 1 < f)
    require(sorted(c for s,m in p[3][0] for c in (s,m-s)) ==
            sorted(c for s,m in q[3][0] for c in (s,m-s)))
    p, e, _, _ = measures((1,3,3,0), (1,0,1,0))
    q, f, _, _ = measures((3,1,1,2), (1,0,1,0))
    require(p[:3] == q[:3] and p[3][1] == q[3][1] and e < 1 < f)


def fault_checks():
    rules = pairs = 0
    for m in range(1,5):
        labels = range(2**m)
        for mask in range(1, 2**(2**m-1)):
            groups = [i for i in labels if i and mask & (1 << (i-1))]
            if any(a & b in (a,b) for a,b in combinations(groups,2)):
                continue
            rules += 1
            reports = [{r for r in labels if any((r ^ s) & a == 0 for a in groups)}
                       for s in labels]
            for i,j in product(labels,repeat=2):
                pairs += 1
                require(bool(reports[i] & reports[j]) ==
                        any((i ^ j) & a & b == 0 for a,b in product(groups,repeat=2)))
    require((rules, pairs) == (189,43716))
    print("rules and state pairs", rules, pairs)
    for k in (2,3):
        data = Counter()
        for t,u,i in product(range(2),repeat=3):
            s = (t,t,u if k == 2 else t)
            report = tuple(z ^ int(j == i) for j,z in enumerate(s))
            data[t,report] += 1
        if k == 2:
            require(all(data[0,r] == data[1,r] for _,r in data))
        else:
            require(all((sum(r) >= 2) == t for t,r in data))
    require(Counter((t,t,1-u,u) for t,u in product(range(2),repeat=2)) ==
            Counter((t,t,u,1-u) for t,u in product(range(2),repeat=2)))


def sampling():
    """Compute signed synergy and the two fixed-size confidence intervals."""
    _, ratio, _, matches = measures((1,1,1,1), (0,1,1,0))
    require(ratio == F(2,3)**4 and matches == [(2,3),(1,3),(1,3),(2,3)])
    synergy = log(2) + log(ratio)/4
    for g, expected, left, right in (
        (1, ("0.011926","0.281809"), 0.0058, 0.5695),
        (3, ("0.020656","0.465414"), -0.1778, 0.7531),
    ):
        d = sqrt(g*log(254/0.05)/60000)
        radius = d*(12+log(16/d**2))
        require((f"{d:.6f}", f"{radius:.6f}") == expected)
        require(left < synergy-radius < left+0.0001)
        require(right-0.0001 < synergy+radius < right)
        print("groups", g, "interval in nats", synergy-radius, synergy+radius)


if __name__ == "__main__":
    gains()
    runpy.run_path(str(Path(__file__).with_name("decoding.py")))["check"]()
    fault_checks()
    sampling()
