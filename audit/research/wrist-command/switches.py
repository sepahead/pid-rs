"""Identify the switches and count exact MGW factors, conditional on the schedule."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod
from pathlib import Path
import runpy

lib = runpy.run_path(str(Path(__file__).with_name("histories.py")))
need, FLAGS = lib["need"], lib["FLAGS"]
PAIRS = tuple(combinations(range(4), 2))
NAMES = ("east", "west", "pair")
ALL = frozenset(range(4))
ONES = (1, 1, 1, 1)


def match(histories):
    return [frozenset(j for j in ALL if h == histories[j]) for h in histories]


def decisions(histories):
    # The order of FLAGS fixes ties. A mistake costs one for the entire pair.
    groups = match(histories)
    first = tuple(min(g) for g in groups)
    errors = sum(i != first[i] for i in ALL)
    refused = sum(len(g) > 1 for g in groups)
    distinct = len(set(histories))
    equal_pairs = [(i, j) for i, j in PAIRS if histories[i] == histories[j]]
    involved = {q for pair in equal_pairs for q in pair}
    need(refused == len(involved) and errors == 4-distinct, "minimum loss")
    need(errors == sum(any((j, i) in equal_pairs for j in range(i)) for i in ALL),
         "tie order")
    need(all(first[i] == min(j for j in ALL if histories[j] == histories[i])
             for i in ALL), "best response")
    return distinct, errors, refused


def local(east, west, row):
    """Exact factors for the cumulative terms, four atoms and copy formula."""
    e = {j for j in ALL if east[j] == east[row]}
    w = {j for j in ALL if west[j] == west[row]}
    both = e & w
    either = {j for j in ALL if east[j] == east[row] or west[j] == west[row]}
    target = FLAGS[row]
    original = {j for j in ALL if FLAGS[j] == target}
    copy = {j for j in ALL if (east[j], FLAGS[j]) == (east[row], target)}
    need(copy == original == {row}, "copied target event")
    terms = [Fraction(4*len(event & original), len(event)*len(original))
             for event in (e, w, both, either)]
    a, b, j, u = map(len, (e, w, both, either))
    need(0 < j <= min(a, b) and u == a+b-j <= 4, "overlap")
    x, y, pair, shared = terms
    atoms = (shared, x/shared, y/shared, pair*shared/(x*y))
    g8 = Fraction(a*b, j*(a+b-j))
    need(atoms[-1] == g8 == 1+Fraction((a-j)*(b-j), j*u) and
         prod(atoms) == pair, "copy factor")
    need((atoms[-1] == 1) == (e <= w or w <= e), "nested blocks")
    return tuple(terms), atoms


def partitions(rows):
    # Keep only the named requests. Order and axes are fixed by the study plan.
    return [[tuple(tuple(r[2][q] for q in positions) for r in rows[s]) for s in FLAGS]
            for positions in ((0, 1), (3, 4, 8), (0, 1, 3, 4, 8))]


def first_difference(x, y):
    return next((t for t, (a, b) in enumerate(zip(x, y, strict=True), 1) if a != b), None)


def preserving(firsts):
    return [all(pair[t] == pair[2] for pair in firsts) for t in (0, 1)]


def combine(factors):
    return tuple(prod(column) for column in zip(*factors, strict=True))


def packed(ratios):
    return [[r.numerator, r.denominator] for r in ratios]


def prefixes(inputs):
    full = {k: partitions({s: e[s]["rows"] for s in FLAGS}) for k, e in inputs.items()}
    for side in range(3):
        need(len({h[side][0][0] for h in full.values()}) == 10, "input by first request")
    breaks = {k: [[first_difference(seq[i], seq[j]) for seq in views]
                  for i, j in PAIRS] for k, views in full.items()}
    possible = {k: preserving(table) for k, table in breaks.items()}
    by_input, result = {}, []
    for end in range(1, 65):
        terms, atoms, decisions_at_end = [], [], []
        for n, views in full.items():
            qs = [[item[:end] for item in observer] for observer in views]
            for i, (a, b) in enumerate(PAIRS):
                need([view[a] != view[b] for view in qs] ==
                     [t is not None and t <= end for t in breaks[n][i]], "first difference")
            measures = [decisions(q) for q in qs]
            decisions_at_end.append(measures)
            checked = [local(qs[0], qs[1], i) for i in range(4)]
            terms.extend(k for k, _ in checked)
            atoms.extend(k for _, k in checked)
            if end == 64:
                by_input[n] = dict(
                    first_differences=breaks[n], keeps_all_prefixes=possible[n],
                    counts=measures,
                    groups=[[min(block) for block in match(h)] for h in qs],
                    cumulative_products=packed(combine(k for k, _ in checked)),
                    atom_products=packed(combine(k for _, k in checked)))
        total = [[sum(col) for col in zip(*view, strict=True)]
                 for view in zip(*decisions_at_end, strict=True)]
        need(len(atoms) == len(terms) == 40 and all(n+e == 40 and r >= e for n, e, r in total),
             "prefix denominator")
        if end == 1:
            need(total == [[10, 30, 40]]*3, "initial indistinguishability")
        cumulative, component = combine(terms), combine(atoms)
        need(prod(component) == cumulative[2], "mean reconstruction")
        result.append(dict(step=end, counts=total, cumulative_products=packed(cumulative),
                           atom_products=packed(component)))
    return by_input, result


def policies(by_input):
    # The input is known before selecting a world. Try all 2^10 possible tables.
    entries = [by_input[n] for n in sorted(by_input)]
    histogram = Counter()
    preserving_all = []
    for choices in product(range(2), repeat=len(entries)):
        costs = [r["counts"][q] for r, q in zip(entries, choices, strict=True)]
        _, wrong, declined = map(sum, zip(*costs, strict=True))
        histogram[wrong, declined] += 1
        if all(r["keeps_all_prefixes"][q] for r, q in zip(entries, choices, strict=True)):
            preserving_all.append("".join("EW"[i] for i in choices))
    need(sum(histogram.values()) == 1024, "policy count")
    return dict(losses=[[wrong, refused, n] for (wrong, refused), n in sorted(histogram.items())],
                preserves_all=preserving_all)


def fields(inputs, by_input):
    # First use the earliest discrepancy of any retained field. Compare all
    # these times with direct vector comparison under every subset.
    coords = lib["NAMED"]
    timeline = {}
    for n, e in inputs.items():
        differences = []
        for i, j in PAIRS:
            u, v = e[FLAGS[i]]["rows"], e[FLAGS[j]]["rows"]
            differences.append([first_difference([a[2][q] for a in u], [a[2][q] for a in v])
                                for q in coords])
        timeline[n] = differences
    result = []
    for size in range(6):
        for indexes in combinations(range(5), size):
            chosen = [coords[q] for q in indexes]
            misses, late, costs = [], [], []
            for n, e in inputs.items():
                vectors = [tuple(tuple(row[2][j] for j in chosen) for row in e[f]["rows"])
                           for f in FLAGS]
                costs.append(decisions(vectors))
                for k, (i, j) in enumerate(PAIRS):
                    row = timeline[n][k]
                    start = by_input[n]["first_differences"][k][2]
                    when = min((row[q] for q in indexes if row[q] is not None), default=None)
                    need(when == first_difference(vectors[i], vectors[j]), "first visible step")
                    if start != when:
                        need(start is not None and (when is None or when > start), "delay")
                        (misses if when is None else late).append([n, FLAGS[i], FLAGS[j], start, when])
            total = list(map(sum, zip(*costs, strict=True)))
            result.append(dict(selected=chosen, counts=total, missed=misses, delayed=late))
    need(len(result) == len({tuple(r["selected"]) for r in result}) == 32, "field subsets")
    for row in result:
        need((row["counts"] == result[-1]["counts"]) == (not row["missed"]), "final equivalence")
    return result


def examples(runs, by_input):
    # Constructed controls. Each symbol is a separate sequence value.
    crossed = [local("0011", "0101", i)[1][-1] for i in ALL]
    flipped = [local("0012", "0122", i)[1][-1] for i in ALL]
    need(crossed == [Fraction(4, 3)]*4 and flipped == [1]*4 and
         decisions("0012")[1] == decisions("0122")[1] == 1 and
         decisions(list(zip("0012", "0122", strict=True)))[1] == 0, "constructed copies")
    # Three contexts, two sides. With no context kept, two contexts on
    # the same side share a value but need different target labels.
    for policy in product((0, 1), repeat=3):
        data = [(policy[c], (t+c) % 4, c, t) for c in range(3) for t in ALL]
        need(any(a[:2] == b[:2] and a[3] != b[3] for a, b in combinations(data, 2)),
             "constructed context loss")
    # Unknown substitution. Each named side suffices on the unmodified final input 04.
    entry = runs["04"]
    e, w, _ = partitions({s: entry[s]["rows"] for s in FLAGS})
    need(decisions(e) == decisions(w) == (4, 0, 0), "known survivor")
    report = e[0], w[1]
    explanations = [s for i, s in enumerate(FLAGS) if e[i] == report[0] or w[i] == report[1]]
    need(explanations == ["11", "01"] and all(report != (e[i], w[i]) for i in ALL),
         "two possible histories")
    times = by_input["04"]["first_differences"]
    need(times[0] == [49, 49, 49] and times[-1] == [49, 54, 49] and
         [max(v) for v in zip(*times, strict=True)] == [49, 54, 49], "input 04 timing")
    return dict(hybrid_04=explanations, crossed=packed(crossed), nonuniform_direction=packed(flipped))


def study(inputs):
    by_input, result = prefixes(inputs)
    return dict(by_input=by_input, prefixes=result, choices=policies(by_input),
                subsets=fields(inputs, by_input), controls=examples(inputs, by_input))
