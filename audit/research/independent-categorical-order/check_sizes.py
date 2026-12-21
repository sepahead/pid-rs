"""Independent check of the smaller test files by truth tables and integer counts.

Every 1 in an agreement mask is a match. Source 1 uses the least significant
bit. In a count file 0 is the recorded value that matches. The target is last.
Only the stock reader's family order and count-file round trip use its
checked-in reference helpers. No figure, timing or statistical result here.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, gcd, prod
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "reference"))
import arithmetic
import wire


def need(test, reason):
    if not test:
        raise ValueError(reason)


def sets(n):
    """Filter all possible accept/reject tables, except at empty and full."""
    need(type(n) is int and 2 <= n <= 4, "number of sources")
    full = (1 << n)-1
    out = []
    for bits in range(1 << (full-1)):
        accepted = {full} | {j for j in range(1, full) if bits >> (j-1) & 1}
        if all((point | (1 << i)) in accepted for point in accepted for i in range(n)):
            out.append(accepted)
    need(len(out) == {2: 4, 3: 18, 4: 166}[n], "truth tables")
    return out


def marginals(k, cap, den=1, factors=()):
    if k == 0:
        yield factors, den
        return
    for b in range(2, 1 + cap // (den * 2**(k-1))):
        for a in range(1, b):
            if gcd(a, b) == 1:
                yield from marginals(k-1, cap, den*b, factors+((a, b),))


def table(factors):
    n = len(factors)-1
    return tuple(tuple(prod(a if bit == 0 else b-a for bit, (a, b) in
                            zip([0 if m >> i & 1 else 1 for i in range(n)] + [t],
                                factors, strict=True))
                       for m in range(1 << n)) for t in (0, 1))


def minimal(n, cap):
    # To be in a minimum collection a distribution has to refute
    # one implication at EACH middle rank. Give the target every
    # admissible marginal. Check all positive repetitions up to cap.
    small = Counter()
    viable = Counter()
    detectable = Counter()
    rank = n//2
    for factors, den in marginals(n+1, cap):
        a, b = table(factors)
        need(sum(a)+sum(b) == den and min(*a, *b) > 0 and gcd(*a, *b) == 1, "denominator")
        witnesses = []
        for weights in (a, b):
            won = set()
            for pattern in range(1, (1 << n)-1):
                accept = sum(w for m, w in enumerate(weights) if pattern & m == pattern)
                outside = sum(w for m, w in enumerate(weights) if m & ~pattern)
                if accept > outside:
                    won.add(pattern)
            need(all(a & b in (a, b) for a in won for b in won), "chain")
            witnesses.append(won)
        need(witnesses[0] == witnesses[1], "two targets")
        for size in range(den, cap+1, den):
            small[size] += 1
            if witnesses[0]:
                detectable[size] += 1
            if {rank, n-rank} <= {p.bit_count() for p in witnesses[0]}:
                viable[size] += 1
    need(viable and min(viable) == cap, "unexpected size")
    if n == 2:
        need(small == {8: 1, 12: 6} and viable == detectable == {12: 4}, "two-source search")
    else:
        need(small == {16: 1, 24: 8, 32: 9, 36: 24, 40: 16, 48: 65}, "three-source search")
        need(detectable == {40: 6, 48: 18} and viable == {48: 12}, "single and double tests")
    return dict(sorted(small.items())), dict(sorted(viable.items()))


def cross_check_rows(body, decoded):
    parsed = json.loads(body, object_pairs_hook=wire.unique_object)
    rows, total, lengths = arithmetic.typed_rows(parsed["rows"])
    need(all(type(c) is int for _, c in decoded)
         and tuple(rows) == decoded and total == sum(c for _, c in decoded), "second row reader")
    need(lengths == [2] * 4 and all(state in (("0",), ("1",))
         for key, _ in rows for state in key), "binary tokens")


def read(body):
    decoded = wire.decode(body)
    need(wire.encode(decoded) == body and len(decoded) == 16, "canonical word")
    cross_check_rows(body, decoded)
    joint = {(tuple(int(v[0]) for v in x[:3]), int(x[3][0])): value for x, value in decoded}
    need(set(joint) == set(product(product(range(2), repeat=3), range(2))), "positive support")
    total = sum(joint.values())
    need(total in (48, 256) and min(joint.values()) > 0, "table size")
    counts = [[sum(c for (s, t), c in joint.items() if s[i] == b) for b in (0, 1)] for i in range(3)]
    targets = [sum(c for (s, t), c in joint.items() if t == b) for b in (0, 1)]
    need(targets == [total//2]*2, "fair target")
    for (s, t), c in joint.items():
        need(c*total**3 == targets[t]*prod(col[v] for col, v in zip(counts, s, strict=True)),
             "mutual independence")
    return joint, total, tuple(col[0] // 2 for col in counts)


def check_word_set(payloads, observed, size):
    need(len(payloads) == 3 and len(set(payloads)) == 3, "different inputs")
    branches = arithmetic.lattice()[0]
    need(len(branches) == 18, "expected 18 families")
    rules = [{m for m in range(8) if any(m & group == group for group in family)}
             for family in branches]
    need({frozenset(s) for s in rules} == {frozenset(s) for s in sets(3)}, "truth table coverage")
    lines, profiles, marks = [], [], []
    for file_id, body in enumerate(payloads):
        joint, total, row = read(body)
        need(total == size, "count design")
        marks.append(row)
        profile = []
        for i, mask in enumerate(rules):
            u = v0 = v1 = 0
            for (s, t), value in joint.items():
                if sum((1-b) << j for j, b in enumerate(s)) in mask:
                    u += value
                    if t == 0:
                        v0 += value
                    else:
                        v1 += value
            need(2*v0 == 2*v1 == u, "target-specific counts")
            profile.append(v0)
            for target, v in enumerate([v0, v1]):
                lines.append(f"{file_id} {i} {target} {total} {u} {total//2} {v}\n")
        profiles.append(profile)
    need(len(lines) == 108 and "".join(lines).encode() == observed, "native counts")
    actual = [[all(p[i] <= p[j] for p in profiles) for j in range(18)] for i in range(18)]
    truth = [[a <= b for b in rules] for a in rules]
    need(actual == truth and sum(map(sum, truth)) == 129, "inclusion comparisons")
    lost = tuple(sum(not truth[i][j] and all(p[i] <= p[j] for k, p in enumerate(profiles) if k != d)
                     for i in range(18) for j in range(18)) for d in range(3))
    need(all(x > 0 for x in lost), "each distribution needed")
    gap = min(max(p[i]-p[j] for p in profiles)
              for i in range(18) for j in range(18) if not truth[i][j])
    first = (18, 12, 8) if size == 48 else (112, 64, 16)
    need(marks == [first, first[-1:]+first[:2], first[1:]+first[:1]], "source labels")
    need(lost == (15, 15, 15) and gap == (1 if size == 48 else 40), "losses and margin")
    return marks, lost, gap


def check_small(n, permutations, cases):
    rules = sets(n)
    need(len(permutations) == comb(n, n//2), "chain count")
    for seq in cases:
        scores = []
        for perm in permutations:
            need(set(perm) == set(range(n)) and len(perm) == n, "coordinate order")
            factors = tuple(seq[perm.index(i)] for i in range(n)) + ((1, 2),)
            a, b = table(factors)
            need(a == b and min(a) > 0, "target counts")
            scores.append([sum(a[m] for m in r) for r in rules])
        bad = Counter()
        for i, r in enumerate(rules):
            for j, s in enumerate(rules):
                if r <= s:
                    need(all(p[i] <= p[j] for p in scores), "lost valid implication")
                    continue
                failures = [d for d, p in enumerate(scores) if p[i] > p[j]]
                need(failures, "undetected failure")
                if len(failures) == 1:
                    bad[failures[0]] += 1
        need(set(bad) == set(range(len(permutations))), "removal")
        print(n, 2*sum(a), len(rules)**2, [bad[i] for i in range(len(permutations))])


def centered(n):
    half = [(1, 1 << (1 << j)) for j in range(1, n//2+1)]
    return [(b-a, b) for a, b in reversed(half)] + [(1, 2)]*(n%2) + half


def check_cuts(n, seq):
    need(type(seq) is list and len(seq) == n, "cut count")
    gaps = []
    for i in range(1, n):
        lhs = prod(Fraction(a, b) for a, b in seq[:i])
        rhs = 1-prod(Fraction(b-a, b) for a, b in seq[i:])
        need(lhs > rhs, "prefix failure")
        gaps.append((lhs-rhs)*prod(b for a, b in seq))
    return gaps


def prefixes():
    for n in range(2, 13):
        seq = centered(n)
        need(2*prod(b for a, b in seq) == 1 << ((4 << (n//2))-3+n%2), "observation count")
        gaps = check_cuts(n, seq)
        need(gaps == gaps[::-1] and len(gaps) == n-1, "reflection")
        if n == 4:
            need(gaps == [464, 1664, 464], "reflected margins")
    four = [(5, 6), (2, 3), (1, 3), (1, 6)]
    need(check_cuts(4, four) == [6, 36, 6], "four-source margins")
    check_small(2, [(0, 1), (1, 0)], [[(2, 3), (1, 2)], centered(2)])
    check_small(3, [(0, 1, 2), (2, 0, 1), (1, 2, 0)],
                [[(3, 4), (1, 2), (1, 3)], [(7, 8), (1, 2), (1, 8)], centered(3)])
    check_small(4, [(0, 1, 2, 3), (3, 0, 1, 2), (2, 0, 3, 1), (2, 3, 0, 1),
                    (1, 2, 3, 0), (1, 3, 0, 2)], [centered(4), four])


def classified(sequences):
    need(sequences, "empty collection")
    rules = sets(3)
    profiles = []
    for factors in sequences:
        a, b = table(factors + ((1, 2),))
        need(a == b and min(a) > 0, "positive counts")
        profiles.append([sum(a[m] for m in s) for s in rules])
    margins = [max(p[i]-p[j] for p in profiles)
               for i, x in enumerate(rules) for j, y in enumerate(rules) if not x <= y]
    need(len(margins) == 195, "false pairs")
    return sum(g <= 0 for g in margins), min(margins)


def variants():
    def rotations(start):
        return [start[i:]+start[:i] for i in range(3)]

    small = rotations(((4, 5), (1, 2), (1, 2))) + rotations(((1, 5), (1, 2), (1, 2)))
    tied = rotations(((2, 3), (1, 2), (1, 3)))
    need(classified(small) == (0, 1), "six tables of 40")
    need(classified(tied) == (6, 0), "three tables of 36")
    need(classified(rotations(((2, 3), (1, 2), (1, 4)))) == (0, 1), "alternative of 48")
    print("Six tables of 40 suffice. Three of 36 with both critical ties miss six false pairs.")


def controls():
    tested = []

    def reject(expected, fn, *args):
        try:
            fn(*args)
        except ValueError as ex:
            need(str(ex) == expected, "wrong reason: "+str(ex))
            tested.append(expected)
            return
        raise RuntimeError("missed "+expected)

    payloads = [(HERE / "compact" / f"chain-{j}.json").read_bytes() for j in (1, 2, 3)]
    stream = (HERE / "observed" / "compact-108.txt").read_bytes()
    reject("different inputs", check_word_set, [], b"", 48)
    reject("different inputs", check_word_set, payloads[:2]+payloads[:1], stream, 48)
    reject("native counts", check_word_set, payloads, b"", 48)
    reject("native counts", check_word_set, payloads, stream[:-1], 48)
    reject("native counts", check_word_set, payloads, stream.replace(b" 18\n", b" 17\n", 1), 48)
    reject("count design", check_word_set, payloads, stream, 256)
    reject("input length and line feed", read, payloads[0][:-1])
    reject("number of sources", sets, True)
    reject("empty collection", classified, [])
    reject("undetected failure", check_small, 2, [(0, 1), (0, 1)], [[(2, 3), (1, 2)]])
    # Swap one observation between source rows at each target. All single-variable
    # totals stay unchanged. Only the joint law violates the independence premise.
    rows = list(wire.decode(payloads[0]))
    rows[:4] = [(key, c+delta) for (key, c), delta in zip(rows[:4], (1, -1, -1, 1), strict=True)]
    reject("mutual independence", read, wire.encode(tuple(rows)))
    reject("prefix failure", check_cuts, 4, [(3, 4), (1, 2), (1, 2), (1, 4)])
    reject("prefix failure", check_cuts, 3, [(2, 3), (1, 2), (1, 3)])
    reject("cut count", check_cuts, 4, [])
    large = lost_when_omitted("tables")
    small = lost_when_omitted("compact")
    compare_omissions(large, small)
    reject("pairs lost", compare_omissions, large, large)
    reject("different losses at first file", compare_omissions, small, large)
    reject("worked counts", compare_omissions, large, (small[0], large[1]))
    need(len(tested) == 17, "missing refusal")
    print("Each omission loses 15 pairs, 14 shared across designs.")
    print("17 adverse cases rejected for their expected reasons.")
    raw = payloads[0]
    reject("second row reader", cross_check_rows, raw, wire.decode(payloads[1]))
    reject("repeated object member", read, raw.replace(b'"sources":3', b'"sources":3,"sources":3'))
    for wrong in (b'true', b'3.0'):
        reject("schema identity", read, raw.replace(b'"sources":3', b'"sources":' + wrong))
    # The complete wire format permits arbitrary admissible tokens. This test needs binary ones.
    padded = raw.replace(b'["0"]', b'["00"]')
    reject("binary tokens", read, padded)
    need(len(tested) == 22, "missing row refusal")
    print("Five further row and schema controls refused for the expected reasons.")


def lost_when_omitted(directory):
    # Directly apply each branch to the source states. Use target zero.
    families = arithmetic.lattice()[0]
    profiles = []
    for i in range(1, 4):
        rows = wire.decode((HERE / directory / f"chain-{i}.json").read_bytes())
        values = {}
        for family in families:
            values[family] = sum(count for key, count in rows if key[3] == ("0",) and any(
                all(key[j] == ("0",) for j in range(3) if branch >> j & 1) for branch in family))
        need(len(values) == 18, "named comparisons")
        profiles.append(values)
    lost = [{(a, b) for a in families for b in families
             if profiles[i][a] > profiles[i][b] and
             all(r[a] <= r[b] for k, r in enumerate(profiles) if k != i)}
            for i in range(3)]
    vectors = [tuple(r[f] for r in profiles) for f in ((1,), (5, 6), (3, 5, 6), (4,))]
    return lost, vectors


def compare_omissions(large, small):
    a, b = large[0], small[0]
    need(len(a) == len(b) == 3, "omitted files")
    for x, y in zip(a, b, strict=True):
        need(len(x) == len(y) == 15 and len(x & y) == 14, "pairs lost")
    need(a[0]-b[0] == {((3, 5, 6), (4,))} and b[0]-a[0] == {((1,), (5, 6))},
         "different losses at first file")
    need(large[1] == [(112, 16, 64), (15, 57, 63), (64, 64, 64), (16, 64, 112)]
         and small[1] == [(18, 8, 12), (7, 10, 12), (13, 13, 13), (8, 12, 18)],
         "worked counts")


def main():
    prefixes()
    variants()
    controls()
    for n, cap in ((2, 12), (3, 48)):
        print(n, minimal(n, cap))
    for directory, output, size in (("tables", "stock-108.txt", 256), ("compact", "compact-108.txt", 48)):
        payloads = [(HERE / directory / f"chain-{j}.json").read_bytes() for j in (1, 2, 3)]
        data = (HERE / "observed" / output).read_bytes()
        print(size, check_word_set(payloads, data, size))


if __name__ == "__main__":
    main()
