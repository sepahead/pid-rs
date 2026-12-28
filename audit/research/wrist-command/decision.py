"""Exact recovery tests and direct logarithmic losses for three different row sets."""
from __future__ import annotations

from collections import Counter, defaultdict
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
GROUPS = ((0, 1), (1, 2), (3,), (4,))
ALL = set(range(5))
SURVIVE = tuple(tuple(sorted(ALL.difference(g))) for g in GROUPS)
INTERSECT = tuple(sorted({tuple(sorted(set(g) & set(h))) for g in SURVIVE for h in SURVIVE}))
LOTS = {"broad": 561, "limited": 186, "observed": 24}


def need(ok, name):
    if not ok:
        raise ValueError(name)


def label(q):
    return q - 4 * ((q+9)//10)


def encoders(domain):
    need(domain in LOTS, "unknown domain")
    result = {
        "absent": (1, lambda q: 0), "sign": (3, lambda q: 1+(q > 50)-(q < 50)),
        "raw5": (32, lambda q: q % 32), "raw6": (64, lambda q: q % 64),
        "mod51": (51, lambda q: q % 51), "reserve": (52, lambda q: 51 if q == 100 else q % 51),
        "copy": (101, lambda q: q),
    }
    if domain != "broad":
        result.update(rank=(61, label), rank31=(31, lambda q: label(q) % 31),
                      rank32=(32, lambda q: label(q) % 32))
    return result


def points(domain, observed):
    if domain == "broad":
        return list(product(range(51), range(11)))
    if domain == "limited":
        rows = {(min(50, x+10*z), y) for x in range(6) for y in range(6) for z in range(11)}
        need(rows == {(u, v) for u, v in product(range(51), range(6)) if u % 10 <= 5},
             "count support")
        return sorted(rows)
    need(domain == "observed", "unknown domain")
    return [pair for track in observed for pair in track]


def records(pairs, encode):
    for u, v in pairs:
        q = min(100, 50-u+10*v)
        yield (u, v, v, q, encode(q))


def frozen_rows(rows, width=5):
    """Snapshot each finite row as it arrives, even if a generator reuses its buffer."""
    result = []
    for r in rows:
        need(type(r) in (tuple, list) and len(r) == width, "row")
        values = tuple(r)
        need(all(type(k) is int and k >= 0 for k in values), "row")
        result.append(values)
    need(result, "empty design")
    return tuple(result)


def projections(subsets):
    """No tests is an error. One empty set still tests whether the target is constant."""
    result = []
    for s in subsets:
        subset = tuple(s)
        need(all(type(k) is int and k in ALL for k in subset), "group")
        result.append(tuple(sorted(set(subset))))
    need(result, "no groups")
    return tuple(result)


def clean_rows(rows, sizes):
    frozen = frozen_rows(rows, len(sizes))
    labels = {}
    for row in frozen:
        u, v, w, q = row[:4]
        need(all(k < n for k, n in zip(row, sizes, strict=True))
             and v == w and q == min(100, 50-u+10*v), "model")
        if len(row) == 5:
            need(labels.setdefault((u, v), row[4]) == row[4], "label")
    return frozen


def report_fields(row, sizes):
    need(type(row) is tuple and len(row) == len(sizes) and
         all(type(v) is int and 0 <= v < size
             for v, size in zip(row, sizes, strict=True)), "field")


def tables(rows, subsets):
    rows = frozen_rows(rows)
    indexes = []
    for group in projections(subsets):
        lookup = defaultdict(set)
        for row in rows:
            lookup[tuple(row[i] for i in group)].add(row[3])
        indexes.append(lookup)
    return indexes


def unique(rows, subsets):
    return all(len(options) == 1 for index in tables(rows, subsets) for options in index.values())


def intersects(rows, groups):
    groups = projections(groups)
    kept = {tuple(sorted(ALL.difference(a, b))) for a in groups for b in groups}
    return unique(rows, kept)


class Decoder:
    """Recover a command from one attainable report. Never guess between explanations."""

    def __init__(self, rows, symbols):
        need(type(symbols) is int and symbols > 0, "symbols")
        self.sizes = (51, 11, 11, 101, symbols)
        self.rows = clean_rows(rows, self.sizes)
        self.lookup = tables(self.rows, SURVIVE)
        need(all(len(options) == 1 for index in self.lookup for options in index.values()),
             "known group insufficient")

    def candidates(self, row):
        report_fields(row, self.sizes)
        u, v, w, q, c = row
        a, b, d, e = self.lookup
        return set().union(a.get((w, q, c), ()), b.get((u, q, c), ()),
                           d.get((u, v, w, c), ()), e.get((u, v, w, q), ()))

    def recover(self, row):
        choices = self.candidates(row)
        need(choices, "unattainable")
        need(len(choices) == 1, "ambiguous")
        return next(iter(choices))


def inject(rows, symbols):
    reader = Decoder(rows, symbols)
    rows = reader.rows
    answer = {}
    # All advertised values, even on a smaller clean domain. Count assignments
    # with multiplicity. No uniform distribution of faults is assumed.
    for group, loss in zip("ABCD", GROUPS, strict=True):
        choices = tuple(product(*(range(reader.sizes[k]) for k in loss)))
        tried = conflicts = affected = 0
        for row in rows:
            fields = list(row)
            before = conflicts
            for values in choices:
                for i, value in zip(loss, values, strict=True):
                    fields[i] = value
                possible = reader.candidates(tuple(fields))
                need(row[3] in possible, "lost true command")
                if len(possible) > 1:
                    refuse("ambiguous", lambda: reader.recover(tuple(fields)))
                    conflicts += 1
                else:
                    need(reader.recover(tuple(fields)) == row[3], "wrong recovery")
                tried += 1
            affected += int(before != conflicts)
        need(tried == len(rows) * len(choices), "partial injection")
        answer[group] = {"tried": tried, "ambiguous": conflicts, "affected_clean_rows": affected}
    return answer


def clashes(rows):
    rows = frozen_rows(rows)
    edges = [(a, b) for a, b in combinations(rows, 2)
             if a[3] != b[3] and (a[0] == b[0] or a[1] == b[1])]
    return edges


def score(rows, groups):
    """Use a separate cache at fixed precision even when embedded in another calculation."""
    with localcontext(Context(prec=60)):
        return _score(frozen_rows(rows), projections(groups))


def _score(rows, groups):
    """Sum the log terms of each literal union by row index, including repeated rows."""
    @lru_cache(maxsize=2048)
    def log(n):
        return Decimal(n).ln()

    target = Counter(r[3] for r in rows)
    grouped = []
    for group in groups:
        table = defaultdict(set)
        for i, r in enumerate(rows):
            table[tuple(r[k] for k in group)].add(i)
        grouped.append([table[tuple(r[k] for k in group)] for r in rows])
    plus = minus = loss = entropy = Decimal(0)
    conflicts = 0
    for idx, row in enumerate(rows):
        matched = set.union(*(table[idx] for table in grouped))
        n = len(rows)
        count = target[row[3]]
        good = sum(rows[j][3] == row[3] for j in matched)
        size = len(matched)
        need(0 < good <= size and good <= count, "bad union")
        conflicts += int(size != good)
        plus += log(n)-log(size)
        minus += log(count)-log(good)
        loss += log(size)-log(good)
        entropy += log(n)-log(count)
    need(abs(plus-minus+loss-entropy) < Decimal("1e-48"), "mean identity")
    return {
        "conflicting_rows": conflicts,
        **{name: format(value/n, ".15f") for name, value in
           zip(("informative", "misinformative", "shared", "entropy", "loss"),
               (plus, minus, plus-minus, entropy, loss), strict=True)},
    }


def masks_and_moduli(edges):
    pairs = {tuple(sorted([a[3], b[3]])) for a, b in edges}
    result = {}
    for kind, minimum, maximum in (("mask", 0, 127), ("modulus", 1, 101)):
        good = []
        for k in range(minimum, maximum+1):
            if all((a & k) != (b & k) if kind == "mask" else a % k != b % k for a, b in pairs):
                good.append(k)
        result[kind] = good
    return result


def stale(tracks, f):
    # Exploratory restriction. Replace a whole group from an earlier row in
    # the same run. Pool the resulting ambiguity test across runs, hiding IDs.
    result = {}
    for lag in ("one", "any"):
        seen = defaultdict(set)
        cases = []
        for track in tracks:
            rows = list(records(track, f))
            for i, r in enumerate(rows):
                seen[r].add(r[3])
                for earlier in (rows[max(0, i-1):i] if lag == "one" else rows[:i]):
                    for g in GROUPS:
                        report = tuple(earlier[j] if j in g else r[j] for j in range(5))
                        seen[report].add(r[3])
                        cases.append((report, r))
        result[lag] = {"tried": len(cases), "changed": sum(x != y for x, y in cases),
                       "ambiguous": sum(len(seen[x]) != 1 for x, _ in cases),
                       "ambiguous_unique": sum(len(values) != 1 for values in seen.values())}
    need(result["one"]["tried"] == 2520 and result["any"]["tried"] == 80640, "lag schedule")
    return result


def study(domain, tracks):
    pairs = points(domain, tracks)
    support = sorted(set(pairs))
    need(len(support) == LOTS[domain], "wrong domain")
    edges = clashes(list(records(support, lambda x: x)))
    report = {"weighted_rows": len(pairs), "distinct_pairs": len(support),
              "direct_options": masks_and_moduli(edges), "codes": {}}
    for name, (symbols, encode) in encoders(domain).items():
        sample = list(records(pairs, encode))
        rows = sorted(set(sample))
        need(len(rows) == len(support) and all(0 <= r[4] < symbols for r in rows), "code range")
        wrong = sum(encode(a[3]) == encode(b[3]) for a, b in edges)
        exact = unique(rows, INTERSECT)
        r = {"symbols": symbols, "used": len({r[4] for r in rows}),
             "different_command_conflicts": wrong, "recover": exact,
             "known_group": unique(rows, SURVIVE),
             "one_field": intersects(rows, tuple(combinations(range(5), 1))),
             "two_fields": intersects(rows, tuple(combinations(range(5), 2))),
             "no_west": intersects(rows, tuple((*g, 2) for g in GROUPS)),
             "linked_request_and_label": intersects(rows, (*GROUPS, (3, 4)))}
        need(r["known_group"] and exact == (wrong == 0), "unmatched intersection criterion")
        need(r["no_west"] == (r["used"] == len({s[3] for s in rows})), "copy criterion")
        need(not r["linked_request_and_label"], "joint failure")
        for key, groups in [
            ("two_clean_reports", ((3,), (0, 1))),
            ("survivors", SURVIVE), ("all_intersections", INTERSECT),
            ("decisive_intersections", ((0, 4), (2, 4))),
        ]:
            r[key] = score(sample, groups)
            expected = True if key in ("two_clean_reports", "survivors") else exact
            need((r[key]["conflicting_rows"] == 0) == expected, "union conflict test")
        r["replacements"] = inject(rows, symbols)
        need(exact == all(t["ambiguous"] == 0 for t in r["replacements"].values()), "fault test")
        if domain == "observed":
            r["same_run_stale"] = stale(tracks, encode)
        report["codes"][name] = r
    return report


def rust_check(text, results):
    shared = {"absent", "sign", "raw5", "raw6", "mod51", "reserve", "copy"}
    expected = {"limited": shared | {"rank", "rank31", "rank32"}, "broad": shared}
    for domain, names in expected.items():
        need(set(results[domain]["codes"]) == names, "Rust comparison roster")
    table = {}
    for line in text.splitlines():
        n, code, critical, count, *values = line.split()
        need(n in ("186", "561") and critical in ("false", "true") and len(values) == 4,
             "Rust table shape")
        key = ("limited" if n == "186" else "broad", code, critical == "true")
        need(key not in table, "Rust duplicate")
        table[key] = (int(count), tuple(map(Decimal, values)))
    for domain in ("limited", "broad"):
        for code, record in results[domain]["codes"].items():
            for critical in (False, True):
                key = (domain, code, critical)
                need(key in table, "Rust missing table")
                count, values = table.pop(key)
                need(type(record["different_command_conflicts"]) is int and
                     count == record["different_command_conflicts"] >= 0, "Rust pair count")
                direct = record["decisive_intersections" if critical else "two_clean_reports"]
                for field, actual in zip(("informative", "misinformative", "shared", "entropy"),
                                         values, strict=True):
                    reported = Decimal(direct[field])
                    need(all(x.is_finite() and abs(x.as_tuple().exponent) <= 5000
                             for x in (actual, reported)) and
                         abs(Fraction(actual) - Fraction(reported)) <= Fraction(1, 10**10),
                         "Rust log comparison")
    need(not table, "Rust extra table")


def refuse(reason, operation):
    try:
        operation()
    except ValueError as error:
        need(str(error) == reason, f"unexpected diagnostic {error}")
        return
    raise ValueError(f"missed {reason}")


def controls(tracks):
    def reader(domain, name):
        n, f = encoders(domain)[name]
        return Decoder(list(records(points(domain, tracks), f)), n)

    low, short = reader("limited", "raw5"), reader("limited", "rank31")
    wrong = (32, 0, 0, 50, 18)
    need(low.candidates(wrong) == {18, 50}, "raw collision")
    refuse("ambiguous", lambda: low.recover(wrong))
    need(short.recover((*wrong[:-1], 30)) == 50 and
         short.recover((*wrong[:-1], 10)) == 18, "recovered label")
    broad = reader("broad", "raw6")
    need(broad.candidates((14, 0, 0, 100, 36)) == {36, 100}, "large-domain collision")
    # A six-spike source outside the restricted domain can silently mislead.
    need(short.recover((1, 0, 0, 100, 29)) == 49, "outside-domain warning")
    refuse("unattainable", lambda: short.recover((9, 8, 7, 14, 10)))
    for x in ((), (1, 0, 0, 49), (1, 0, 0, 49, 29, 0), None):
        refuse("field", lambda: short.recover(x))
    for k, size in enumerate(short.sizes):
        for wrong_value in (True, None, -1, size, 0.0):
            fields = [1, 0, 0, 49, 29]
            fields[k] = wrong_value
            refuse("field", lambda: short.recover(tuple(fields)))
    refuse("empty design", lambda: Decoder([], 1))
    refuse("unknown domain", lambda: encoders("draft"))


def analysis():
    raw = (HERE / "observations.json").read_bytes()
    need(hashlib.sha256(raw).hexdigest() ==
         "311e6cbcb83478faee1050baa56e8e155e71eb3472faa762d136836af02cb0ce", "observations")
    data = json.loads(raw)
    tracks = []
    for i in range(10):
        key = f"{i:02}"
        left, right = (data[v+"-"+key] for v in ("3.10.0", "3.11.0"))
        need(left == right and len(left["ticks"]) == 64, "paired schedule")
        tracks.append([(r[3], r[4]) for r in left["ticks"]])
    controls(tracks)
    # A call in a low-precision ambient context must not poison later calculations.
    test = [(k % 2, k, k, k, 0) for k in range(3)]
    with localcontext(Context(prec=6)):
        check = score(test, ((0,), (4,)))
    with localcontext(Context(prec=60)):
        need(check == score(test, ((0,), (4,))) and check["loss"] == "1.098612288668110", "precision")
        results = {d: study(d, tracks) for d in LOTS}
        rust = (HERE / "Rust.txt").read_text(encoding="ascii")
        rust_check(rust, results)
        refuse("Rust missing table", lambda: rust_check("\n".join(rust.splitlines()[1:]), results))
        refuse("Rust duplicate", lambda: rust_check(rust+rust, results))
        first, rest = rust.split("\n", 1)
        row = first.split()
        row[3] = str(1+int(row[3]))
        refuse("Rust pair count", lambda: rust_check(" ".join(row)+"\n"+rest, results))
        row = first.split()
        row[-1] = "NaN"
        refuse("Rust log comparison", lambda: rust_check(" ".join(row)+"\n"+rest, results))
    return results


if __name__ == "__main__":
    print(json.dumps(analysis(), sort_keys=True, indent=2))
