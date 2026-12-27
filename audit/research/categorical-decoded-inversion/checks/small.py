"""Reproduce the exact counterexample to cutting off small signed means. See SMALL.md."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from math import prod
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
SAMPLE = HERE.parent / "examples"
# A group is numbered by the sum of its bits, in source order.
RULES = ((1,), (2,), (3,), (4,), (5,), (6,), (7,),
         (1, 2), (1, 4), (1, 6), (2, 4), (2, 5), (3, 4),
         (3, 5), (3, 6), (5, 6), (1, 2, 4), (3, 5, 6))


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def verified(path, tag):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == tag, path.name)
    return raw


def table(base, m, change=0):
    if not m:
        return base
    new = tuple((tuple((c,) for c in key), count)
                for key, count in (("1220", m + change), ("1221", 2*m - change)))
    return base + new


def accepts(family, pattern):
    return any(all(bit for bit, weight in zip(pattern, (1, 2, 4), strict=True) if mask & weight)
               for mask in family)


def signed(rows):
    n = sum(c for _, c in rows)
    hit = {rule: {p for p in product((False, True), repeat=3) if accepts(rule, p)}
           for rule in RULES}
    require(len(hit) == len(set(map(frozenset, hit.values()))) == 18, "18 rules")
    total, atom = {}, {}
    for rule in sorted(hit, key=lambda a: -len(hit[a])):
        value = Q(1)
        for q, count in rows:
            same = sum(c for x, c in rows if x[-1] == q[-1])
            matches = [(x, c) for x, c in rows if tuple(a == b for a, b in
                       zip(x[:3], q[:3], strict=True)) in hit[rule]]
            both = sum(c for x, c in matches if x[-1] == q[-1])
            ratio = Q(both*n, same * sum(c for _, c in matches))
            if ratio != 1:
                require(count <= 20, "unexpected huge exponent")
                value *= ratio ** count
        lower = [r for r in hit if hit[r] > hit[rule]]
        total[rule] = value
        atom[rule] = value / prod(atom[r] for r in lower)
    return total, atom


def direct(rows):
    n = sum(c for _, c in rows)
    targets = sum(c for x, c in rows if x[3] == ("1",))
    value = Q(1)
    for query, count in rows:
        mask = [(x, c) for x, c in rows if query[1] == x[1] or query[2] == x[2]]
        t = targets if query[3] == ("1",) else n - targets
        u = sum(c for _, c in mask)
        v = sum(c for x, c in mask if query[3] == x[3])
        require(query[0] == ("1",) and 0 < v <= min(u, t) <= n, "constant first source")
        if count > 20:
            require(v*n == u*t, "large factor is one")
        else:
            value *= (Q(v, u)/Q(t, n)) ** count
    return Q(targets, n), value


def main():
    wire = SAMPLE / "wire.py"
    verified(wire, "de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608")
    reader = runpy.run_path(str(wire))
    base = reader["decode"](verified(SAMPLE / "negative.json",
        "3c3e8c1779c7f30f07dcd75fbc37aca39eb78de0f4d7fbba1d18335c3bdc5c61"))
    old = json.loads(verified(SAMPLE / "checked.json",
        "ed77061160bf1c33825aad4d8307b9b7579cb9f8b151e82de00ff97d5d11d5f3"))
    prior = list(map(Q, old["negative"]["products"]))
    require(len(prior) == 108, "original order")
    results = []
    for m in (0, 1, 7, 10**17):
        rows = table(base, m)
        data = reader["encode"](rows)
        require(reader["decode"](data) == rows, "round trip")
        n = sum(c for _, c in rows)
        require(n == 3*(1+m), "total")
        total, atom = signed(rows)
        for values, start in ((total, 36), (atom, 90)):
            require([values[r] for r in RULES] == prior[start:start+18], "18 signed products")
        require(direct(rows) == (Q(2, 3), Q(9, 16)), "direct count")
        require(total[(1, 2, 4)] == atom[(1, 2, 4)] == 1, "lower rule")
        require(total[(2, 4)] == atom[(2, 4)] == total[(2, 5)] == Q(9, 16), "event")
        require(atom[(2, 5)] == 1, "inversion")
        if not m:
            require(total[(6,)] == Q(27, 4) and atom[(6,)] == Q(4, 3), "AND control")
        if m == 10**17:
            require((Q(16, 9)-1)/n < Q(3, 10**18), "absolute cutoff")
        results.append({"m": m, "n": n, "file": sha256(data).hexdigest(),
                        "signed_atom": str(atom[(2, 4)])})
    changed = table(base, 7, change=1)
    proportion, new = direct(changed)
    exact = Q(4, 5)**2 * Q(8, 9) * Q(64, 63)**8 * Q(104, 105)**13
    require(proportion == Q(15, 24) != Q(2, 3), "target replacement")
    require(new == exact == signed(changed)[1][(2, 4)] and Q(9, 16) < new < 1,
            "changed product with unchanged sign")
    print(json.dumps({"examples": results, "changed": str(new)}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
