"""Read the actual Rust traces. Compare by group and observed label, in nats."""

from collections import Counter
from functools import lru_cache
from hashlib import sha256
from io import StringIO
import json
from math import fsum, isfinite
from pathlib import Path
import struct
import sys


HERE = Path(__file__).resolve().parent
if sha256((HERE / "reference.py").read_bytes()).hexdigest() != (
        "016f44460b021ea54c730abed992a61890ec66015c29c905d9602342c3392a6a"):
    raise ValueError("reference implementation changed")
sys.path.insert(0, str(HERE))
import reference as ref

need, reject = ref.need, ref.reject
TOL = 1e-12
BLOCKS = ("s2", "g2", "s3", "g3", "g4")


def line(src, token):
    row = src.readline()
    need(row.endswith("\n") and row.rstrip("\n").split(" ", 1)[0] == token, "expected " + token)
    return row[:-1].split(" ")[1:]


def padded(text, fixed):
    t = tuple(map(int, text.split(",")))
    if fixed:
        need(len(t) == 3, "padding width")
        while t and t[-1] == 0:
            t = t[:-1]
    return t


def matrices(src, g, block):
    title, *labels = line(src, "R")
    need(title == block, "registry name")
    rows = [padded(t, block == "s3") for t in labels]
    perm = g.index(rows)
    m = len(perm)
    order = list(map(int, line(src, "T")))
    need(sorted(order) == list(range(m)), "topology keys")
    rank = {key: i for i, key in enumerate(order)}
    for i, ri in enumerate(perm):
        row = [g.z[ri][rj] for rj in perm]
        if block != "s2":
            need(line(src, "Z") == ["".join(map(str, row))], "Rust order")
        need(all(not flag or rank[j] <= rank[i] for j, flag in enumerate(row)), "topology")
    for k in range(m + 1):
        col, *items = line(src, "V")
        need(col == str(k) and len(items) == m, "basis coverage")
        if k < m:
            want = [g.inv[ri][perm[k]] for ri in perm]
        else:
            want = [sum(g.inv[ri][rj] * ((-1)**j) * (j+1) for j, rj in enumerate(perm))
                    for ri in perm]
        need([int(s) for s in items] == want, "Rust coefficient")
    return perm


@lru_cache(maxsize=16384)
def values(bits):
    need(len(bits) == 48, "atom width")
    a, b, d = struct.unpack(">ddd", bytes.fromhex(bits))
    need(isfinite(a) and isfinite(b) and isfinite(d), "nonfinite")
    need(d == a - b, "signed subtraction")
    return a, b, d


@lru_cache(maxsize=None)
def target(n, a, b):
    d = ref.subtract(a, b)
    return (float(ref.logarithm(a, n)), float(ref.logarithm(b, n)),
            float(ref.logarithm(d, n)))


def empty():
    return {"terms": 0, "max_error": [0.0, 0.0, 0.0], "exact_zeros": 0,
            "nonzero_at_zero": 0, "negative_at_zero": 0, "positive_at_zero": 0,
            "largest_residue": 0.0, "nonzero_sign_errors": 0}


def compare(obs, want, stats, where):
    # The sign of want[2] is checked against an exact fraction in reference.logarithm.
    for i, (actual, truth) in enumerate(zip(obs, want, strict=True)):
        err = abs(actual - truth)
        if err > stats["max_error"][i]:
            stats["max_error"][i] = err
        if not (isfinite(err) and err <= TOL):
            raise ValueError("error in " + where)
    stats["terms"] += 1
    d, t = obs[2], want[2]
    if t:
        if not (d * t > 0):
            stats["nonzero_sign_errors"] += 1
            raise ValueError("nonzero sign in " + where)
    else:
        stats["exact_zeros"] += 1
        if d:
            stats["nonzero_at_zero"] += 1
            key = "negative_at_zero" if d < 0 else "positive_at_zero"
            stats[key] += 1
            stats["largest_residue"] = max(abs(d), stats["largest_residue"])


def check_values(bits, n, cum, atoms, g, perm, stats, name):
    need(len(bits) == len(g.rows), "atom count")
    observed = [None] * len(perm)
    for i, token in zip(perm, bits, strict=True):
        observed[i] = values(token)
    part, total = stats[name + "_atom"], stats[name + "_sum"]
    for i, x in enumerate(observed):
        compare(x, target(n, *atoms[i]), part, "atom")
        p = g.add[i]
        summed = (fsum(observed[j][0] for j in p),
                  fsum(observed[j][1] for j in p),
                  fsum(observed[j][2] for j in p))
        compare(summed, target(n, *cum[i]), total, "sum")


def check_case(src, cols, g, perm, stats):
    need(tuple(line(src, "C")) == cols, "case columns")
    table = ref.grouped(cols)
    points = {}
    for _ in table:
        key, count, bits, *row = line(src, "P")
        need(key in table and key not in points, "pointwise label")
        need(count == str(table[key]), "multiplicity")
        freq, = struct.unpack(">d", bytes.fromhex(bits))
        need(freq == int(count)/len(cols[0]), "probability")
        points[key] = row
    need(set(points) == set(table), "pointwise keys")
    aggregate = line(src, "A")
    for key, count, n, cum, atoms in ref.reference(cols, g):
        if key is not None:
            need(count == table[key], "reference multiplicity")
            check_values(points[key], n, cum, atoms, g, perm, stats, "local")
        else:
            check_values(aggregate, n, cum, atoms, g, perm, stats, "mean")
    return len(table)


def block_check(src, g, block):
    perm = matrices(src, g, block)
    total = sum(v**(g.n+1) for v in (1, 2, 5))
    extra = len(ref.SPECIAL) if g.n == 3 else 0
    size = len(g.rows)
    stats = {part+"_"+stage: empty() for part in ("local","mean") for stage in ("atom","sum")}
    keys = seen = 0
    for cols in ref.cases(g.n):
        keys += check_case(src, cols, g, perm, stats)
        seen += 1
    need(seen == total + extra, "case coverage")
    need(line(src, "E") == [], "end of block")
    for stage in ("atom", "sum"):
        need(stats["local_"+stage]["terms"] == keys * size and
             stats["mean_"+stage]["terms"] == seen * size, "entry coverage")
    return {"cases": total, "extra": extra, "occupied": keys, "rust_to_reference": perm,
            "basis": size, "component_comparisons": 6*size*(keys + seen), **stats}


def inspect(src, models):
    out = {}
    for block in BLOCKS:
        out[block] = block_check(src, models[int(block[1])], block)
    need(src.read() == "", "trailing bytes")
    return out


def hostile(data, g):
    # Extract the first two small blocks from a successful full trace.
    def exercise(raw):
        f = StringIO(raw)
        for block in ("s2", "g2"):
            block_check(f, g, block)
        need(f.read() == "", "trailing bytes")

    lines = data.splitlines(keepends=True)
    exercise(data)
    failed = []

    def challenge(pos, replacement, reason):
        changed = lines.copy()
        changed[pos] = replacement
        need(changed != lines, "empty alteration")
        reject(reason, exercise, "".join(changed))
        failed.append(reason)

    # Delete one basis column and retain its successor to test the missing label.
    need(lines[2].startswith("V 0 "), "first vector")
    challenge(2, "", "basis coverage")
    challenge(2, "V 0 -1 0 -1 0\n", "Rust coefficient")
    challenge(0, "R s2 1 1 3 1,2\n", "duplicate family")
    challenge(0, "R s2 1 2 3\n", "incomplete families")
    challenge(0, "R s2 1 2 4 1,2\n", "invalid group")
    challenge(0, "R s2 2 1 3 1,2\n", "error in atom")
    challenge(1, "T 0 1 2 3\n", "topology")
    start = next(i for i, t in enumerate(lines) if t.startswith("R g2 "))
    z = [r.split()[1] for r in lines[start+2:start+6]]
    transpose = "".join("Z " + "".join(col) + "\n" for col in zip(*z, strict=True))
    reject("Rust order", exercise, "".join(lines[:start+2]) + transpose + "".join(lines[start+6:]))
    failed.append("transposed Rust order")
    first = next(i for i, t in enumerate(lines) if t.startswith("C "))
    second = next(i for i, t in enumerate(lines) if i > first and t.startswith("C "))
    reject("case columns", exercise, "".join(lines[:first]+lines[second:]))
    failed.append("missing case")
    p = first + 1
    pieces = lines[p].split()
    need(pieces[0] == "P", "first point")
    challenge(p, " ".join(pieces[:2] + ["2"] + pieces[3:]) + "\n", "multiplicity")
    challenge(p, " ".join(pieces[:4] + ["7ff8000000000000"+pieces[4][16:]] + pieces[5:]) + "\n",
              "nonfinite")
    challenge(p, " ".join(pieces[:4] + [pieces[4][:32]+"3ff0000000000000"] + pieces[5:]) + "\n",
              "signed subtraction")
    for pos, t in enumerate(lines):
        if not t.startswith("A "):
            continue
        chunks = t.split()
        flipped = False
        for j in range(1, len(chunks)):
            a, b, d = values(chunks[j])
            if abs(d) > 0.1:
                chunks[j] = struct.pack(">ddd", b, a, -d).hex()
                flipped = True
                break
        if flipped:
            challenge(pos, " ".join(chunks)+"\n", "error in atom")
            break
    else:
        raise ValueError("no changed sign")
    reject("padding width", padded, "1,0", True)
    failed.append("padding width")
    reject("trailing bytes", exercise, data + "E\n")
    failed.append("trailing bytes")
    need(len(failed) == 15, "control roster")
    return failed


def main(path):
    ref.read("PLAN.md", "efe699af037ca65c71936b9f667b319067fe3a1848927b921c785d39800e367a")
    models = {n: ref.Rules(n) for n in ref.EXPECTED}
    ref.compare_lean(models[3])
    cases = ref.examples(models[3])
    ref.review(models[3], cases["revealing"])
    # Hash and parse the same bytes. Retain the complete traces in the run directory.
    raw = path.read_bytes()
    need(b"\r" not in raw and raw.endswith(b"E\n"), "trace framing")
    test_end = raw.index(b"R s3 ")
    controls = hostile(raw[:test_end].decode("ascii"), models[2])
    with StringIO(raw.decode("ascii")) as src:
        observed = inspect(src, models)
    print(json.dumps({"bytes": len(raw), "sha256": sha256(raw).hexdigest(),
                      "adverse": controls, "results": observed},
                     indent=2, allow_nan=False, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("use one trace from launch.py")
    main(Path(sys.argv[1]))
