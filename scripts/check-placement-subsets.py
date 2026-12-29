#!/usr/bin/env python3
"""Check placement examples, log ratios and their printed decimal values."""

import argparse
from collections import Counter
from copy import deepcopy
from fractions import Fraction as Q
import hashlib
from itertools import combinations, permutations, product
import json
from functools import lru_cache
from math import isfinite, log, prod
from pathlib import Path
import re
import subprocess
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md"
FIXTURE = "82a837415b56c3646386a5c3e6fe28a492906c164edc461249bab7844aa4ebda"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def bits(width):
    return product((0, 1), repeat=width)


def subsets(width):
    return [s for n in range(width + 1) for s in combinations(range(width), n)]


def score(rows, selected):
    """Return exp(N I), false alarms and misses. Zero wins a tied vote."""
    totals = Counter(y for _, y in rows)
    table = Counter((tuple(x[i] for i in selected), y) for x, y in rows)
    ratio, false, missed = Q(1), 0, 0
    for value in {x for x, _ in table}:
        zero, one = (table[value, y] for y in (0, 1))
        if one > zero:
            false += zero
        else:
            missed += one
        for y, count in enumerate((zero, one)):
            if count:
                ratio *= Q(count * len(rows), (zero + one) * totals[y]) ** count
    return ratio, false, missed


def greedy(values, width, budget):
    paths = {()}
    for step in range(budget):
        following = set()
        for path in paths:
            scores = {i: values[tuple(sorted(path + (i,)))][0]
                      for i in range(width) if i not in path}
            best = max(scores.values())
            following.update(path + (i,) for i, value in scores.items() if value == best)
        require(following and all(len(p) == step + 1 for p in following), "empty search")
        paths = following
    return paths


def independent(rows, indices):
    """Test full conditional factorization on binary variables, including absent cells."""
    for y in (0, 1):
        inputs = [x for x, target in rows if target == y]
        require(inputs, "missing target")
        for values in bits(len(indices)):
            pairs = list(zip(indices, values, strict=True))
            joint = sum(all(x[i] == v for i, v in pairs) for x in inputs)
            rhs = 1
            for i, v in pairs:
                rhs *= sum(x[i] == v for x in inputs)
            if joint * len(inputs)**(len(indices) - 1) != rhs:
                return False
    return True


def parity_rows():
    return [(x + (y ^ (trial < 3),), y)
            for x in bits(3) for y in (sum(x) % 2,) for trial in range(8)]


def parity(rows):
    require(len(rows) == 64 and Counter(x[:3] for x, _ in rows) ==
            Counter({x: 8 for x in bits(3)}), "wrong parity counts")
    require(all(sum(x[:3]) % 2 == y for x, y in rows), "wrong parity target")
    require(Counter(x[:3] for x, y in rows if x[3] != y) ==
            Counter({x: 3 for x in bits(3)}), "wrong flip counts")
    pairs = [independent(rows, ij) for ij in combinations(range(4), 2)]
    require(pairs == [True] * 6 and not independent(rows, (0, 1, 2, 3)),
            "pairwise and mutual independence")
    values = {s: score(rows, s) for s in subsets(4)}
    low = Q(5, 4)**40 * Q(3, 4)**24
    require(1 < low and low**20 < 2**64, "greedy ratio")
    expected = Counter({(2**64, 0, 0): 2, (low, 12, 12): 7, (1, 0, 32): 7})
    require(Counter(values.values()) == expected, "subset results")
    for s, value in values.items():
        goal = (2**64, 0, 0) if s[:3] == (0, 1, 2) else (
            (low, 12, 12) if 3 in s else (1, 0, 32))
        require(value == goal, "subset identity")
    paths = greedy(values, 4, 3)
    require(paths == {(3,) + p for p in permutations(range(3), 2)}, "greedy ties")
    return log(low) / 64


def xor():
    rows = [(x, x[0] ^ x[1]) for x in bits(2)]
    values = {s: score(rows, s) for s in subsets(2)}
    require([values[s][0] for s in subsets(2)] == [1, 1, 1, 16], "XOR gains")
    require(greedy(values, 2, 2) == {(0, 1), (1, 0)}, "XOR still optimal")
    # Randomly recording one sensor cannot identify the pair.
    null = [(x, y) for x in bits(2) for y in (0, 1)]
    for i in (0, 1):
        require(Counter((x[i], y) for x, y in rows * 2) ==
                Counter((x[i], y) for x, y in null), "single-sensor match")
    require(score(null, (0, 1))[0] == 1, "joint independence")
    noise = [((z, z), y) for z, y in bits(2)]
    require(not independent(noise, (0, 1)) and
            [score(noise, s)[0] for s in subsets(2)] == [1] * 4, "flat submodular example")


def acquisition():
    rows = [((int(i == 0), y if i == 0 else 0), y) for y in (0, 1) for i in range(4)]
    gains = []
    for h in (0, 1):
        group = [(x, y) for x, y in rows if x[0] == h]
        # Gains in products for the whole population. A purchase costs ln(2)/2 per row.
        gains.append(score(group, (1,))[0] / (2 ** (len(group) // 2)))
    require(gains == [Q(1, 8), 2] and gains[0] * gains[1] == Q(1, 4),
            "conditional purchase")
    require(score(rows, (0, 1))[0] / score(rows, (0,))[0] == 4, "average before cost")


def overlap():
    # The target is a pair. Count the MGW matching union once at every supported query.
    for copy in (False, True):
        table = [(pair[0], pair if copy else 0, pair) for pair in bits(2)]
        for a, b, t in table:
            pooled = [y for u, v, y in table if u == a or v == b]
            shared = Q(pooled.count(t) * 4, len(pooled))
            exact = [y for u, v, y in table if u == a and v == b]
            added = Q(exact.count(t) * 2, len(exact))
            require((shared, added) == ((2, 2) if copy else (1, 1)), "shared and added")


def observations(row):
    """Match the cited construction. Each instrument reveals one truth coordinate."""
    data = row.get("pre_fusion_observations")
    keys = ("visual_cartesian_enu_m", "radar_polar_range_azimuth_elevation",
            "acoustic_cartesian_enu_m")
    require(type(data) is dict and set(data) == set(keys), "observation keys")
    visual, radar, acoustic = (data[key] for key in keys)
    for vector in (visual, radar, acoustic):
        require(type(vector) is list and len(vector) == 3 and
                all(type(x) is float and isfinite(x) for x in vector), "observation shape")
    # Range measures distance east only on this positive, aligned ray.
    require(radar[1:] == [0, 0] and radar[0] > 0, "east axis")
    readings = visual[1], radar[0], acoustic[2]
    bits3 = [int(x <= y) for x, y in zip(readings, (1, 50, 1), strict=True)]
    require(bits3 == row["sources"], "observation labels")
    east, north, up = row["truth_enu_m"]
    require(east in (49, 51) and north in (0, 2) and up in (0, 2) and
            visual == [50, north, 1] and radar[0] == east and
            acoustic == [50, 1, up], "fixture geometry")


def test_observations(row):
    """Mutate after reading. A failed file digest would not exercise the calculation."""
    visual, radar, acoustic = ("visual_cartesian_enu_m", "radar_polar_range_azimuth_elevation",
                                "acoustic_cartesian_enu_m")
    mutations = (
        (radar, 1, 0.1, "east axis"),
        (radar, 2, -0.1, "east axis"),
        (radar, 0, -51.0, "east axis"),
        (visual, 1, 0.0, "observation labels"),
        (acoustic, 2, 0.0, "observation labels"),
        (radar, 0, 49.0, "observation labels"),
        (visual, 0, 49.0, "fixture geometry"),
        (acoustic, 1, 1.5, "fixture geometry"),
        (radar, 0, 52.0, "fixture geometry"),
        (radar, 1, False, "observation shape"),
        (visual, 1, float("nan"), "observation shape"),
        (radar, 0, float("inf"), "observation shape"),
    )
    observations(row)
    checked = 0
    key = "pre_fusion_observations"
    for sensor, index, value, reason in mutations:
        bad = deepcopy(row)
        vector = bad[key][sensor]
        require(vector[index] != value or type(vector[index]) is not type(value),
                "inactive observation control")
        vector[index] = value
        checked += rejects(reason, observations, bad)
    bad = deepcopy(row)
    bad[key][visual], bad[key][acoustic] = bad[key][acoustic], bad[key][visual]
    checked += rejects("observation labels", observations, bad)
    bad = deepcopy(row)
    del bad[key][visual]
    checked += rejects("observation keys", observations, bad)
    bad = deepcopy(row)
    bad[key][radar].pop()
    checked += rejects("observation shape", observations, bad)
    bad = deepcopy(row)
    bad["truth_enu_m"][0] = 52.0
    checked += rejects("fixture geometry", observations, bad)
    bad = deepcopy(row)
    bad["sources"][0] ^= 1
    checked += rejects("observation labels", observations, bad)
    observations(row)
    require(checked == 17, "incomplete observation controls")
    print(f"Rejected {checked} changed copies of the first observation.")


def fixture(path, self_test):
    require(path.is_file() and not path.is_symlink(), "expected direct fixture file")
    raw = path.read_bytes()
    require(len(raw) == 64218 and hashlib.sha256(raw).hexdigest() == FIXTURE, "fixture identity")

    def unique(pairs):
        require(len(dict(pairs)) == len(pairs), "duplicate fixture key")
        return dict(pairs)

    rows = json.loads(raw, object_pairs_hook=unique)["rows"]
    result = []
    for index, row in enumerate(rows):
        xyz = row["truth_enu_m"]
        bits3 = row["sources"]
        targets = (row["horizontal_incursion"], row["volumetric_incursion"])
        ids = row["cell_index"], row["replicate_index"]
        require(type(bits3) is list and len(bits3) == 3 and
                all(type(v) is int and v in (0, 1) for v in (*bits3, *targets)) and
                all(type(v) is int for v in ids) and ids == divmod(index, 8), "typed fixture")
        require(type(xyz) is list and len(xyz) == 3 and
                all(type(v) is float and isfinite(v) for v in xyz), "truth shape")
        observations(row)
        east, north, up = xyz
        horizontal = int(east <= 50 and north <= 1)
        require(targets == (horizontal, int(horizontal == 1 and up <= 1)), "truth thresholds")
        result.append((*bits3, *targets))
    require(len(result) == 64, "fixture length")
    if self_test:
        test_observations(rows[0])
    return result


def read_printed_table(text):
    start = text.index("Every source cell appears eight times:")
    end = text.index("The producer reports", start)
    lines = [line for line in text[start:end].splitlines() if line.startswith("|")]
    require(len(lines) == 10 and lines[0] == "| `V` | `R` | `A` | `T_H` | `T_V` | Repetitions |",
            "source and target order")
    rows = []
    for line in lines[2:]:
        require(re.fullmatch(r"\|(?: [01] \|){5} 8 \|", line), "table field")
        rows.extend([tuple(map(int, line.split("|")[1:6]))] * 8)
    return rows


def compare_targets(rows):
    require(len(rows) == 64 and [r[:3] for r in rows] ==
            [x for x in bits(3) for _ in range(8)], "fixture cells")
    require(all((h, z) == (v * r, v * r * a) for v, r, a, h, z in rows), "fixture labels")
    observations = []
    for k in (3, 4):
        law = [(r[:3], r[k]) for r in rows]
        pair = score(law, (0, 1))[0]
        triple = score(law, (0, 1, 2))[0]
        p = Q(1, 4 if k == 3 else 8)
        m = int(64 * p)
        require(triple == p**(-m) * (1 - p)**(m - 64), "entropy of fixed target")
        require(triple / pair == (1 if k == 3 else 2**16), "acoustic increment")
        if k == 3:
            radar = score(law, (1,))[0]
            given_visual = pair / score(law, (0,))[0]
            require(not independent(law, (0, 1)) and radar < given_visual == 2**32,
                    "horizontal increasing returns")
            require(f"{log(radar) / 64:.6f}" == "0.215762", "radar display")
        observations.append((log(pair) / 64, log(triple) / 64))
    return observations


def event_sets(width):
    """Sets of match patterns for each nonempty family of incomparable groups."""
    groups = subsets(width)[1:]
    events = {}
    for size in range(1, len(groups) + 1):
        for family in combinations(groups, size):
            if any(set(a) <= set(b) for a, b in permutations(family, 2)):
                continue
            # A matching row counts once even if two groups match.
            # Galadriel orders groups by the mask V=1, R=2, A=4.
            groups_by_mask = sorted(family, key=lambda a: sum(1 << i for i in a))
            name = "".join("{" + ",".join("VRA"[i] for i in a) + "}" for a in groups_by_mask)
            events[name] = frozenset(pattern for pattern in groups
                                     if any(set(a) <= set(pattern) for a in family))
    require(len(set(events.values())) == len(events) == {2: 4, 3: 18}[width], "antichains")
    # Earlier events contain more patterns, so strict supersets always precede this entry.
    return dict(sorted(events.items(), key=lambda item: -len(item[1])))


def local_factors(cases, events, anchor):
    """All values are rational arguments of natural logs, in source order V,R[,A]."""
    query, target = anchor
    patterns = [tuple(i for i, a in enumerate(query) if a == other[i]) for other, _ in cases]
    same = [value == target for _, value in cases]
    atoms, cumulative = {}, {}
    for name, event in events.items():
        hit = [pattern in event for pattern in patterns]
        joint = sum(a and b for a, b in zip(hit, same, strict=True))
        require(joint > 0, "missing anchor")
        parent = (Q(len(cases), sum(hit)), Q(sum(same), joint))
        cumulative[name] = parent
        lower = [pair for key, pair in atoms.items() if events[key] > event]
        parts = tuple(x / prod(pair[c] for pair in lower) for c, x in enumerate(parent))
        require(min(parts) >= 1, "negative component")
        atoms[name] = parts
    for name, event in events.items():
        for c in range(2):
            require(prod(pair[c] for key, pair in atoms.items() if events[key] >= event)
                    == cumulative[name][c], "local reconstruction")
    return cumulative, atoms


def small_log(x):
    """Rational bounds on ln(x), 1 <= x <= 2. Bound the omitted tail by a geometric sum."""
    require(1 <= x <= 2, "log range")
    z = (x - 1) / (x + 1)
    lo = 2 * sum(z**i / i for i in range(1, 50, 2))
    return lo, lo + 2 * z**51 / (51 * (1 - z*z))


@lru_cache(maxsize=256)
def log_bounds(x):
    require(type(x) is Q and x > 0, "expected positive rational")
    if x < 1:
        lower, upper = log_bounds(1 / x)
        return -upper, -lower
    n = 0
    while x > 2:
        x /= 2
        n += 1
    return tuple(a + n * b for a, b in zip(small_log(x), small_log(Q(2)), strict=True))


def rounded(x, count=1):
    """Nine places. Both rational endpoints must lie strictly inside one rounding bin."""
    lo, hi = (v * 10**9 / count for v in log_bounds(x))
    k = round(lo)
    require(2*k - 1 < 2*lo <= 2*hi < 2*k + 1, "uncertain rounding")
    return ("-" if k < 0 else "") + f"{abs(k) // 10**9}.{abs(k) % 10**9:09d}"


def components(pair):
    plus, minus = pair
    return plus, minus, plus / minus


def compact_decimal(x):
    return "0" if x == 1 else rounded(x)


def formula(x):
    if x == 1:
        return "0"
    argument = str(x) if x.denominator == 1 else f"({x})"
    return rf"\ln{argument}\approx {rounded(x)}"


def expected_tables(rows):
    """Compute local and average columns from the displayed 64-row table."""
    tables = {}
    for width in (2, 3):
        mass = Counter((r[:width], r[width + 1]) for r in rows)
        require(len(mass) == 2**width and set(mass.values()) == {64 // len(mass)}, "uniform cells")
        cases = sorted(mass)
        events = event_sets(width)
        local = {case: local_factors(cases, events, case) for case in cases}
        totals = {name: tuple(prod(atoms[name][c] for _, atoms in local.values()) for c in (0, 1))
                  for name in events}
        means = {name: tuple(rounded(x, len(cases)) for x in components(pair))
                 for name, pair in totals.items()}
        tables[width] = local, means
        # The target is a deterministic function of the selected inputs in each study.
        counts = Counter(y for _, y in cases)
        ratio = prod(Q(len(cases), n)**n for n in counts.values())
        require(prod(a / b for a, b in totals.values()) == ratio, "joint reconstruction")
        if width == 2:
            lo, hi = (b * 10**17 / len(cases) for b in log_bounds(ratio))
            require(56233514461880835 < lo <= hi < 56233514461880836, "entropy digits")
            require(rounded(ratio, 4) == "0.562335145", "entropy rounding")
            require(sum(Q(row[2]) for row in means.values()) == Q("0.562335144"), "display sum")
        else:
            outside = {key for key, event in events.items() if (0, 1) not in event}
            require(outside == {"{A}", "{V,A}", "{R,A}", "{V,A}{R,A}", "{V,R,A}"}, "acoustic set")
            gain = prod(totals[key][0] / totals[key][1] for key in outside)
            require(gain == 4 and rounded(gain, 8) == "0.173286795" and
                    means["{A}"][2] == "0.031583942", "acoustic gain")
    return tables


STUDY_SHA = "2400d36369af6988aaa7b27797c184c7aeddfae3a9c6f942d962af11138e42f5"
ORDER = ("{V}{R}", "{V}", "{R}", "{V,R}")
LONG = ("Redundancy", "Unique visual", "Unique radar", "Synergy")
SHORT = ("Red", "Unq V", "Unq R", "Syn")


def row(label, values, math=True):
    entries = [label] + [f"${x}$" if math else x for x in values]
    return "| " + " | ".join(entries) + " |"


def table_matches(text, header, lines, why):
    require(text.count(header) == 1, why)
    section = text[text.index(header):].split("\n\n", 1)[0].splitlines()
    require(len(section) == len(lines) + 2 and section[2:] == lines, why)


def check_study(text, tables):
    rows = [s for s in text.splitlines() if s.startswith("| ") and s.count(" |") == 4
            and re.search(r"\| [0-9]\.[0-9]{9} \|", s)]
    # The two-source study nests groups in braces with commas between groups.
    expected = [row(label + " `{" + name.replace("}{", "},{") + "}`", tables[2][1][name], False)
                for label, name in zip(LONG, ORDER, strict=True)]
    expected += [row("`" + name + "`", values, False) for name, values in tables[3][1].items()]
    require(len(rows) == 22 and rows[:4] == expected[:4] and
            sorted(rows[4:]) == sorted(expected[4:]), "Galadriel atoms")


def print_checks(text, tables):
    local, mean = tables[2]
    table_matches(text, "| PID2 coordinate | Informative | Misinformative | Net, nats |",
                  [row(label, mean[key], False) for label, key in zip(LONG, ORDER, strict=True)],
                  "PID2 table")
    cumulative, atoms = local[((0, 1), 0)]
    keys = ORDER[1:] + ORDER[:1]
    labels = (r"$\alpha_V$", r"$\alpha_R$", r"$\alpha_{VR}$", r"$\alpha_{\mathrm{red}}$")
    table_matches(text, r"| Node | $i^+$ | $i^-$ | $i^{\mathrm{sx}}=i^+-i^-$ |",
                  [row(label, map(formula, components(cumulative[key])))
                   for label, key in zip(labels, keys, strict=True)], "cumulative example")
    table_matches(text, r"| Pointwise atom | $\pi^+$ | $\pi^-$ | Signed net |",
                  [row(LONG[ORDER.index(key)], map(formula, components(atoms[key])))
                   for key in keys], "local example")
    rows = []
    for ((v, r), h), (_, parts) in local.items():
        for label, key in zip(SHORT, ORDER, strict=True):
            rows.append(row(f"$({v},{r},{h})$ | {label}", map(compact_decimal, components(parts[key]))))
    table_matches(text, r"| Anchor $(V,R,T_H)$ | Coordinate | Pointwise $\pi^+$ | Pointwise $\pi^-$ | Pointwise signed net |",
                  rows, "anchor table")
    labels = (r"$\Pi^+$", r"$\Pi^-$", r"$\Pi^{\mathrm{sx}}$")
    table_matches(text, "| Component | Red | Unq V | Unq R | Syn |",
                  [row(label, (mean[key][c] for key in ORDER))
                   for c, label in enumerate(labels)], "averaged table")
    normalized = " ".join(text.split())
    for condition in (
        r"V &= \mathbf 1[N_{\mathrm{visual}}\le 1\ \mathrm m]",
        r"R &= \mathbf 1[E_{\mathrm{radar}}\le 50\ \mathrm m]",
        r"A &= \mathbf 1[U_{\mathrm{acoustic}}\le 1\ \mathrm m]",
        r"T_H &= V\land R,", r"T_V &= V\land R\land A.",
        r"T_H=\mathbf1\{E^\star\le50\ \mathrm m\ \land\ N^\star\le1\ \mathrm m\}",
        r"T_V=\mathbf1\{E^\star\le50\ \mathrm m\ \land\ N^\star\le1\ \mathrm m\ \land\ U^\star\le1\ \mathrm m\}",
        "The two angles are zero in all 64 rows.",
        "The four displayed values sum to `0.562335144`.",
        r"I(V,R;T_H)\approx 0.562335145\ \text{nats}.",
        r"Its entropy, $-(1/4)\ln(1/4)-(3/4)\ln(3/4)$, is $0.56233514461880835\ldots$ nats.",
        "It rounds to `0.562335145`.",
        "A false alarm and a miss cost one each.",
        "choose the more frequent target and choose zero on a tie.",
        "Predicting zero throughout misses 16 horizontal entries or eight volume entries. It gives no false alarms.",
        "bits together decide every horizontal case. Adding audio changes nothing for that target.",
        "Without audio, the rule misses eight entries and gives no false alarms.",
        "Choosing one on ties gives eight false alarms and no misses.",
        "All three bits together give no errors on these rows.",
        "five atoms contribute to this gain. The unique audio atom gives only about 0.031583942 nats of about 0.173286795 nats.",
    ):
        require(normalized.count(condition) == 1, "formula or decision: " + condition)
    require("5623351446188083`" not in text, "unsupported last digit")


def decisions(rows):
    for k in (3, 4):
        cases = [(r[:3], r[k]) for r in rows]
        reversed_cases = [(x, 1 - y) for x, y in cases]
        required = (0, 16 if k == 3 else 8), (0, 0 if k == 3 else 8), (0, 0)
        for indices, outcome in zip(((), (0, 1), (0, 1, 2)), required, strict=True):
            require(score(cases, indices)[1:] == outcome, "decision counts")
            # Complement the target and the answer to give one priority on ties.
            reverse = (8, 0) if k == 4 and len(indices) == 2 else outcome
            require(score(reversed_cases, indices)[1:][::-1] == reverse, "decision tie")
    require(sum(v != r for v, r, *_ in rows) == 32, "asymmetric source rows")


def pdf_fragments(text):
    """Use only the five Markdown atom tables checked against the exact calculation."""
    checks = [
        (5, "Thetwoanglesarezeroinall64rows."),
        (5, "Withoutaudio,therulemisseseightentriesandgivesnofalsealarms."
            "Choosingoneontiesgiveseightfalsealarmsandnomisses."
            "Allthreebitstogethergivenoerrorsontheserows."),
        (5, "fiveatomscontributetothisgain.Theuniqueaudioatomgivesonlyabout"
            "0.031583942natsofabout0.173286795nats."),
        (5, "Amongfivecommandfields,twopreservedalldistinctionsavailableattheend."
            "Threewerenecessarytoseethemasearlyaspossible."),
        (6, "V=1[Nvisual≤1m],R=1[Eradar≤50m],A=1[Uacoustic≤1m],TH=V∧R,TV=V∧R∧A."),
        (7, "TH=1{E⋆≤50m∧N⋆≤1m},TV=1{E⋆≤50m∧N⋆≤1m∧U⋆≤1m}."),
        (7, "VRAT_HT_VRepetitions000008001008010008011008100008101008110108111118"),
        (7, "I(V,R;TH)≈0.562335145nats.Thefourdisplayedvaluessumto0.562335144."),
        (7, "Itsentropy,−(1/4)ln(1/4)−(3/4)ln(3/4),is0.56233514461880835...nats."
            "Itroundsto0.562335145."),
    ]
    for page, marker in ((7, "| PID2 coordinate | Informative |"), (45, r"| Node | $i^+$"),
                         (45, r"| Pointwise atom | $\pi^+$"), (46, "| Anchor $(V,R,T_H)$"),
                         (46, "| Component | Red | Unq V |")):
        require(text.count(marker) == 1, "table reference")
        body = "".join(text[text.index(marker):].split("\n\n", 1)[0].splitlines()[2:])
        for a, b in ((r"\approx", "≈"), (r"\alpha_", "α"), (r"\Pi", "Π"),
                     (r"\mathrm", ""), (r"\ln", "ln"), ("-", "−")):
            body = body.replace(a, b)
        checks.append((page, re.sub(r"[\s|{}$^]", "", body)))
    require(len(checks) == 14 and all(s for _, s in checks), "print scope")
    return checks


def check_pages(pages, checks):
    require(len(pages) == 49, "page count")
    for number, (page, sequence) in enumerate(checks):
        require(pages[page-1].count(sequence) == 1, f"print check {number} on page {page}")


def check_pdf(path, text, self_test):
    require(path.is_file() and not path.is_symlink(), "direct PDF")
    result = subprocess.run(["pdftotext", "-raw", "-enc", "UTF-8", str(path.resolve()), "-"],
                            check=True, capture_output=True)
    require(not result.stderr, "text extraction diagnostic")
    raw = result.stdout.decode("utf-8").split("\f")
    require(raw[-1] == "", "incomplete extraction")
    pages = [re.sub(r"\s|[\xad\u200b]", "", unicodedata.normalize("NFKC", x)) for x in raw[:-1]]
    checks = pdf_fragments(text)
    check_pages(pages, checks)
    print("Matched 14 printed tests, including all five two-source tables on pages 7, 45 and 46.")
    if self_test:
        n = 0
        for index, (page, sequence) in enumerate(checks):
            bad = pages.copy()
            bad[page-1] = pages[page-1].replace(sequence, sequence[:-1] + "?", 1)
            require(bad != pages, "inactive extraction control")
            n += rejects(f"print check {index} on page {page}", check_pages, bad, checks)
        require(n == 14, "missing extraction controls")
        check_pages(pages, checks)
        print(f"Rejected {n} changes to extracted passages.")


def test_print(text, tables):
    checks = (
        ("0.084949518", "9.084949518", "PID2 table"),
        ("0.56233514461880835", "9.56233514461880835", None),
        (r"N_{\mathrm{visual}}\le 1", r"N_{\mathrm{visual}}\le 2", None),
        (r"E_{\mathrm{radar}}\le 50", r"E_{\mathrm{radar}}\le 51", None),
        (r"U_{\mathrm{acoustic}}\le 1", r"U_{\mathrm{acoustic}}< 1", None),
        (r"E^\star\le50", r"E^\star\le49", None),
        (r"U^\star\le1", r"U^\star\le2", None),
        (r"\ln(4/3)\approx 0.287682072", r"\ln(4/3)=0.287682072", "cumulative example"),
        (r"\ln(3/4)\approx -0.287682072", r"\ln(3/4)\approx 0.287682072", "local example"),
        ("$(0,1,0)$ | Red", "$(1,0,0)$ | Red", "anchor table"),
        ("$0.084949518$", "$0.084949519$", "averaged table"),
        ("eight false alarms and no misses", "no false alarms and eight misses", None),
        ("0.031583942", "0.173286795", None),
        ("0.173286795", "0.031583942", None),
        ("0.562335144`", "0.562335145`", None),
        ("0.562335145`", "0.562335144`", None),
    )
    count = 0
    for original, wrong, reason in checks:
        changed = text.replace(original, wrong, 1)
        require(changed != text, "inactive printed control: " + original)
        try:
            print_checks(changed, tables)
        except ValueError as exc:
            if reason:
                require(str(exc) == reason, "wrong table refusal: " + str(exc))
            else:
                require(str(exc).startswith("formula or decision: ") and original in str(exc),
                        "wrong formula refusal: " + str(exc))
            count += 1
        else:
            raise ValueError(f"missed altered print source: {original}")
    count += rejects("unsupported last digit", print_checks,
                     text + "\nThe sum is `9.5623351446188083`.\n", tables)
    require(count == 17, "missing print source controls")
    print_checks(text, tables)
    print(f"Rejected {count} changes to the formula, decision and table source.")


def test_study(study, tables):
    count = 0
    for original in ("0.084949518", "0.031583942", "0.002176030"):
        wrong = study.replace("| " + original + " |", "| 9" + original[1:] + " |", 1)
        require(wrong != study, "inactive study control")
        count += rejects("Galadriel atoms", check_study, wrong, tables)
    require(count == 3, "missing study controls")
    check_study(study, tables)
    print(f"Rejected {count} altered copies of the external study tables.")


def claims(text):
    for statement in (
        "A random choice of one device per trial or a crossover study at different times can miss the dependence.",
        "same single-device tables with their exclusive OR as target as with an independent fair target.",
        "Measure jointly or justify the joint law",
        "Single readings need not identify the joint law | Measure sets together or justify the model",
        "Adding the acoustic bit leaves horizontal information unchanged.",
        r"the acoustic gain is $(\ln 2)/4$ nats",
        r"$0.562335145-(\ln 2)/2\simeq0.215762$ nats",
        "Greedy still obtains both bits with budget two.",
        r"independent flip of probability $3/8$",
        "Pairwise conditional independence holds, but mutual conditional independence fails",
        r"g=\tfrac58\ln(5/4)+\tfrac38\ln(3/4)<\tfrac1{20}\ln 2.",
        r"$((5/4)^5(3/4)^3)^{20}<2^8$",
        "All six greedy orders", "12 false alarms and 12 misses in 64 cases",
        r"At cost $(\ln2)/2$ nats, always buying loses $(\ln2)/4$.",
        r"Buying only at $H=1$ gains $(\ln2)/8$",
        r"Categorical MGW redundancy also rises from zero to $\ln 2$.",
    ):
        require(" ".join(text.split()).count(statement) == 1, f"source statement: {statement}")


def rejects(reason, function, *args):
    try:
        function(*args)
    except ValueError as error:
        if str(error) == reason:
            return 1
        raise
    raise ValueError(f"accepted error: {reason}")


def test(source, table):
    checked = 0
    for old, new in (("Measure jointly or justify the joint law",
                      "Declare the coupling or collect a crossover design"),
                     ("Measure sets together or justify the model",
                      "Require crossover data or a validated counterfactual model"),
                     ("can miss the dependence", "captures all dependence"),
                     ("same single-device tables", "different single-device tables"),
                     ("3/8", "1/8"), ("12 misses", "11 misses"),
                     ("All six greedy", "All three greedy"), ("0.215762", "0.215761"),
                     ("buying loses", "buying gains"), ("mutual conditional independence fails",
                                                       "mutual conditional independence holds"),
                     (r"(\ln 2)/4", r"(\ln 2)/2"), (r"\tfrac1{20}", r"\tfrac1{21}")):
        aligned = " ".join(source.split())
        altered = aligned.replace(old, new)
        require(altered != aligned, "inactive statement control")
        try:
            claims(altered)
        except ValueError as error:
            require(str(error).startswith("source statement: ") and old in str(error),
                    "wrong statement failure")
            checked += 1
        else:
            raise ValueError(f"missed altered statement: {old}")
    checked += rejects("table field", read_printed_table,
                       source.replace("| 0 | 0 | 0 | 0 | 0 | 8 |", "| 0 | 0 | 0 | 0 | 0 | 9 |"))
    checked += rejects("source and target order", read_printed_table,
                       source.replace("| `T_H` | `T_V` |", "| `T_V` | `T_H` |"))
    checked += rejects("fixture labels", compare_targets, [(0, 0, 0, 1, 0)] + table[1:])
    checked += rejects("fixture cells", compare_targets, table[::-1])
    rows = parity_rows()
    checked += rejects("wrong parity counts", parity, rows[:-1])
    checked += rejects("wrong parity target", parity, [(rows[0][0], 1)] + rows[1:])
    checked += rejects("wrong flip counts", parity, rows[1:] + [rows[3]])
    require(checked == 19, "incomplete negative controls")
    print(f"Rejected {checked} changes to counts, readings, conclusions and targets.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, help="CREBAIN or Galadriel JSON at the cited revision")
    parser.add_argument("--study", type=Path, help="Galadriel study at the cited revision")
    parser.add_argument("--pdf", type=Path, help="check the 49-page placement report too")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    source = GUIDE.read_text(encoding="utf-8")
    table = read_printed_table(source)
    claims(source)
    results = compare_targets(table)
    decisions(table)
    tables = expected_tables(table)
    print_checks(source, tables)
    print("Matched the PID2 tables and formulas, the five-atom audio gain and both tie rules.")
    if args.study is not None:
        require(args.study.is_file() and not args.study.is_symlink(), "direct study file")
        study = args.study.read_bytes()
        require(hashlib.sha256(study).hexdigest() == STUDY_SHA, "study identity")
        check_study(study.decode("utf-8"), tables)
        print("Matched the 66 average components in the Galadriel study.")
        if args.self_test:
            test_study(study.decode("utf-8"), tables)
    if args.pdf is not None:
        check_pdf(args.pdf, source, args.self_test)
    print("Guide table, nats (visual and radar, then all three) for horizontal and volumetric:", results)
    if args.fixture is not None:
        require(fixture(args.fixture, args.self_test) == table, "table differs from pinned raw observations")
        print("Matched 64 pinned rows including the three observations, labels, truth and both targets.")
    xor()
    gain = parity(parity_rows())
    acquisition()
    overlap()
    print(f"XOR, 16 subsets, six greedy orders ({gain:.9f} nats), purchase and MGW examples passed.")
    if args.self_test:
        test_print(source, tables)
        test(source, table)


if __name__ == "__main__":
    main()
