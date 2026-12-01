"""Check exact finite profiles on one occupied categorical table, with two through four sources."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
import json
import sys


def require(condition, label):
    if not condition:
        raise ValueError(label)


def admitted_truth_sets(n):
    full = (1 << n) - 1
    # A truth function is encoded by its set of accepted agreement patterns.
    edges = [(p, p | (1 << k)) for p in range(full + 1)
             for k in range(n) if not (p & (1 << k))]
    admitted = []
    for middle in range(1 << (full - 1)):
        bits = (middle << 1) | (1 << full)
        if all(not (bits & (1 << p)) or (bits & (1 << q)) for p, q in edges):
            admitted.append(frozenset(p for p in range(full + 1) if bits & (1 << p)))
    return admitted


def branch_truth_sets(n):
    # An independent enumeration of minimal nonempty source-mask families.
    full = (1 << n) - 1
    families = []
    for size in range(1, comb(n,n // 2) + 1):
        for family in combinations(range(1, full + 1), size):
            if any((a & b) in (a, b) for a, b in combinations(family, 2)):
                continue
            families.append(frozenset(p for p in range(full + 1)
                                      if any((a & p) == a for a in family)))
    return families


def verify_design(n, chains):
    full = (1 << n) - 1
    width = comb(n, n // 2)
    require(type(chains) is list and len(chains) == width, "width")
    for chain in chains:
        require(type(chain) is list and chain, "empty chain")
        require(all(type(p) is int and 0 < p < full for p in chain), "agreement pattern")
        require(all((a & b) == a and a != b for a,b in zip(chain,chain[1:])), "nesting")
    require(Counter(p for chain in chains for p in chain) ==
            Counter(range(1, full)), "partition")
    truth = admitted_truth_sets(n)
    branches = branch_truth_sets(n)
    require(len(truth) == len(branches) and set(branches) == set(truth), "rule enumeration")
    require(len(truth) == {2:4, 3:18, 4:166}[n], "registered sizes")
    rows = []
    for target, chain in enumerate(chains):
        for pattern in [full, *chain]:
            sources = tuple(int(not (pattern & (1 << k))) for k in range(n))
            rows.append((sources, target))
    require(len(set(rows)) == len(rows) == (1 << n) - 2 + width, "occupied rows")
    require(len({s for s,t in rows}) == (1 << n) - 1, "source support")
    # Read observed categorical values against a real common zero-source query.
    def agreement(row):
        return sum(1 << k for k, value in enumerate(row) if value == 0)
    inverse = {f:i for i,f in enumerate(truth)}
    totals = Counter(t for _,t in rows)
    counts = [tuple(sum(t == y and agreement(s) in f for s,t in rows)
                    for y in range(width)) for f in truth]
    require(all(0 < v <= totals[y] for xs in counts for y,v in enumerate(xs)), "finite terms")
    pairs = [(i,j) for i in range(len(truth)) for j in range(len(truth))]
    def compare(a,b):
        return all(x <= y for x,y in zip(a,b))
    true_pairs = {(i,j) for i,j in pairs if truth[i] <= truth[j]}
    observed = {(i,j) for i,j in pairs if compare(counts[i],counts[j])}
    require(observed == true_pairs, "count order")
    # Comparing V/T with the same positive T per coordinate orders counts identically.
    # log(T/V) reverses that order. Cross-products avoid all logarithms and rounding.
    require(all(all(totals[y]*counts[j][y] >= totals[y]*counts[i][y]
                    for y in range(width)) == ((i,j) in true_pairs)
                for i,j in pairs), "misinformative ratios")
    signed_equal = 0
    for i,j in pairs:
        a,b = counts[i],counts[j]
        left = [x * sum(b) for x in a]
        right = [x * sum(a) for x in b]
        require(compare(left,right) == (left == right), "all-target signed normalization")
        signed_equal += left == right
    signed_failures = sum(1 for i,j in true_pairs if any(x*sum(counts[j])!=y*sum(counts[i])
                          for x,y in zip(counts[i],counts[j])))
    deleted = []
    for x in range(width):
        wrong = sum((all(a <= b for k,(a,b) in enumerate(zip(counts[i],counts[j])) if k != x))
                    != ((i,j) in true_pairs) for i,j in pairs)
        require(wrong > 0, "target deletion")
        deleted.append(wrong)
    for p in range(1,full):
        hi = frozenset(q for q in range(1, full+1) if q & p == p)
        lo = hi - {p}
        a, b = counts[inverse[hi]], counts[inverse[lo]]
        require(sum(x-y for x,y in zip(a,b)) == 1 and all(x>=y for x,y in zip(a,b)),
                "one essential row")
    require(observed != {(j,i) for i,j in true_pairs}, "transpose")
    require(signed_failures > 0, "signed order differs")
    return dict(n=n, rules=len(truth), compared_pairs=len(pairs), true_pairs=len(true_pairs),
                false_pairs=len(pairs)-len(true_pairs), target_values=width, occupied_keys=len(rows),
                source_vectors=len({s for s,t in rows}), signed_equal_ordered_pairs=signed_equal,
                true_count_pairs_with_distinct_signed_profiles=signed_failures,
                wrong_after_omitting_each_target=deleted,
                indispensable_proper_patterns=full-1, chains=chains)


def bad_structures(n, chains):
    # Distinguish a deficient dimension, double counting, a missing pattern, a constant
    # pattern, a reversed chain and a noninteger disguised as a bit.
    import copy
    mutants = []
    mutants.append(chains[:-1])
    for operation in ("duplicate","missing","zero","reverse","boolean"):
        altered = copy.deepcopy(chains)
        k = next(i for i,ch in enumerate(chains) if len(ch)>=2)
        if operation=="duplicate":
            altered[k].insert(1,altered[k][0])
        elif operation=="missing":
            altered[k].pop()
        elif operation=="zero":
            altered[k][0]=0
        elif operation=="reverse":
            altered[k].reverse()
        else:
            altered[k][0]=True
        mutants.append(altered)
    reasons = []
    for altered in mutants:
        try:
            verify_design(n,altered)
        except ValueError as exc:
            reasons.append(str(exc))
        else:
            raise ValueError("invalid archive accepted")
    return reasons


def main():
    raw = Path(sys.argv[1]).read_bytes()
    require(len(raw) <= 4096, "payload cap")
    def distinct(pairs):
        out = dict(pairs)
        require(len(pairs)==len(out), "duplicate JSON key")
        return out
    obj = json.loads(raw,object_pairs_hook=distinct)
    require(type(obj) is dict and set(obj) == {"2","3","4"}, "sizes")
    cases = [verify_design(n,obj[str(n)]) for n in (2,3,4)]
    adverse = bad_structures(4,obj["4"])
    print(json.dumps(dict(payload_sha256=sha256(raw).hexdigest(),cases=cases,
                          rejected_adverse_designs=adverse),sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
