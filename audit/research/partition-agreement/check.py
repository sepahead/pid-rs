"""Independent finite checks of the label agreement bound. No samples or random draws."""

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations_with_replacement, permutations
from math import comb, fsum, isfinite, log, prod
from pathlib import Path
import subprocess

SHAPES = {(2, 2): (714, 124), (2, 3): (5004, 402), (3, 3): (48619, 1935)}
EXAMPLES = ((0, 0, 1, 0, 0, 1, 1, 1, 0), (0, 0, 1, 0, 1, 0, 1, 0, 1))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def reject(call, reason):
    try:
        call()
    except ValueError as ex:
        need(str(ex) == reason, "unrelated failure")
        return
    raise ValueError("missed " + reason)


def margins(cells):
    a, b = Counter(), Counter()
    for (i, j), n in cells.items():
        need(type(i) is int and type(j) is int and i >= 0 and j >= 0, "indices")
        need(type(n) is int and n > 0, "positive cells")
        a[i] += n
        b[j] += n
    need(bool(cells), "empty table")
    return a, b


def terms(cells):
    a, b = margins(cells)
    n = sum(a.values())
    parts = [[] for _ in range(4)]
    for (i, j), v in cells.items():
        r, s = a[i], b[j]
        u = r + s - v
        for seq, ratio in zip(
            parts, (n / u, u / r, u / s, r * s / (v * u)), strict=True
        ):
            seq.append(v * log(ratio))
    return [fsum(row) / n for row in parts]


def compare_rust(reader, tables, mode):
    need(mode in ("both", "constant") and tables, "mode or roster")
    payload = "".join(
        k
        + " "
        + mode
        + " "
        + " ".join(f"{i} {j} {v}" for (i, j), v in c.items())
        + "\n"
        for k, c in tables.items()
    )
    run = subprocess.run(
        [reader],
        input=payload,
        capture_output=True,
        text=True,
        timeout=900,
        check=False,
    )
    if run.returncode != 0:
        raise ValueError(f"Rust exit {run.returncode}: {run.stderr[:1200]}")
    need(not run.stderr, "Rust diagnostics")
    data = run.stdout.splitlines()
    need(len(data) == len(tables), "Rust case count")
    worst = 0.0
    for (key, table), line in zip(tables.items(), data, strict=True):
        name, total, support, *values = line.split()
        need(
            key == name
            and int(total) == (2 if mode == "both" else 1)
            and int(support) == len(table),
            "Rust identifiers",
        )
        need(len(values) == 4 and all(isfinite(float(z)) for z in values), "Rust shape")
        for a, b in zip(terms(table), values, strict=True):
            worst = max(worst, abs(a - float(b)))
    need(worst <= 1e-11, "Rust comparison")
    print(
        "Rust:", len(tables), mode, "max absolute mean difference", format(worst, ".6g")
    )


def matching(cells, r, s):
    # First enumerate injections that use every row (including zero-weight cells).
    direct = max(
        sum(cells.get((i, j), 0) for i, j in enumerate(ids))
        for ids in permutations(range(s), r)
    )

    # Then find the heaviest subset of positive cells by recursion, with
    # either endpoint excluding another edge. Unused labels are allowed.
    def search(i, used):
        if i == r:
            return 0
        best = search(i + 1, used)
        for j in range(s):
            if (i, j) in cells and not (used >> j) & 1:
                best = max(best, cells[i, j] + search(i + 1, used | (1 << j)))
        return best

    need(direct == search(0, 0), "matching")
    return direct


def balanced(cells):
    # A component has one edge, or it has two equally weighted edges
    # with a common endpoint. Zero rows or columns are immaterial.
    a, b = margins(cells)
    return all(
        (a[i], b[j]) in ((v, v), (v, 2 * v), (2 * v, v)) for (i, j), v in cells.items()
    )


def certificate(cells, r, s):
    a, b = margins(cells)
    n = sum(a.values())
    need(r <= s and max(a) < r and max(b) < s, "shape")
    errors = n - matching(cells, r, s)
    num = prod((a[i] + b[j] - v) ** (2 * v) for (i, j), v in cells.items())
    den = prod((a[i] * b[j]) ** v for (i, j), v in cells.items())
    vi = F(den, prod(v ** (2 * v) for v in cells.values()))
    ratio = F(num, den)
    need(vi >= ratio >= 4**errors, "coefficient")
    need((ratio == 4**errors) == balanced(cells), "equality")
    need((ratio == 1) == (errors == 0), "interchangeability")
    return ratio, errors, vi


def examples():
    # A review found these small tables by enumeration. Verify the proposed
    # witness directly. The search was exposed and supplies no priority claim.
    a, b = ({divmod(k, 3): n for k, n in enumerate(x) if n} for x in EXAMPLES)
    need(
        margins(a) == margins(b) and sorted(a.values()) == sorted(b.values()),
        "subset entropies",
    )
    need(
        certificate(a, 3, 3) == (16, 2, 16) and certificate(b, 3, 3) == (9, 1, 16),
        "four rows",
    )
    need(9**5 < 4**8 and 2 * 5 > 4 * 2, "two fifths")
    split = {(0, 0): 1, (0, 1): 1}
    need(certificate(split, 1, 2) == (4, 1, 4), "sharp split")
    need(4**4 == 2**8 and 1 - 5 / 8 != 1 - 4 / 8, "equal informative sums")
    reject(lambda: margins({}), "empty table")
    reject(lambda: margins({(0, 1): 0}), "positive cells")
    reject(lambda: margins({(0, 1): True}), "positive cells")
    reject(lambda: margins({(-1, 1): 1}), "indices")
    reject(lambda: certificate(split, 1, 1), "shape")
    print(
        "Four-row pair: products 16 and 9, errors 2 and 1, equal variation product 16"
    )


def controls(reader):
    rows = (
        ("", "no cases"),
        ("x bad\n", "mode"),
        ("x both 0 0\n", "count"),
        ("x both 0 0 0\n", "limits"),
        ("x both 0 0 1 0 0 2\n", "repeated cell"),
        ("x both 0 0 1\nx both 0 2 1\n", "duplicate name"),
    )
    for data, reason in rows:
        p = subprocess.run(
            [reader], input=data, capture_output=True, timeout=10, text=True
        )
        need(
            p.returncode != 0 and reason in p.stderr and "panicked" in p.stderr, reason
        )
    print("Rust refusals", len(rows))


def study(reader):
    digest = sha256()
    total = 0
    weight = 0
    for (r, s), (cases, equality) in SHAPES.items():
        tables = {}
        tight = 0
        for n in range(1, 10):
            for positions in combinations_with_replacement(range(r * s), n):
                cells = Counter(divmod(k, s) for k in positions)
                v, e, w = certificate(cells, r, s)
                digest.update(f"{r}{s} {positions} {v} {e} {w}\n".encode())
                tight += int(v == 4**e)
                weight += len(cells)
                tables[str(len(tables))] = cells
        need(
            comb(9 + r * s, r * s) - 1 == cases == len(tables) and tight == equality,
            "roster",
        )
        total += len(tables)
        print(r, s, len(tables), tight, flush=True)
        compare_rust(reader, tables, "both")
    need(total == 54337, "all tables")
    print(total, "tables", weight, "positive cells per target", digest.hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reader", type=Path)
    exe = parser.parse_args().reader.resolve(strict=True)
    examples()
    controls(exe)
    study(exe)
