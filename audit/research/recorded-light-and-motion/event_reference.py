"""Exact count products for the effect of replacing the two measured motion sources.

Supply the original UCI 864 ZIP. No download or output write is implicit.
Python integers represent every input multiplicity and rational product.
"""
import argparse
import csv
from collections import Counter
from datetime import datetime
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from io import BytesIO, TextIOWrapper
from itertools import combinations, combinations_with_replacement, product
import json
from math import prod
from pathlib import Path
from zipfile import ZipFile


ONE = Fraction(1)
SCALE = 10**12
ZIP_HASH = "a0db79ee96ea297c22458ac77a28fba20d41246e75d24b2655ca3ab624cc08fd"
CSV_HASH = "c090ee5c94b61762bfec9d22767864490b51030f98cca030f02822468db25d9c"
MARGINAL_NAMES = {(1, 2): "shared", (1,): "unique_first", (2,): "unique_second", (3,): "synergy"}


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def precedes(lower, upper):
    return all(any(part & branch == part for part in lower) for branch in upper)


@lru_cache(maxsize=3)
def lattice(n):
    branches = tuple(range(1, 2**n))
    nodes = []
    for size in range(1, len(branches) + 1):
        for family in combinations(branches, size):
            if all(a & b not in (a, b) for a, b in combinations(family, 2)):
                nodes.append(family)
    lower = {b: tuple(a for a in nodes if a != b and precedes(a, b)) for b in nodes}
    return tuple(sorted(nodes, key=lambda b: (len(lower[b]), b))), lower


def frozen(table):
    return tuple(sorted(table.items()))


def project(table, indices):
    counted = Counter()
    for row, weight in table:
        counted[tuple(row[i] for i in indices)] += weight
    return frozen(counted)


@lru_cache(maxsize=768)
def signed_products(table):
    """Return exponentials of N times the mean event value and its signed atom."""
    n = len(table[0][0]) - 1
    nodes, lower = lattice(n)
    total = sum(weight for _, weight in table)
    target = Counter()
    for row, weight in table:
        require(len(row) == n + 1 and type(weight) is int and weight > 0, "malformed positive count")
        target[row[-1]] += weight
    event_products = {node: ONE for node in nodes}
    for anchor, multiplicity in table:
        # The complete equality pattern, computed once per occupied comparison row.
        agreement = Counter()
        for row, weight in table:
            mask = sum(1 << i for i in range(n) if row[i] == anchor[i])
            agreement[mask, row[-1] == anchor[-1]] += weight
        for node in nodes:
            both = other = 0
            for (mask, target_agrees), weight in agreement.items():
                if any(branch & mask == branch for branch in node):
                    if target_agrees:
                        both += weight
                    else:
                        other += weight
            require(both >= multiplicity, "an occupied anchor must count itself")
            factor = Fraction(total * both, (both + other) * target[anchor[-1]])
            event_products[node] *= factor**multiplicity
    atoms = {}
    for node in nodes:
        atoms[node] = event_products[node] / prod((atoms[a] for a in lower[node]), start=ONE)
    return event_products, atoms


def magnitude(factor):
    return max(factor, ONE / factor)


def branch_group(node):
    # Full ordering is X, A, B. Discard complete branches that use X.
    measured = tuple(b >> 1 for b in node if b & 1 == 0)
    return MARGINAL_NAMES[measured] if measured else "outside"


def node_name(node):
    return "+".join("".join("XAB"[i] for i in range(3) if mask & 1 << i) for mask in node)


def calculations(table):
    original = frozen(table)
    marginal = project(original, (1, 2, 3))
    collapsed = Counter()
    source_counts = Counter()
    for (x, a, b, t), weight in original:
        collapsed[x, 0, 0, t] += weight
        source_counts[a, b] += weight
    total = sum(source_counts.values())
    nuisance_entropy = prod((Fraction(total, count)**count for count in source_counts.values()), start=ONE)
    before, before_atoms = signed_products(original)
    after, after_atoms = signed_products(frozen(collapsed))
    measured, measured_atoms = signed_products(marginal)
    marginal_atoms = {name: measured_atoms[node] for node, name in MARGINAL_NAMES.items()}
    differences = {node: before_atoms[node] / after_atoms[node] for node in before_atoms}
    information = measured[(3,)]
    lost = before[(7,)] / after[(7,)]
    movement = prod(map(magnitude, differences.values()), start=ONE)
    marginal_movement = prod(map(magnitude, marginal_atoms.values()), start=ONE)
    lower = marginal_movement * magnitude(lost / information)
    upper = nuisance_entropy**4 / information
    groups = {name: [] for name in (*marginal_atoms, "outside")}
    for node in differences:
        groups[branch_group(node)].append(node)
    for name, members in groups.items():
        observed = prod((differences[node] for node in members), start=ONE)
        expected = lost / information if name == "outside" else marginal_atoms[name]
        require(observed == expected, "signed group sum failed for " + name)
    require(lower <= movement <= upper, "an exact movement bound failed")
    require(information >= 1 and lost >= 1, "negative mutual information")
    if len({row[0] for row, _ in original}) == 1:
        require(movement == marginal_movement, "a constant completion did not attain the minimum")
    if len(source_counts) == 1 or len({row[-1] for row, _ in original}) == 1:
        require(movement == 1, "degenerate marginal should have zero movement")
    return (
        {"I": information, "H": nuisance_entropy, "L": marginal_movement, "D": movement,
         "lost": lost, "lower": lower, "upper": upper},
        marginal_atoms, groups, before_atoms, after_atoms, differences,
    )


def small_log_bounds(x):
    # For 1 <= x <= 2 the positive series ratio is at most 1/9.
    z = (x - 1) / (x + 1)
    require(0 <= z <= Fraction(1, 3), "series outside its proved range")
    square = z * z
    power = z
    lower = Fraction(0)
    count = 40
    for i in range(count):
        lower += 2 * power / (2*i + 1)
        power *= square
    return lower, lower + 2 * power / ((2*count + 1) * (1 - square))


LOG2 = small_log_bounds(Fraction(2))


@lru_cache(maxsize=512)
def grid(value, total):
    """Outward [floor,ceil] on the 10^-12 nat grid; refuse uncertain integer endpoints."""
    if value == 1:
        return [0, 0]
    a, b = value.numerator, value.denominator
    shift = a.bit_length() - b.bit_length()
    if shift >= 0:
        b <<= shift
    else:
        a <<= -shift
    if a < b:
        a *= 2
        shift -= 1
    require(b <= a < 2*b, "binary normalization")
    scale = 1 << 84
    lo, rem = divmod(a * scale, b)
    hi = lo + (rem != 0)
    lower = small_log_bounds(Fraction(lo, scale))[0] + shift * LOG2[shift < 0]
    upper = small_log_bounds(Fraction(hi, scale))[1] + shift * LOG2[shift >= 0]
    low, high = lower * SCALE / total, upper * SCALE / total
    low_cell, high_cell = low // 1, high // 1
    require(low_cell == high_cell and low < high and -(-low // 1) == -(-high // 1),
            "precision cannot determine the two integer endpoints")
    return [low_cell, -(-high // 1)]


def donor(path):
    word = path.read_bytes()
    require(sha256(word).hexdigest() == ZIP_HASH, "wrong UCI ZIP bytes")
    with ZipFile(BytesIO(word)) as archive:
        require(archive.namelist() == ["Occupancy_Estimation.csv"], "wrong ZIP members")
        csv_bytes = archive.read(archive.namelist()[0])
    require(sha256(csv_bytes).hexdigest() == CSV_HASH, "wrong donor CSV bytes")
    matrix = [[0]*4 for _ in range(4)]
    dates = Counter()
    times = []
    stream = TextIOWrapper(BytesIO(csv_bytes), encoding="utf-8", newline="")
    for row in csv.DictReader(stream):
        a, b, t = [int(row[k]) for k in ("S6_PIR", "S7_PIR", "Room_Occupancy_Count")]
        require(a in (0, 1) and b in (0, 1) and 0 <= t < 4, "unexpected donor category")
        matrix[2*a+b][t] += 1
        dates[row["Date"]] += 1
        times.append(datetime.strptime(row["Date"] + " " + row["Time"], "%Y/%m/%d %H:%M:%S"))
    gaps = [int((y-x).total_seconds()) for x, y in zip(times, times[1:])]
    require(len(times) == sum(map(sum, matrix)) and min(gaps) >= 0, "row order or count")
    longest = max(gaps)
    at = gaps.index(longest)
    return matrix, dict(sorted(dates.items())), longest, [v.isoformat(" ") for v in times[at:at+2]]


def partitions(n):
    """One restricted-growth word for every partition of n row indices."""
    def extend(prefix, largest):
        if len(prefix) == n:
            yield prefix
            return
        for label in range(largest + 2):
            yield from extend(prefix + (label,), max(largest, label))
    yield from extend((0,), 0)


def enumerate_small():
    patterns = tuple(product((0, 1), repeat=3))
    marginals = completions = 0
    by_total = {}
    for n in range(1, 5):
        blocks = tuple(partitions(n))
        count = 0
        for rows in combinations_with_replacement(patterns, n):
            count += 1
            for labels in blocks:
                complete = Counter((x, *z) for x, z in zip(labels, rows))
                calculations(complete)
        marginals += count
        completions += count * len(blocks)
        by_total[str(n)] = {"marginals": count, "partitions_each": len(blocks),
                            "completions": count * len(blocks)}
    return {"marginals": marginals, "completions": completions}, by_total


def complete(marginal, policy):
    out = Counter()
    for (a, b, t), count in marginal.items():
        x = {"constant": 0, "target": t, "parity": a ^ t}[policy]
        out[x, a, b, t] += count
    return out


def measured_case(table):
    total = sum(table.values())
    real, atoms, groups, before, after, delta = calculations(table)
    headline = {key: grid(r, total) for key, r in real.items()}
    headline["atoms"] = {k: grid(r, total) for k, r in atoms.items()}
    headline["group_sizes"] = {k: len(v) for k, v in groups.items()}
    details = {
        "N": total, "counts_X_A_B_T": [[*z, count] for z, count in sorted(table.items())],
        "group_members": {k: [node_name(n) for n in ns] for k, ns in groups.items()},
        "group_mean_change": {
            k: grid(prod((delta[n] for n in nodes), start=ONE), total * len(nodes))
            for k, nodes in groups.items()
        },
        "old_new_then_old_minus_new": {
            node_name(n): [grid(before[n], total), grid(after[n], total), grid(delta[n], total)]
            for n in before
        },
        "L_equals_I_exactly": real["L"] == real["I"],
        "D_equals_lower_exactly": real["D"] == real["lower"],
    }
    return headline, details


def compute(archive):
    matrix, dates, gap, times = donor(archive)
    measured = Counter({(i//2,i%2,t):v for i,row in enumerate(matrix) for t,v in enumerate(row) if v})
    xor = Counter((a, b, a ^ b) for a, b in product((0, 1), repeat=2))
    copied = Counter((a, b, a) for a, b in product((0, 1), repeat=2))
    independent = Counter(product((0, 1), repeat=3))
    cases = {"uci_constant": (measured,"constant"), "uci_target": (measured,"target"),
             "xor_constant": (xor,"constant"), "copy_constant": (copied,"constant"),
             "independent_constant": (independent,"constant"),
             "independent_parity": (independent,"parity")}
    scientific = {"denominator": SCALE, "raw_csv": CSV_HASH, "raw_zip": ZIP_HASH, "matrix": matrix,
                  "dates": dates, "largest_gap_seconds": gap, "cases": {}}
    other = {"interval_unit": "integer multiples of 1e-12 nat", "largest_gap_endpoints": times,
             "source_order": ["X", "A=S6_PIR", "B=S7_PIR", "T=Room_Occupancy_Count"], "cases": {}}
    for name, (marginal, policy) in cases.items():
        brief, detailed = measured_case(complete(marginal, policy))
        scientific["cases"][name], other["cases"][name] = brief, detailed
    scientific["exhaustive"], other["census_by_total"] = enumerate_small()
    return scientific, other


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="unchanged original UCI 864 ZIP")
    parser.add_argument("--details", type=Path, help="separately write all named atom changes")
    args = parser.parse_args()
    main_result, detail_result = compute(args.archive)
    if args.details:
        args.details.write_text(json.dumps(detail_result, sort_keys=True, indent=2) + "\n")
    print(json.dumps(main_result, sort_keys=True, indent=2))
