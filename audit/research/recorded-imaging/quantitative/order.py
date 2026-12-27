"""Can the two sets of band sizes predict errors for these fixed data?

This is a retrospective, exact calculation, conditional on a stated order.
Matrices passed to diagnose already have the time bands reversed.
"""
from collections import Counter
from hashlib import sha256
from itertools import accumulate, combinations, permutations
import json
import sys
from math import comb
from pathlib import Path


HERE = Path(__file__).resolve().parent
TABLES = "9318f8283b867b7537739f50f74e268790df2c4e874199e281ebfa78487fd189"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def diagnose(c):
    k = len(c)
    need(k > 0 and all(len(row) == k for row in c), "square")
    need(all(type(v) is int and v >= 0 for row in c for v in row), "natural counts")
    r, s = list(map(sum,c)), list(map(sum,zip(*c,strict=True)))
    a, b = list(accumulate(r, initial=0)), list(accumulate(s, initial=0))
    n = a[-1]
    need(n > 0, "positive total")
    pairs = [(i,j) for i in range(k) for j in range(k) if c[i][j]]
    by_overlap = [[max(0,min(a[i+1],b[j+1])-max(a[i],b[j]))
                   for j in range(k)] for i in range(k)]
    aligned = c == by_overlap
    crossing = any(i < u and j > v for (i,j),(u,v) in combinations(pairs,2))
    cumulative = all(sum(c[i][j] for i in range(u) for j in range(v)) == min(a[u], b[v])
                     for u in range(k+1) for v in range(k+1))
    need(aligned == cumulative and aligned != crossing, "equivalent orders")
    errors = n - sum(c[i][i] for i in range(k))
    travel = sum(abs(i-j)*c[i][j] for i,j in pairs)
    gap = sum(abs(ai-bi) for ai,bi in zip(a,b,strict=True))
    through = 0
    for cut in range(1,k):
        up = sum(c[i][j] for i,j in pairs if i < cut <= j)
        down = sum(c[i][j] for i,j in pairs if j < cut <= i)
        need(up-down == a[cut]-b[cut], "cut balance")
        through += up+down
    need(travel == through and max(gap,errors) <= travel and (not aligned or gap == travel),
         "cut distance")
    direct = n - sum(map(min, r,s))
    free = n - sum(map(min, sorted(r),sorted(s)))
    need(direct*2 == sum(abs(x-y) for x,y in zip(r,s,strict=True))
         and free*2 == sum(abs(x-y) for x,y in zip(sorted(r),sorted(s),strict=True))
         and 0 <= free <= direct <= errors, "marginal bound")
    close = k > 1 and 2*errors < sum(sorted(r)[:2])
    if close:
        need(all(c[i][i]+c[j][j] > c[i][j]+c[j][i] for i,j in combinations(range(k),2)),
             "two rows")
    return {"n":n,"aligned":aligned,"distance":travel,"cuts":gap,"errors":errors,
            "fixed_min":direct,"free_min":free,"unique_condition":close}


def control():
    perfect, tied = [[2,0],[0,2]], [[1,1],[1,1]]
    need(diagnose(perfect)["errors"] == 0 and diagnose(tied)["errors"] == 2 and
         not diagnose(tied)["aligned"],"same margins")
    far = diagnose([[0,0,1],[0,0,0],[0,0,0]])
    need(far["aligned"] and far["errors"] == 1 and far["cuts"] == 2, "two cuts")
    # Distinct values 0,...,4, in opposite order on the two sides. Midpoint rank 1/2
    # falls into band 2 for both. After reversing the time label this gives (2,1).
    boundary = [[1,0,0,0],[0,1,0,0],[0,1,1,0],[0,0,0,1]]
    need(diagnose(boundary)["errors"] == 1, "boundary")
    for item,why in [([[1],[1,2]],"square"),([[-1]],"natural counts"),([[0]],"positive total")]:
        try:
            diagnose(item)
        except ValueError as ex:
            need(str(ex)==why, "diagnostic")
        else:
            raise RuntimeError("accepted " + why)


def enumerate_small():
    for k in (2,3):
        q = k*k
        count = aligned = 0
        for n in range(1,7):
            for bars in combinations(range(1,n+q),q-1):
                edges = (0,*bars,n+q)
                cells = [edges[i+1]-edges[i]-1 for i in range(q)]
                c = [cells[j:j+k] for j in range(0,q,k)]
                record = diagnose(c)
                scores = sorted(n-sum(row[col] for row,col in zip(c,t,strict=True))
                                for t in permutations(range(k)))
                need(scores[0] >= record["free_min"] and k*scores[0] <= (k-1)*n,
                     "free or random order")
                if record["unique_condition"]:
                    need(record["errors"] == scores[0] < scores[1], "small error condition")
                count += 1
                aligned += record["aligned"]
        need(count == comb(6+q, q)-1, "exhaustive count")
        print(k, "bands", count, "tables", aligned, "ordered")


def measured():
    raw = (HERE / "tables.json").read_bytes()
    need(sha256(raw).hexdigest() == TABLES, "measured table bytes")
    scans = json.loads(raw)
    need(len(scans) == 25, "all acquisitions")
    out = {}
    for scan in sorted(scans):
        for support in ("primary","nonzero"):
            for k in ("4","2","8"):
                item = scans[scan][support]
                table = item["bands"][k]["table"]
                need(len(table)==int(k) and sum(map(sum,table)) == item["n"],"scan size")
                out[f"{scan}/{support}/{k}"] = diagnose([r[::-1] for r in table])
    need(len(out)==150, "all tables")
    return out


if __name__ == "__main__":
    control()
    enumerate_small()
    rows = measured()
    for flag in ("aligned","unique_condition"):
        print(flag, Counter(value[flag] for value in rows.values()))
    for field in ("cuts","distance","fixed_min","free_min"):
        print(field, "equals error", sum(x[field]==x["errors"] for x in rows.values()))
    raw = (json.dumps(rows,sort_keys=True,indent=2)+"\n").encode()
    if sys.argv[1:] == ["--emit"]:
        with (HERE/"order.json").open("xb") as f:
            f.write(raw)
    else:
        need(not sys.argv[1:], "arguments")
        need((HERE/"order.json").read_bytes() == raw, "retained overlap results")
    print("order digest",sha256(raw).hexdigest())
