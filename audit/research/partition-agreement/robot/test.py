"""Verify retained calculations and, given a binary path, compare the eight tables to pid-core."""
from fractions import Fraction as F
from hashlib import sha256
import json
from math import isfinite, log
from pathlib import Path
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def pinned(where, identity):
    data = (HERE / where).read_bytes()
    need(sha256(data).hexdigest() == identity, where + " identity")
    return data


def prepare():
    pinned("APPLICATION.md", "48c446dd89060e9319c9efcced483bdbfc31f8db87d143abcd3e01a6176d9e35")
    pinned("../read.rs", "04daace1ceed0ab581590f34e75e234ad3633bc52e30fb3cfa4488d9f2e31968")
    pinned("../check.py", "4d44a5ed4a4a11c9ab6295c8470a9f061ce78b1713a12dba1af97a64e9fb135d")
    data = json.loads(pinned("counts.json", "7519ab28fa5b9a6aa2903056e121bc8c210bf16c3a2b668dbf27a1747e7f96e0"))
    match = runpy.run_path(str(HERE / "match.py"))
    recount = runpy.run_path(str(HERE / "recount.py"))
    recount["examples"](data["examples"])
    out = {}
    for key in ("ordered", "exchanged"):
        record = data[key]
        table = record["counts"]
        need(record == match["summary"](table), "saved " + key)
        left, right = zip(*[(i, j) for i, row in enumerate(table) for j, c in enumerate(row)
                            for _ in range(c)], strict=True)
        recount["check_table"](record, left, right)
        out[key] = (table, record["products"][:2])
    need(data["ordered"] == data["exchanged"], "duplicate pairing")
    counts = data["ordered"]["counts"]
    need(counts[0] == [20, 0, 0, 0] and all(not row[0] for row in counts[1:]), "separate normal")
    collisions = [row[1:] for row in counts[1:]]
    subset = match["summary"](collisions)
    need(subset["products"] == data["ordered"]["products"] and sum(subset["rows"]) == 27 and
         subset["optimal_rows_by_column"] == [[3, 1, 0]], "collision optimum")
    for record in (data["ordered"], subset):
        need((record["errors"], record["row_to_column_errors"], record["column_to_row_errors"]) ==
             (16, 11, 16), "errors by denominator")
    pairs = data["ordered"]["optimal_rows_by_column"]
    need(pairs == [[0, 4, 2, 1]], "unique full pairing")
    lost = [max(row) - (row[pairs[0].index(i)] if i in pairs[0] else 0)
            for i, row in enumerate(counts)]
    need(lost == [0, 2, 0, 3, 0], "extra errors")
    out["collisions"] = (collisions, subset["products"][:2])
    for k, entry in enumerate(data["examples"]):
        x, y = entry["x"], entry["y"]
        names = [sorted(set(x)), sorted(set(y))]
        out["toy" + str(k)] = (match["table"](x, y, names), entry["products"])
    need(len(out) == 8, "eight tables")
    return out


def binary(path, data):
    terms = runpy.run_path(str(HERE / "../check.py"))["terms"]
    cases = {}
    for key, (table, values) in data.items():
        cells = {(i, j): c for i, row in enumerate(table) for j, c in enumerate(row) if c}
        expected = terms(cells)
        n = sum(cells.values())
        products = [log(F(q)) / n for q in values]
        need(all(abs(v - s) <= 1e-14 for v, s in zip(products, expected[1:3], strict=True)), "unique means")
        cases[key] = (cells, expected, products)
    feed = "".join(name + " both " + " ".join(f"{i} {j} {v}" for (i, j), v in cells.items()) + "\n"
                   for name, (cells, _, _) in cases.items())
    run = subprocess.run([path], input=feed, check=True, capture_output=True, timeout=120, text=True)
    lines = run.stdout.splitlines()
    need(not run.stderr and len(lines) == len(cases) == 8, "reader coverage")
    worst = 0.0
    for (key, (cells, expected, products)), line in zip(cases.items(), lines, strict=True):
        name, trials, support, *words = line.split()
        observed = list(map(float, words))
        need(name == key and trials == "2" and int(support) == len(cells) and
             len(observed) == 4 and all(map(isfinite, observed)), "reader reply")
        for a, b in zip(observed + observed[1:3], expected + products, strict=True):
            worst = max(worst, abs(a - b))
    need(worst <= 1e-11, "Rust comparison")
    print("Eight tables, two targets each, maximum difference", format(worst, ".6g"))


if __name__ == "__main__":
    data = prepare()
    print("Two trace assignments, one subset, five name changes and five extra errors.")
    if sys.argv[1:]:
        binary(Path(sys.argv[1]).resolve(), data)
