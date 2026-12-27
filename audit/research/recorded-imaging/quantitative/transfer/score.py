"""Score all saved tables. Pure CPython, also in isolated optimized mode."""
import argparse
from decimal import localcontext
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
INV = runpy.run_path(str(HERE.parent/"entropy.py"))
G = INV["proof"]
need = G["need"]
S = G["UNIT"]
LEVELS = G["BUDGET"]
PIN = "b6dbe89969ab7c37d4bcc1d393183690d178279de9bdd4f8a149161f60c518d1"


def tensor(row, m, n, k):
    data = row["covered"]
    missing = row["missing"]
    need(len(data) == k and all(len(by_x) == k and all(len(c) == k for c in by_x)
                                for by_x in data), "shape")
    need(all(type(c) is int and c >= 0 for x in data for y in x for c in y), "negative count")
    need(n >= m > 0 and len(missing) == k and all(len(r) == k for r in missing)
         and all(type(c) is int and c >= 0 for r in missing for c in r)
         and sum(map(sum, missing)) == n-m, "exclusions")
    uniform = [[sum(y) for y in x] for x in data]
    reference = [[a+b for a,b in zip(x,y,strict=True)] for x,y in zip(uniform,missing,strict=True)]
    mpm = [[sum(x[j][p] for x in data) for j in range(k)] for p in range(k)]
    _, cols, total = G["margins"](mpm)
    _, uni_cols, uni_total = G["margins"](uniform)
    need(total == uni_total == m and cols == uni_cols, "common labels")
    return mpm, uniform, reference


def error_by_band(c, rule):
    return [sum(r)-r[p] for r,p in zip(c,rule,strict=True)]


def monotone(c, increasing):
    k = len(c)
    options = combinations_with_replacement(range(k), k)
    if not increasing:
        options = (tuple(reversed(p)) for p in options)
    best = None
    ties = 0
    for p in options:
        errors = sum(error_by_band(c, p))
        item = errors, p
        if best is None or errors < best[0]:
            best, ties = item, 1
        elif errors == best[0]:
            ties += 1
            best = min(item, best)
    return dict(errors=best[0], assign=list(best[1]), ties=ties)


def rules(c, increasing):
    losses = G["performance"](c)
    ordered = monotone(c, increasing)
    fixed = "identity" if increasing else "reverse"
    k = len(c)
    p = list(range(k)) if increasing else list(reversed(range(k)))
    need(losses["lookup"] <= ordered["errors"] <= min(losses[fixed], losses["constant"]),
         "nested rules")
    by_input = error_by_band(c, p)
    by_target = error_by_band(list(zip(*c, strict=True)), p)
    need(sum(by_input) == sum(by_target) == losses[fixed], "fixed loss")
    return dict(losses, ordered=ordered, fixed=fixed, fixed_by_input=by_input, fixed_by_target=by_target)


def entropies(c, error):
    k = len(c)
    r, s, m = G["margins"](c)
    means, intervals = G["scores"](c)
    low, high = INV["summaries"](c,m)
    lower, inv = INV["inverse"](k,m,low,high)
    INV["decimal_check"](c,m,low,high,lower,inv)
    need(lower*m <= min(r+s)*S, "mass bound")
    bounds = {key:G["enclosure"](lo,hi,S) for key,(lo,hi) in intervals.items()}
    plain = {}
    for key, (a,b) in bounds.items():
        lo, hi = m*a//S, m*b//S
        plain[key] = lo if lo == hi else None
    integer = INV["previous"]({"upper_limits":bounds},m,k)
    integer.update(inverse=inv, random=m*(k-1)//k)
    need(all(v is None or v >= error for v in integer.values()), "lookup bound")
    passed = {key:None if v is None else [j for j in LEVELS if 100*v <= m*j]
              for key,v in integer.items()}
    return dict(upper_limits=bounds, means=[G["enclosure"](lo,hi,S) for lo,hi in means],
                marginal_low=low, conditional_high=high, mass_low=lower,
                before_random_cap=plain, integer=integer, certifies=passed)


def check_bands(visit, ref, k):
    m, n = visit["m"], visit["n"]
    record = visit["bands"][str(k)]
    c, u, original = tensor(record, m, n, k)
    need(original == ref[str(k)]["table"], "original mask counts")
    counts = rules(c, True)
    uniform = rules(u, False)
    need(0 <= record["groups"]["minimum_errors"] <= counts["lookup"], "group lower bound")
    if k == 4:
        need(counts["identity"] == visit["variants"]["scanner"]["covered_errors"],
             "same-name errors")
    full = n-sum(row[k-i-1] for i,row in enumerate(original))
    need(0 <= full-uniform["reverse"] <= n-m, "whole comparison")
    return dict(mpm=counts, uni=uniform, uni_full=full, mpm_total=counts["identity"]+n-m,
                bounds=entropies(c, counts["optimal"]), uni_bounds=entropies(u, uniform["optimal"]))


def score(data):
    raw = (HERE.parent/"tables.json").read_bytes()
    need(sha256(raw).hexdigest() == G["TABLES"], "original tables")
    reference = json.loads(raw)
    names = {name.rsplit("/", 1)[0] for name,_,_ in json.loads((HERE/"images.json").read_bytes())}
    need(len(names) == len(data) == 12 and names == data.keys(), "visit set")
    result = {}
    for key, visit in data.items():
        ref = reference[key]["primary"]
        need(0 < visit["m"] <= visit["n"] == ref["n"], "denominator")
        need(set(visit["bands"]) == {"2","4","8"}, "all band counts")
        result[key] = {str(k):check_bands(visit,ref["bands"],k) for k in (2,4,8)}
    return result


def controls():
    def reject(expected, fn, *args):
        try:
            fn(*args)
        except ValueError as exc:
            need(str(exc) == expected, "wrong refusal " + str(exc))
        else:
            raise ValueError("missed refusal " + expected)
    empty = [[4, 1], [0, 0]]
    r = rules(empty, True)
    need(r["assign"] == [0,1] and r["ordered"] == dict(errors=1,assign=[0,0],ties=2),
         "empty row")
    t = [[1,5],[6,0]]
    need(rules(t, False)["ordered"]["errors"] == 1 and
         rules(t, True)["ordered"]["errors"] == 5, "order matters")
    eq = [[1,1],[1,1]]
    need(rules(eq, False)["ordered"] == dict(errors=2,assign=[0,0],ties=3), "lexicographic")
    bad = {"missing":[[0,0],[0,0]], "covered":[[[1,0],[1,0]],[[1,1],[1,0]]]}
    reject("common labels", tensor, bad, 7,7,2)
    reject("exclusions", tensor, bad, 5,6,2)
    reject("lookup bound", entropies, t, 12)
    reject("visit set", score, {})
    interval = {"bounds": (0,1)}
    saved(interval, b'{\n  "bounds": [\n    0,\n    1\n  ]\n}\n')
    reject("saved arithmetic", saved, interval, b'{\n  "bounds": [\n    0,\n    2\n  ]\n}\n')
    print("order, ties, empty classes and five refusal controls checked")


def saved(checked, raw):
    text = json.dumps(checked, sort_keys=True, indent=2, allow_nan=False) + "\n"
    need(text.encode("ascii") == raw, "saved arithmetic")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--controls", action="store_true")
    args = parser.parse_args()
    with localcontext() as ctx:
        ctx.prec = 70
        controls()
        if args.controls:
            return
        raw = (HERE/"tables.json").read_bytes()
        need(sha256(raw).hexdigest() == PIN, "source tables")
        checked = score(json.loads(raw))
        print("12 visits, 36 band settings, 72 paired comparisons")
        if args.out:
            with args.out.open("x") as f:
                json.dump(checked, f, sort_keys=True, indent=2, allow_nan=False)
                f.write("\n")
        else:
            saved(checked, (HERE/"scores.json").read_bytes())
            print("all saved results match")


if __name__ == "__main__":
    main()
