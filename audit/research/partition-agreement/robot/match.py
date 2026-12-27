"""Compute matching and both optimal lookup errors. Read two fixed text members only."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
from itertools import permutations
import json
from math import floor
from pathlib import Path
import re
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
PLAN = "ae6649c255428c2dd4e04602b702a17e5579b4323d49baf98b42ef66416f065d"
SOURCE = "34e112b870fc01f6c45857924f79d3e351504e64a3f46711a411899aa7d5b9a8"
EXAMPLES = (("AABC", "7789"), ("AABC", "7799"), ("AABC", "7894"), ("ABCD", "DABC"), ("ABCD", "EFGH"))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def reject(reason, call, *args):
    try:
        call(*args)
    except ValueError as exc:
        need(str(exc) == reason, "different diagnostic " + str(exc))
    else:
        raise ValueError("missed rejection " + reason)


def parse(blob, labels):
    rows = []
    for block in re.split(rb"\n\n+", blob.rstrip(b"\n")):
        name, *seq = block.decode("ascii").splitlines()
        need(name in labels, "class")
        need(len(seq) == 15 and all(re.fullmatch(r"(\t-?[0-9]+){6}", line) for line in seq), "shape")
        rows.append((name, tuple(int(z) for line in seq for z in line.split())))
    need(len(rows) == 47 and {a for a, _ in rows} == set(labels), "records")
    return rows


def read(path):
    need(sha256((HERE / "PLAN.md").read_bytes()).hexdigest() == PLAN, "plan")
    manifest = (HERE / "../../robot-wrist-slope-signs/sources.json").read_bytes()
    need(sha256(manifest).hexdigest() == SOURCE, "source manifest")
    src = json.loads(manifest)
    raw = path.read_bytes()
    need(len(raw) == src["archive_bytes"] and sha256(raw).hexdigest() == src["archive_sha256"], "archive")
    texts, labels = [], []
    with ZipFile(BytesIO(raw)) as archive:
        for i in (2, 3):
            meta = src["tasks"][i - 1]
            name = f"lp{i}.data"
            need(meta["name"] == name and archive.namelist().count(name) == 1, "member")
            need(archive.getinfo(name).file_size == meta["bytes"], "member size")
            content = archive.read(name)
            need(sha256(content).hexdigest() == meta["sha256"], "member hash")
            texts.append(content)
            labels.append(meta["labels"])
    return texts, labels


def table(left, right, names):
    pairs = list(zip(left, right, strict=True))
    t = [[pairs.count((x, y)) for y in names[1]] for x in names[0]]
    need(sum(map(sum, t)) == len(left), "total")
    return t


def align(a, b, names):
    need(len(a) == len(b) == 47, "records")
    need(all(r[1] == s[1] for r, s in zip(a, b, strict=True)), "positions")
    for rows in (a, b):
        traces = [z for _, z in rows]
        repeated = [i + 1 for i, t in enumerate(traces) if traces.count(t) > 1]
        need(len(set(traces)) == 46 and repeated == [45, 46], "repeated")
    x = [v for v, _ in a]
    y = [v for v, _ in b]
    shifted = y[:]
    shifted[44], shifted[45] = shifted[45], shifted[44]
    return [table(x, labels, names) for labels in (y, shifted)]


def score(t, p):
    need(len(p) == len(t[0]) and all(0 <= i < len(t) for i in p) and len(set(p)) == len(p), "injection")
    return sum(t[i][j] for j, i in enumerate(p))


def count_cap(q, total):
    need(q >= 1, "log product")
    # e * total is an integer. Include equality with a power of four.
    return max(a for a in range(total + 1) if 4**a <= q)


def summary(t):
    m, n = len(t), len(t[0])
    need(m >= n and n > 0 and all(len(r) == n and all(type(x) is int and x >= 0 for x in r)
                                for r in t), "matrix")
    trans = list(zip(*t, strict=True))
    a, b = list(map(sum, t)), list(map(sum, trans))
    need(min(a + b) > 0, "support")
    total = sum(a)
    x, y, v = F(1), F(1), F(1)
    frac = F(0)
    for i, row in enumerate(t):
        for j, c in enumerate(row):
            if c:
                u = a[i] + b[j] - c
                x *= F(u, a[i]) ** c
                y *= F(u, b[j]) ** c
                v *= F(a[i] * b[j], c * c) ** c
                frac += F(c * c, max(a[i], b[j]))
    d = x * y
    need(d <= v, "entropy comparison")
    totals = {p: score(t, p) for p in permutations(range(m), n)}
    ranks = sorted(set(totals.values()), reverse=True)
    opt = [list(p) for p, k in totals.items() if k == ranks[0]]
    optimum = total - ranks[0]
    sorted_floor = total - sum(min(s, z) for s, z in
                               zip(sorted(a), sorted(b + [0] * (m - n)), strict=True))
    caps = {"informative": count_cap(d, total), "conditional": count_cap(v, total),
            "fractional": floor(total - frac)}
    need(0 <= sorted_floor <= optimum <= min(caps.values()), "limits")
    with localcontext() as ctx:
        ctx.prec = 72
        nats = {k: format((D(q.numerator).ln() - D(q.denominator).ln()) / total, ".16f")
                for k, q in zip(("row", "column", "D", "V"), (x, y, d, v), strict=True)}
    return {"counts": t, "errors": optimum, "full_matchings": len(totals), "optimal_rows_by_column": opt,
            "second_kept": ranks[1] if len(ranks) > 1 else None, "rows": a, "columns": b,
            "row_to_column_errors": total - sum(map(max, t)), "column_to_row_errors": total - sum(map(max, trans)),
            "always_one_row_errors": total - max(a), "always_one_column_errors": total - max(b),
            "minimum_errors_from_margins": sorted_floor, "maximum_errors": caps,
            "products": list(map(str, (x, y, d, v))), "fractional_kept": str(frac), "nats": nats}


def toy(x, y):
    names = [list(dict.fromkeys(word)) for word in (x, y)]
    if len(names[0]) >= len(names[1]):
        t = summary(table(x, y, names))
        a, b = t["row_to_column_errors"], t["column_to_row_errors"]
        p = t["products"][:2]
    else:
        t = summary(table(y, x, names[::-1]))
        b, a = t["row_to_column_errors"], t["column_to_row_errors"]
        p = t["products"][1::-1]
    return {"x": x, "y": y, "errors": t["errors"], "x_to_y": a, "y_to_x": b, "products": p,
            "literal_errors": sum(z != w for z, w in zip(x, y, strict=True)) if x == "ABCD" else None}


def result(inputs):
    blobs, names = inputs
    a, b = (parse(z, n) for z, n in zip(blobs, names, strict=True))
    main, alt = align(a, b, names)
    values = [summary(t) for t in (main, alt)]
    for v in values:
        need(v["rows"] == [20, 6, 7, 5, 9] and v["columns"] == [20, 9, 15, 3], "margins")
        need(v["full_matchings"] == 120, "complete search")
    reject("class", parse, b"wrong\n" + blobs[0].split(b"\n", 1)[1], names[0])
    reject("shape", parse, blobs[0].replace(b"\t", b" ", 1), names[0])
    reject("positions", align, [(a[0][0], (a[0][1][0] + 1,) + a[0][1][1:])] + a[1:], b, names)
    reject("positions", align, a, b[1:] + b[:1], names)
    reject("repeated", align, [a[1]] + a[1:], [b[1]] + b[1:], names)
    reject("injection", score, main, (0, 0, 1, 2))
    reject("matrix", summary, [main[0][1:]] + main[1:])
    need(count_cap(F(4), 4) == 1 and count_cap(F(399, 100), 4) == 0, "equality")
    examples = [toy(x, y) for x, y in EXAMPLES]
    need([z["errors"] for z in examples] == [0, 1, 1, 0, 0], "renaming")
    need((1 - F(1, 4))**2 > F(1, 2), "exponential is larger")
    return {"archive_sha256": "cdfbe0b260f4a21c5249fe0da4b1baf4041959663a9182253885ee1f41a4568e",
            "labels": names, "repeated_labels": [[z[0] for z in pair[44:46]] for pair in (a, b)],
            "ordered": values[0], "exchanged": values[1], "examples": examples}


if __name__ == "__main__":
    print(json.dumps(result(read(Path(sys.argv[1]))), sort_keys=True, indent=2))
