"""Exact integer checks for small categorical laws. See PLAN.md."""

from ast import literal_eval
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
EXPECTED = {
    # Monotone including constants, admissible, forward nonzeros, inverse nonzeros
    2: (6, 4, 9, 9),
    3: (20, 18, 129, 65),
    4: (168, 166, 7246, 1417),
}
SPECIAL = ("revealing", "negative", "uneven", "copy")
WRITTEN = (
    ("000", "001", "000", "001"),
    ("111", "011", "101", "110"),
    ("000", "001", "000", "000"),
    ("01", "01", "01", "01"),
)
E = {1: (0, 0), 2: (1, 0), 3: (0, 1)}


def need(test, reason):
    if not test:
        raise ValueError(reason)


def reject(reason, call, *args):
    try:
        call(*args)
    except ValueError as err:
        need(str(err) == reason, f"expected {reason}, got {err}")
    else:
        raise ValueError("missed rejection: " + reason)


def read(path, tag):
    raw = (HERE / path).read_bytes()
    need(sha256(raw).hexdigest() == tag, path)
    return raw.decode("utf-8")


def all_tables(n):
    # Check every one-bit cover. All other inclusions follow by transitivity.
    size = 1 << n
    edges = [(x, x | (1 << b)) for x in range(size)
             for b in range(n) if x & (1 << b) == 0]
    return [frozenset(x for x in range(size) if t >> x & 1)
            for t in range(1 << size)
            if all((t >> x & 1) <= (t >> y & 1) for x, y in edges)]


def families(n):
    # Separately enumerate all families. Do not start with the answer tables.
    masks = range(1, 1 << n)
    return [row for length in range(1, len(masks) + 1)
            for row in combinations(masks, length)
            if all(a & b not in (a, b) for a, b in combinations(row, 2))]


def minimal(accepted):
    return tuple(sorted(x for x in accepted if all(x == y or x & y != y for y in accepted)))


def row_keys(n, rows, wanted):
    need(all(row and all(type(t) is int and 0 < t < (1 << n) for t in row)
             and row == tuple(sorted(set(row))) for row in rows), "invalid group")
    need(len(set(rows)) == len(rows), "duplicate family")
    need(set(rows) == set(wanted), "incomplete families")


def inclusion_exclusion(x, y):
    # Only subsets of the maximal rejected patterns can give a nonzero entry.
    if not x <= y:
        return 0
    d = y - x
    if any(a & b in (a, b) for a, b in combinations(d, 2)):
        return 0
    return (-1) ** len(d)


def lower(a, b):
    # Group form of a <= b. A column in an incidence row is a contributor.
    return all(any(x & y == x for x in a) for y in b)


def sparse(row):
    return tuple((j, k) for j, k in enumerate(row) if k)


def coefficients(a, b, reason):
    need(len(a) == len(b) and all(v == w for v, w in zip(a, b, strict=True)), reason)


def identity(left, right):
    cols = list(zip(*right, strict=True))
    for i, row in enumerate(left):
        terms = sparse(row)
        for j, col in enumerate(cols):
            need(sum(k * col[l] for l, k in terms) == int(i == j), "identity")


def powers(n, z, inv):
    # At round zero all entries are zero. Every round reads the prior round.
    m = len(z)
    eye = [[int(i == j) for j in range(m)] for i in range(m)]
    below = [[j for j, c in enumerate(row) if j != i and c] for i, row in enumerate(z)]
    cur = [[0] * m for _ in range(m)]
    for _ in range((1 << n) - 1):
        prev = cur
        cur = [[eye[i][j] - sum(prev[k][j] for k in below[i])
                for j in range(m)] for i in range(m)]
    coefficients(cur, inv, "rounds")
    return [(i, j, prev[i][j] - cur[i][j]) for i in range(m) for j in range(m)
            if prev[i][j] != cur[i][j]]


class Rules:
    def __init__(self, n):
        self.n = n
        raw = all_tables(n)
        old = all_tables(n - 1)
        split = {a | {p + (1 << (n - 1)) for p in b}
                 for a in old for b in old if a <= b}
        need(split == set(raw), "split count")
        truth = {minimal(t): t for t in raw if t and 0 not in t}
        rows = families(n)
        row_keys(n, rows, truth)
        need(len(truth) == len(raw) - 2, "constant exclusions")
        ordered = [truth[row] for row in rows]
        masks = range(1 << n)
        for row, t in zip(rows, ordered, strict=True):
            need({a for a in masks if any(x & a == x for x in row)} == t, "event")
        self.rows = rows
        self.truth = ordered
        self.z = [[int(x <= y) for y in ordered] for x in ordered]
        coefficients(self.z, [[int(lower(a, b)) for a in rows] for b in rows], "order")
        self.inv = [[inclusion_exclusion(x, y) for y in ordered] for x in ordered]
        self.minus = [sparse(row) for row in self.inv]
        self.add = [tuple(j for j, k in sparse(row)) for row in self.z]
        identity(self.z, self.inv)
        identity(self.inv, self.z)
        self.short = powers(n, self.z, self.inv)
        top, bottom = rows.index(((1 << n) - 1,)), rows.index(tuple(1 << i for i in range(n)))
        need(self.short == [(top, bottom, {2: -2, 3: -48, 4: -1680384}[n])], "short recurrence")
        self.counts = (len(raw), len(rows), sum(map(len, self.add)), sum(map(len, self.minus)))
        need(self.counts == EXPECTED[n], "totals")
        need(all(c in (-1, 1) for r in self.minus for _, c in r), "coefficient")

    def index(self, rows):
        row_keys(self.n, rows, self.rows)
        return [self.rows.index(row) for row in rows]

    def summary(self):
        return {
            "monotone_nodes_forward_inverse": self.counts,
            "short_minus_full": self.short,
            "positive_negative": [sum(k == t for r in self.minus for _, k in r)
                                  for t in (1, -1)],
            "groups": self.rows,
            "forward": self.add,
            "inverse": self.minus,
        }


def literals(text, name):
    lines = text.split("def " + name + " ", 1)[1].split("match i.val with\n", 1)[1]
    result = []
    for line in lines.splitlines()[:18]:
        key, value = line.strip().split(" => ")
        need(key == "| " + (str(len(result)) if len(result) < 17 else "_"), "index in " + name)
        row = literal_eval(value.replace("true", "True").replace("false", "False"))
        need(type(row) is list, "row in " + name)
        result.append(tuple(row))
    need(len(result) == 18, "literal count")
    return result


def compare_lean(g):
    prefix = "../stock/prerequisite/"
    masks = read(prefix + "RegistryData.lean",
                 "8be251ddd8fc6ac3706f174dae53203990308fe6e7480fa3d961da99dd19a79a")
    dense = read(prefix + "A2Rows.lean",
                 "d77f3d917228dd151d0129200fdff00c69add2172fbd34c4e22104c86f0408ea")
    rows = literals(masks, "registryMasks")
    need(rows == g.rows, "Lean family order")
    for name, matrix in [("zeta", g.z), ("mobius", g.inv)]:
        for i, r in enumerate(literals(dense, name)):
            need(all(type(b) is bool and type(j) is int and 0 <= j < 18 for b, j in r),
                 "term in " + name)
            need(r == tuple((k > 0, j) for j, k in sparse(matrix[i])), "Lean " + name)


def restricted(word):
    return word[0] == 0 and all(x <= 1 + max(word[:i]) for i, x in enumerate(word) if i)


def cases(n):
    for size, count in [(1, 1), (2, 2), (3, 5)]:
        words = ["".join(map(str, w)) for w in product(range(size), repeat=size) if restricted(w)]
        need(len(words) == count, "column count")
        yield from product(words, repeat=n + 1)
    if n == 3:
        yield from WRITTEN


def subtract(a, b):
    return a[0] - b[0], a[1] - b[1]


def grouped(columns):
    return Counter("".join(row) for row in zip(*columns, strict=True))


def factor_counts(query, table):
    """Agreement pattern and observed-target agreement for each occupied key."""
    return [(sum(1 << j for j, (a, b) in enumerate(zip(query[:-1], key[:-1], strict=True))
                 if a == b), query[-1] == key[-1], count)
            for key, count in table.items()]


def matches(record, g):
    n = sum(c for _, _, c in record)
    b = sum(c for _, same, c in record if same)
    out = []
    for truth in g.truth:
        u = sum(c for pat, _, c in record if pat in truth)
        v = sum(c for pat, same, c in record if same and pat in truth)
        need(0 < v <= min(u, b) and max(u, b) <= n <= 3, "positive counts")
        out.append((n, u, b, v))
    return out


def invert(g, entries):
    atoms = []
    for coeff in g.minus:
        a = b = c = d = 0
        for j, k in coeff:
            (u, v), (x, y) = entries[j]
            a += k*u
            b += k*v
            c += k*x
            d += k*y
        atoms.append(((a, b), (c, d)))
    for i, row in enumerate(g.add):
        a = b = c = d = 0
        for j in row:
            (u, v), (x, y) = atoms[j]
            a += u
            b += v
            c += x
            d += y
        need(((a, b), (c, d)) == entries[i], "reconstruction")
    return atoms


def reference(columns, g):
    table = grouped(columns)
    need(len(columns) == g.n + 1, "source count")
    aggregate = [[0] * 4 for _ in g.rows]
    for key, count in table.items():
        cell = matches(factor_counts(key, table), g)
        entries = [(subtract(E[n], E[u]), subtract(E[b], E[v])) for n, u, b, v in cell]
        for j, ((a, b), (c, d)) in enumerate(entries):
            x = aggregate[j]
            x[0] += count * a
            x[1] += count * b
            x[2] += count * c
            x[3] += count * d
        yield key, count, 1, entries, invert(g, entries)
    entries = [((a, b), (c, d)) for a, b, c, d in aggregate]
    yield None, 0, sum(table.values()), entries, invert(g, entries)


@lru_cache(maxsize=None)
def fraction(pair):
    return Q(2)**pair[0] * Q(3)**pair[1]


@lru_cache(maxsize=None)
def logarithm(pair, n):
    # Decide exact signs with integers. Numerical comparisons use the rounded reference.
    f = fraction(pair)
    with localcontext() as ctx:
        ctx.prec = 72
        val = ((D(f.numerator) / D(f.denominator)).ln()) / D(n)
        need((val == 0) == (pair == (0, 0)) and (val > 0) == (f > 1), "reference sign")
        return val


def flat(entries):
    return [str(fraction(x)) for part in range(3)
            for a, b in entries for x in ((a, b, subtract(a, b))[part],)]


def subject(a, b):
    return str(fraction(a)), str(fraction(b)), str(fraction(subtract(a, b)))


def examples(g):
    checked = json.loads(read("../examples/checked.json",
                          "ed77061160bf1c33825aad4d8307b9b7579cb9f8b151e82de00ff97d5d11d5f3"))
    need(set(checked) == set(SPECIAL), "examples")
    out = {}
    for case, columns in zip(SPECIAL, WRITTEN, strict=True):
        fixture = json.loads((HERE / "../examples" / (case + ".json")).read_bytes())
        table = grouped(columns)
        need(fixture["sources"] == 3 and fixture["units"] == "nats", "fixture type")
        need(fixture["rows"] == [{"source_states": [[x] for x in s[:-1]], "target_state": [s[-1]],
                                  "count": str(c)} for s, c in sorted(table.items())], "fixture rows")
        *local, (_, _, n, cum, atoms) = reference(columns, g)
        need(n == checked[case]["N"] and len(local) == len(table), "total")
        products = flat(cum) + flat(atoms)
        need(products == checked[case]["products"] and len(products) == 108, "example products")
        out[case] = {
            "rows": table,
            "counts": {key: matches(factor_counts(key, table), g) for key in table},
            "cumulative": [subject(a, b) for a, b in cum],
            "atom": [subject(a, b) for a, b in atoms],
        }
    check_example(out["revealing"], g.rows)
    i = g.rows.index((2, 4))
    need(out["negative"]["atom"][i] == ("9/4", "4", "9/16"), "negative example")
    return out


def check_example(record, groups):
    for i, row in enumerate(groups):
        need(record["cumulative"][i][2] == ("27/4" if all(mask & 2 for mask in row) else "1"),
             "middle cumulative")
        need(record["atom"][i][2] == ("27/4" if row == (2,) else "1"), "middle atom")


def review(g, example):
    permuted = g.rows.copy()
    permuted[1], permuted[2] = permuted[2], permuted[1]
    need(g.index(permuted) != list(range(len(permuted))), "permuted labels")
    reject("duplicate family", g.index, g.rows[:-1]+[g.rows[0]])
    reject("incomplete families", g.index, g.rows[:-1])
    reject("invalid group", g.index, g.rows[:-1]+[(0,)])
    reject("invalid group", g.index, g.rows[:-1]+[(8,)])
    reject("invalid group", g.index, g.rows[:-1]+[(True,)])
    reject("invalid group", g.index, g.rows[:-1]+[(2, 2)])
    reject("invalid group", g.index, g.rows[:-1]+[(2, 1)])
    reject("order", coefficients, [list(v) for v in zip(*g.z, strict=True)], g.z, "order")
    wrong = [r[:] for r in g.inv]
    wrong[0][0] *= -1
    reject("coefficient", coefficients, wrong, g.inv, "coefficient")
    reject("identity", identity, g.z, wrong)
    error = dict(example, atom=example["atom"][:])
    error["atom"][1], error["atom"][2] = error["atom"][2], error["atom"][1]
    reject("middle atom", check_example, error, g.rows)


def main():
    read("PLAN.md", "efe699af037ca65c71936b9f667b319067fe3a1848927b921c785d39800e367a")
    models = {n: Rules(n) for n in EXPECTED}
    compare_lean(models[3])
    cases3 = examples(models[3])
    review(models[3], cases3["revealing"])
    print(json.dumps({"matrices": {n: g.summary() for n, g in models.items()},
                      "examples": cases3}, sort_keys=True, separators=(",", ":"), allow_nan=False))


if __name__ == "__main__":
    main()
