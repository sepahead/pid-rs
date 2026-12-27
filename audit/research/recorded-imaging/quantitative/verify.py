"""Independent arithmetic and table checks. Supply an optional Rust binary.

Use Decimal probabilities and SciPy's assignment solver. A row maximum proves a
matching is optimal here. Independently check ties and both interpretations of a
column. No calls to the rational-series calculator or either image reader.
"""
import argparse
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from time import monotonic

import numpy as np
from scipy.optimize import linear_sum_assignment


HERE = Path(__file__).resolve().parent
TABLES = "9318f8283b867b7537739f50f74e268790df2c4e874199e281ebfa78487fd189"
RESULTS = "d8cff2776a33f1f7fe5c3b35fd1aac6a1512a6e842719986e2d4474ba0b67353"
SCALE = 10**12
TOL = D("1e-11")
FIVE = [5, 10, 20, 30, 50]


def need(value, what):
    if not value:
        raise ValueError(what)


def read(path, tag):
    raw = (HERE / path).read_bytes()
    need(sha256(raw).hexdigest() == tag, path)
    return json.loads(raw)


def encloses(interval, x):
    low, high = interval
    need(low <= SCALE*x <= high and high-low <= 2, "arithmetic interval")


def entropy(masses):
    return sum(-p*p.ln() for p in masses if p)


def check_table(matrix, entry):
    arr = np.asarray(matrix, dtype=np.int64)
    k = len(matrix)
    losses = entry["errors"]
    n = int(arr.sum())
    r, s = arr.sum(axis=1), arr.sum(axis=0)
    need(r.tolist() == losses["rows"] and s.tolist() == losses["columns"], "margins")
    need(n == losses["n"] and 3_000_000 <= n <= 4_000_000, "denominator")
    # A strict largest entry in each row and column also proves uniqueness.
    reverse = list(range(k-1, -1, -1))
    row_ids, other = linear_sum_assignment(-arr)
    need(row_ids.tolist() == list(range(k)) and other.tolist() == reverse, "assignment")
    diag = np.fliplr(arr).diagonal()
    need(np.all(diag*2 > r) and np.all(diag[::-1]*2 > s), "strict majorities")
    need(losses["ties"] == 1 and
         all(losses[key] == reverse for key in ["assign", "forward", "backward"]), "labels")
    need((r-diag).tolist() == losses["row_errors"] and
         (s-diag[::-1]).tolist() == losses["column_errors"], "by band")
    error = n-int(diag.sum())
    need(error > 0 and all(losses[name] == error for name in
         ["reverse", "optimal", "lookup", "back"]), "loss")
    identity = n-int(arr.trace())
    need(identity == losses["identity"] and n-max(s) == losses["constant"] and
         n-max(r) == losses["constant_back"], "baseline")
    a = [D(int(x))/n for x in r]
    b = [D(int(x))/n for x in s]
    p = {(i,j): D(c)/n for i,row in enumerate(matrix) for j,c in enumerate(row) if c}
    h = entropy(p.values())
    ha, hb = entropy(a), entropy(b)
    # Construct each matching event by testing every occupied pair.
    red = D(0)
    cell = D(0)
    for (i,j), c in p.items():
        union = sum(t for (u,v),t in p.items() if u == i or v == j)
        red -= c*union.ln()
        cell += min(c/a[i],c/b[j])*c
    one, two = ha-red, hb-red
    truth = (red, one, two, h-ha-hb+red, h, 2*h-ha-hb)
    for interval, val in zip(entry["means"], truth, strict=True):
        encloses(interval, val)
    bounds = {"G2": (one+two)/D(4).ln(), "cell": 1-cell, "variation": truth[-1]/D(4).ln(),
              "entropy": 1-(-h).exp()/max(a+b)}
    need(set(bounds) == set(entry["upper_limits"]) == set(entry["certifies_percent"]), "methods")
    for name,value in bounds.items():
        encloses(entry["upper_limits"][name], value)
        need(D(error)/n < value < D("0.05"), "range")
        need(entry["certifies_percent"][name] == FIVE, "all tolerances")
    g = entry["upper_limits"]["G2"]
    for name in ("entropy", "variation"):
        need(g[1] < entry["upper_limits"][name][0], "entropy order")
    competitor = entry["upper_limits"]["cell"]
    need(g[1] < competitor[0] or competitor[1] < g[0], "cell resolution")
    return truth[:4]


def pooled(visits, result):
    for suffix in ("primary", "nonzero"):
        for k in ("2","4","8"):
            end = suffix+"/"+k
            groups = [[x["errors"] for i,x in visits.items() if i.endswith("/"+end)
                       and i.split("/")[1] == person] for person in ("subject1","subject2")]
            need(list(map(len,groups)) == [13,12], "person visits")
            for label, which in (("one",groups[:1]),("two",groups[1:]),("both",groups)):
                saved = result[end][label]
                need(saved["assign"] == list(reversed(range(int(k)))) and saved["ties"] == 1,
                     "common rule")
                # The common strict row/column maxima survive every positive mixture.
                for field in ("optimal","individual","reverse","lookup","identity"):
                    key = "optimal" if field == "individual" else field
                    exact = sum(sum(Q(r[key], r["n"]) for r in v)/len(v) for v in which)/len(which)
                    need(Q(saved[field]) == exact, "common loss")
                cols = [sum(sum(Q(r["columns"][j], r["n"]) for r in v)/len(v)
                            for v in which)/len(which) for j in range(int(k))]
                need(Q(saved["constant"]) == 1-max(cols), "common constant")


def payload(matrix):
    return (" ".join(map(str,[len(matrix), *[c for row in matrix for c in row]]))+"\n").encode()


def rust_fields(text, matrix, expected):
    pieces = text.split()
    need(len(pieces) == 19, "Rust output count")
    k, n, size, ops = map(int, pieces[:4])
    need(k == len(matrix) and n == sum(map(sum, matrix)), "Rust shape")
    need(1_073_741_824 < size <= 4_000_000_000 and 10**10 < ops <= 513_000_000_000_000,
         "Rust preflight")
    target = [x for v in expected for x in (v,v,D(0))] + [D(0)]*3
    got = list(map(D, pieces[4:]))
    need(all(x.is_finite() for x in got), "finite Rust values")
    worst = max(abs(a-b) for a,b in zip(target,got,strict=True))
    need(worst <= TOL, "Rust error")
    return worst


def bad_output(matrix, expected):
    for text, reason in [
        ("", "Rust output count"),
        ("4 3000000 2000000000 990000000000 " + "0 "*15, "Rust shape"),
        ("2 3000000 2000000000 990000000000 " + "0 "*15, "Rust error"),
        ("2 3000000 2000000000 990000000000 " + "NaN "*15, "finite Rust values"),
    ]:
        try:
            rust_fields(text, matrix, expected)
        except ValueError as exc:
            need(str(exc) == reason, reason)
        else:
            raise RuntimeError("accepted " + reason)


def hostile(binary):
    cases = [(b"", "missing size"), (b"3", "band count"), (b"4 3", "missing cell"),
             (b"2 1 1 1 1 1", "extra field"), (b"2 1 1 1 1", "too few rows"),
             (b"2 1999999 1 2000000 1", "too many rows"), (b"2"*1025, "long input")]
    for data, why in cases:
        out = subprocess.run([binary], input=data, capture_output=True, timeout=30)
        need(out.returncode == 1 and not out.stdout and out.stderr == f'Error: "{why}"\n'.encode(),
             "bad Rust rejection " + why)


def check(binary, long_debug=False):
    start = monotonic()
    limit = 600 if long_debug else 120
    data = read("tables.json", TABLES)
    result = read("results.json", RESULTS)
    need(result["scale"] == SCALE and len(data) == 25 and len(result["common"]) == 6, "roster")
    registered = {}
    for scan, record in data.items():
        for support in ("primary","nonzero"):
            for count in ("4","2","8"):
                matrix = record[support]["bands"][count]["table"]
                key = "/".join([scan,support,count])
                values = check_table(matrix,result["visits"][key])
                registered[key] = (matrix,values)
    need(len(registered) == 150 and registered.keys() == result["visits"].keys(), "complete set")
    pooled(result["visits"], result["common"])
    bad_output([[1_000_000,0],[1_000_000,1_000_000]], [D(1)]*4)
    print("150 matrices, 18 common translations, four diagnostic rejections", flush=True)
    if binary:
        print("wall seconds per table",limit,"total",21600, flush=True)
        print("binary", sha256(binary.read_bytes()).hexdigest(), flush=True)
        hostile(binary)
        print("seven bad inputs refused",flush=True)
        errors = []
        for key,(matrix,values) in registered.items():
            remaining = 21600-(monotonic()-start)
            need(remaining>0, "six hour limit")
            reply = subprocess.run([binary],input=payload(matrix),timeout=min(limit,remaining),
                                   capture_output=True)
            need(monotonic()-start<=21600, "six hour limit")
            need(reply.returncode == 0 and not reply.stderr, (key,reply.returncode,reply.stderr))
            text = reply.stdout.decode("ascii").strip()
            errors.append(rust_fields(text,matrix,values))
            print(key,text,flush=True)
        need(len(errors) == 150, "all Rust calls")
        print("Rust tables",len(errors),"maximum absolute difference, nats",max(errors))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rust",type=Path)
    parser.add_argument("--long-debug", action="store_true",
                        help="separate 600 second debug budget, see debug-plan.md")
    args = parser.parse_args()
    path = args.rust
    if args.long_debug and (path is None or path.name != "maps-debug"):
        parser.error("--long-debug requires the maps-debug build")
    with localcontext() as ctx:
        ctx.prec = 65
        print(sys.version, flush=True)
        check(path.resolve(strict=True) if path is not None else None, args.long_debug)
