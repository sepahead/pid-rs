"""Reconstruct the specified finite experiment independently from individual observation positions."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys


def demand(ok, reason):
    if not ok:
        raise ValueError(reason)


def names_for_truth(truth):
    minimal = [m for m in range(1, 8) if m in truth and not any(
        other != m and other & m == other for other in truth)]
    branches = sorted(("".join(str(i + 1) for i in range(3) if m & (1 << i))
                       for m in minimal), key=lambda b: (len(b), b))
    return "/".join(branches)


def build_truth():
    all_patterns = range(8)
    catalog = {}
    for code in range(256):
        truths = {m for m in all_patterns if (code >> m) & 1}
        if 0 in truths or 7 not in truths or any(
                a & b == a and a in truths and b not in truths for a, b in product(all_patterns, repeat=2)):
            continue
        catalog[names_for_truth(truths)] = truths
    demand(len(catalog) == 18, "truth-table registry")
    return catalog


def judge(word, observed):
    decoded = json.loads(word)
    unit_rows = []
    for source in product("01", repeat=3):
        number = tuple(map(int, source))
        dominant = "1" if number[0] != number[1] else "0"
        for target in "01":
            unit_rows.extend([("".join(source), target)] * (3 if target == dominant else 1))
    record = {"definition_revision": "makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1",
              "rows": [{"count": str(n), "source_states": [[s] for s in source], "target_state": [target]}
                       for (source, target), n in sorted(Counter(unit_rows).items())],
              "schema": "pid-rs/categorical-sxpid3-count-table/v1", "sources": 3, "units": "nats"}
    demand(record == decoded and
           (json.dumps(record, separators=(",", ":"), sort_keys=True) + "\n").encode("ascii") == word,
           "complete canonical input and all multiplicities")
    catalog = build_truth()
    labels = sorted(catalog)
    source = sorted({s for s, _ in unit_rows})
    masks = {s: sum((1 << i) for i, letter in enumerate(s) if letter == "0") for s in source}
    source_events = {key: {s for s in source if masks[s] in accepted} for key, accepted in catalog.items()}
    profiles = {}
    for key in labels:
        counted = Counter(t for s, t in unit_rows if s in source_events[key])
        counts = [counted[t] for t in "01"]
        total = sum(counts)
        profiles[key] = {"counts": counts, "event_count": total,
                         "conditional_target": [str(Fraction(v, total)) for v in counts],
                         "signed_factors": [str(Fraction(2*v, total)) for v in counts]}
    matrix = []
    wrong = []
    for left in labels:
        line = []
        for right in labels:
            logical = source_events[left] <= source_events[right]
            numeric = all(x <= y for x, y in zip(profiles[left]["counts"], profiles[right]["counts"]))
            line.append({(True, True): "T", (False, False): "-", (False, True): "F", (True, False): "!"}[logical,numeric])
            if numeric and not logical:
                wrong.append({"left": left, "right": right,
                              "source_counterexamples": sorted(source_events[left] - source_events[right])})
        matrix.append("".join(line))
    histogram = Counter("".join(matrix))
    demand(histogram == {"T":129, "-":153, "F":42}, "all 324 decisions")
    expected = {"query": "000", "observations": 32, "occupied_keys": 16,
                "source_counts": {s:4 for s in source}, "target_counts": {"0":16,"1":16},
                "name_order": labels, "profiles": profiles, "matrix": matrix,
                "false_acceptances": wrong, "false_refusals": [],
                "tally": {"accepted_true":129, "accepted_false":42, "refused_true":0, "refused_false":153}}
    demand(json.dumps(observed, sort_keys=True) == json.dumps(expected, sort_keys=True),
           "exact profiles, all ordered pairs, every falsifying binary source and their types")
    return expected


if __name__ == "__main__":
    judge(Path(sys.argv[1]).read_bytes(), json.loads(Path(sys.argv[2]).read_text()))
    print("18 named rules, 36 positive factors, 324 classifications and every counterexample matched")
