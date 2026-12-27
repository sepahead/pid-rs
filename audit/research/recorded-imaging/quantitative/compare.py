"""Check the G2 comparison on all saved tables. No image library is needed.

Exact counts and directed rational intervals decide every claimed inequality.
The companion Rust check only compares values on this finite collection.
"""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import permutations
import json
from math import lcm
from pathlib import Path


HERE = Path(__file__).resolve().parent
TABLES = "9318f8283b867b7537739f50f74e268790df2c4e874199e281ebfa78487fd189"
BUDGET = (5, 10, 20, 30, 50)
UNIT = 10**12
GUARD = 10**23


def need(test, why):
    if not test:
        raise ValueError(why)


def enclosure(lo, hi, scale):
    need(0 <= lo <= hi and isinstance(lo, Q) and isinstance(hi, Q), "interval")
    return (lo * scale).__floor__(), (hi * scale).__ceil__()


def reduced(a, b):
    """Integer interval in units 1/GUARD, for log(a/b) on [1,2]."""
    need(0 < b <= a <= 2*b, "reduced argument")
    z = Q(a-b, a+b)
    square = z*z
    total, power = Q(0), z
    for degree in range(1, 54, 2):
        total += power / degree
        power *= square
    tail = power / (55 * (1-square))
    return enclosure(2*total, 2*(total + tail), GUARD)


LN2 = reduced(2, 1)


@lru_cache(maxsize=32_768)
def log_bounds(a, b):
    need(type(a) is type(b) is int and 0 < b <= a, "log argument")
    shift = max(0, a.bit_length() - b.bit_length())
    if a < b << shift:
        shift -= 1
    lo, hi = reduced(a, b << shift)
    return lo + shift*LN2[0], hi + shift*LN2[1]


def exp_bounds(x):
    """Bound exp(x) for a nonnegative joint entropy no larger than 5 nats."""
    need(Q(0) <= x <= 5, "entropy range")
    term, total = Q(1), Q(1)
    for j in range(1, 51):
        term = term*x/j
        total += term
    first = term*x/51
    return total, total + first/(1-x/52)


def margins(table):
    k = len(table)
    need(k in (2, 4, 8) and all(isinstance(row, list) and len(row) == k for row in table), "shape")
    need(all(type(v) is int and v >= 0 for row in table for v in row), "count")
    r, s = list(map(sum, table)), list(map(sum, zip(*table, strict=True)))
    need(0 < sum(r) == sum(s), "sample")
    return r, s, sum(r)


def scores(table):
    rows, cols, n = margins(table)
    need(n <= 8_000_000, "table size")
    # red, first unique, second unique, synergy, joint entropy, variation
    accum = [[0, 0] for _ in range(6)]
    match = Q(0)
    for i, a in enumerate(rows):
        for j, b in enumerate(cols):
            c = table[i][j]
            if not c:
                continue
            u = a + b - c
            need(c <= min(a, b) and u <= n and a*b - u*c == (a-c)*(b-c), "union")
            match += Q(c*c, n*max(a,b))
            inputs = ((n,u), (u,a), (u,b), (a*b,c*u), (n,c), (a*b,c*c))
            for sums, args in zip(accum, inputs, strict=True):
                lo, hi = log_bounds(*args)
                sums[0] += c*lo
                sums[1] += c*hi
    pairs = [(Q(lo, n*GUARD), Q(hi, n*GUARD)) for lo,hi in accum]
    h, v = pairs[4:]
    d = tuple(x+y for x,y in zip(pairs[1], pairs[2], strict=True))
    need(sum(a for a, _ in pairs[:4]) <= h[1] and sum(b for _, b in pairs[:4]) >= h[0],
         "informative sum")
    need(d[0] <= v[1], "entropy comparison")

    def linear(pair):
        return pair[0]*GUARD/(2*LN2[1]), pair[1]*GUARD/(2*LN2[0])

    inv = Q(n, max(rows+cols))
    entropy = 1-inv/exp_bounds(h[0])[0], 1-inv/exp_bounds(h[1])[1]
    result = {"G2": linear(d), "variation": linear(v),
              "entropy": entropy, "cell": (1-match, 1-match)}
    clipped = {name: (min(Q(1), max(Q(0), lo)), min(Q(1), hi))
               for name, (lo, hi) in result.items()}
    for lo, hi in clipped.values():
        need(0 <= lo <= hi <= 1 and hi - lo < Q(1, UNIT), "resolution")
    return pairs, clipped


def optimum(table):
    """The subset recurrence never calls the permutation enumerator."""
    k = len(table)

    @lru_cache(maxsize=None)
    def visit(used):
        i = used.bit_count()
        if i == k:
            return 0, 1, ()
        choices = []
        for j in range(k):
            if not used & (1 << j):
                total, number, path = visit(used | (1 << j))
                choices.append((total+table[i][j], number, (j,) + path))
        best = max(item[0] for item in choices)
        return (best, sum(n for s,n,_ in choices if s == best),
                min(p for s,_,p in choices if s == best))

    return visit(0)


def performance(table):
    r, s, n = margins(table)
    k = len(r)

    def gain(order):
        return sum(row[j] for row,j in zip(table, order, strict=True))

    best, count, winner = -1, 0, ()
    for order in permutations(range(k)):
        value = gain(order)
        if value > best:
            best, count, winner = value, 1, order
        elif value == best:
            count += 1
    need(optimum(table) == (best, count, winner), "optimal permutation")
    fixed = gain(range(k))
    reverse = gain(reversed(range(k)))
    forward = [line.index(max(line)) for line in table]
    backward = [line.index(max(line)) for line in zip(*table, strict=True)]
    maximum = sum(map(max, table))
    transposed = sum(map(max, zip(*table, strict=True)))
    need(max(fixed, reverse) <= best <= min(maximum, transposed), "lookup limit")
    need(maximum >= max(s) and transposed >= max(r), "constant limit")
    errors = [r[i] - table[i][j] for i,j in enumerate(winner)]
    by_target = [s[j] - table[winner.index(j)][j] for j in range(k)]
    need(sum(errors) == sum(by_target) == n - best, "errors by band")
    return {"rows": r, "columns": s, "identity": n-fixed, "reverse": n-reverse,
            "constant": n-max(s), "constant_back": n-max(r),
            "lookup": n-maximum, "back": n-transposed, "optimal": n-best, "n": n,
            "assign": list(winner), "ties": count, "forward": forward, "backward": backward,
            "row_errors": errors, "column_errors": by_target}


def compare(table):
    losses = performance(table)
    means, bounds = scores(table)
    e = Q(losses["optimal"], losses["n"])
    for key, (lo, hi) in bounds.items():
        need(e <= lo, "bound did not certify optimum " + key)
        need(all(hi <= Q(x, 100) or lo > Q(x, 100) for x in BUDGET), "ambiguous tolerance")
    limits = {key: enclosure(lo, hi, UNIT) for key,(lo,hi) in bounds.items()}
    need(all(b <= a+2 for a,b in limits.values()), "outward precision")
    verified = {key: [x for x in BUDGET if hi * 100 <= x * UNIT]
                for key, (_,hi) in limits.items()}
    return {"errors": losses, "means": [enclosure(lo, hi, UNIT) for lo,hi in means],
            "upper_limits": limits, "certifies_percent": verified}


def weighted(groups):
    """One unit of weight per person, then equal weight for their visits."""
    k = len(groups[0][0])
    rows = [[Q(0) for _ in range(k)] for _ in range(k)]
    minimum = Q(0)
    for tables in groups:
        for t in tables:
            n = margins(t)[2]
            den = n * len(tables) * len(groups)
            for i, row in enumerate(t):
                for j, c in enumerate(row):
                    rows[i][j] += Q(c, den)
            minimum += Q(n - optimum(t)[0], den)
    factor = lcm(*(x.denominator for row in rows for x in row))
    whole = [[int(c*factor) for c in row] for row in rows]
    need(margins(whole)[2] == factor, "common denominator")
    data = performance(whole)
    need(Q(data["optimal"],factor) >= minimum, "common rule")
    result = {"individual": str(minimum), "assign": data["assign"], "ties": data["ties"]}
    for m in "optimal", "reverse", "identity", "lookup", "constant":
        result[m] = str(Q(data[m],factor))
    return result


def shared(cases):
    answer = {}
    for support in ("primary", "nonzero"):
        for k in ("2", "4", "8"):
            groups = [[row[support]["bands"][k]["table"] for visit,row in cases.items()
                       if visit.endswith(person)] for person in ("subject1", "subject2")]
            need([len(g) for g in groups] == [13,12], "person visits")
            answer[support + "/" + k] = {label:weighted(which) for label,which in (
                ("one", groups[:1]), ("two", groups[1:]), ("both", groups))}
    return answer


def load():
    raw = (HERE / "tables.json").read_bytes()
    need(sha256(raw).hexdigest() == TABLES, "measured table hash")
    cases = json.loads(raw)
    need(len(cases) == 25, "all visits")
    return cases


def checked(cases):
    rows = {}
    for key, visit in cases.items():
        for support in ("primary", "nonzero"):
            for k in ("2", "4", "8"):
                table = visit[support]["bands"][k]["table"]
                need(margins(table)[2] == visit[support]["n"] and len(table) == int(k),
                     "table dimensions and denominator")
                rows[f"{key}/{support}/{k}"] = compare(table)
    need(len(rows) == 150, "all measured tables")
    return {"visits": rows, "common": shared(cases), "scale": UNIT}


def controls():
    constant = [[4,0],[0,0]]
    independent = [[1,1],[1,1]]
    equal = [[2,0],[0,2]]
    reverse = [[0,2],[2,0]]
    need(compare(constant)["upper_limits"]["G2"] == (0,0), "constant")
    need(performance(independent)["ties"] == 2 and optimum(independent)[0] == 2, "independent")
    need(performance(reverse)["reverse"] == 0 and performance(reverse)["identity"] == 4,
         "reversal")
    pair = weighted([[equal],[reverse]])
    need(pair["individual"] == "0" and pair["optimal"] == "1/2", "separate maps")
    need(performance([[1,0],[1,0]])["optimal"] == 1
         and performance([[1,0],[1,0]])["lookup"] == 0, "direction")
    need(compare([[1,0],[0,1]])["means"][1] == (0,0), "informative zeros")
    need(compare([[2,1],[1,3]])["errors"]["optimal"] == 2, "counts")
    bad = [("shape", [[1,2], [1]]), ("count", [[False,0],[1,1]]),
           ("count", [[-1,2],[3,4]]), ("sample", [[0,0],[0,0]])]
    for reason, data in bad:
        try:
            margins(data)
        except ValueError as exc:
            if str(exc) != reason:
                raise
        else:
            raise RuntimeError("accepted " + reason)
    print("Seven arithmetic controls, four expected rejections", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    controls()
    result = checked(load())
    raw = (json.dumps(result, indent=2, sort_keys=True, allow_nan=False)+"\n").encode()
    if args.output:
        with args.output.open("xb") as f:
            f.write(raw)
    else:
        need(raw == (HERE / "results.json").read_bytes(), "retained arithmetic")
    print("150 paired tables and 18 common translations", sha256(raw).hexdigest())


if __name__ == "__main__":
    main()
