"""Check signed probability ratios for the published eight-key categorical table.

Pass the directory that contains word.json and RESULT.json. Probabilities refer to
the empirical law. The three sources are binary. The common query is (0, 0, 0).
Each calculation compares conditional with marginal target probability before
taking logarithms or performing lattice inversion.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys


WORD_DIGEST = "d50ce1bd615fb5b864716e80a6e1052da2e8a13d50ed5d176bc3a18b651ce84e"
REFERENCE_DIGEST = "ec00bae5901c376fb8fdd4ef7415c97fd918c385069504cbf5cbb6c1e2609bc2"
QUERY = ("0", "0", "0")
TARGETS = ("a", "b")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def checked_file(path, expected):
    contents = path.read_bytes()
    require(sha256(contents).hexdigest() == expected, f"Unexpected bytes for {path.name}")
    return json.loads(contents)


def number(branch):
    return sum(2 ** index for index in branch)


def antichains():
    """List nonempty families of nonempty, pairwise incomparable branches."""
    positions = range(3)
    subsets = sorted((frozenset(subset) for size in range(1, 4)
                      for subset in combinations(positions, size)), key=number)
    # Enumerate all subsets of the seven possible branches. No width assumption is needed.
    for size in range(1, len(subsets) + 1):
        for family in combinations(subsets, size):
            if all(not x <= y and not y <= x for x, y in combinations(family, 2)):
                yield family


def get_counts(word):
    require(word["schema"] == "pid-rs/categorical-sxpid3-count-table/v1" and
            word["definition_revision"] == "makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1"
            and word["sources"] == 3 and word["units"] == "nats", "Unknown count-table contract")
    counts = {}
    for row in word["rows"]:
        sources = row["source_states"]
        require(len(sources) == 3 and all(s in (["0"], ["1"]) for s in sources), "Expected three binary sources")
        require(row["target_state"] in (["a"], ["b"]), "Unknown target")
        key = (tuple(s[0] for s in sources), row["target_state"][0])
        value = int(row["count"])
        require(key not in counts and str(value) == row["count"] and value > 0, "Invalid occupied count key")
        counts[key] = value
    return counts


def signed_ratios(counts, family):
    """Return P(t | E) / P(t) for both occupied queries, using exact fractions."""
    if any((QUERY, target) not in counts for target in TARGETS):
        raise ValueError("Both complete query keys must be occupied")
    selected = Counter()
    margins = Counter()
    for (sources, target), count in counts.items():
        margins[target] += count
        if any(all(sources[i] == QUERY[i] for i in branch) for branch in family):
            selected[target] += count
    return tuple(Fraction(selected[t], sum(selected.values())) / Fraction(margins[t], sum(margins.values()))
                 for t in TARGETS)


def main(directory):
    counts = get_counts(checked_file(directory / "word.json", WORD_DIGEST))
    require(len(counts) == 8 and sum(counts.values()) == 65, "Occupied keys or total count")
    families = list(antichains())
    require(len(families) == 18, "Complete rule family")
    profiles = {tuple(map(number, family)): signed_ratios(counts, family) for family in families}
    reference = checked_file(directory / "RESULT.json", REFERENCE_DIGEST)
    expected = {tuple(row["family"]): tuple(map(Fraction, row["signed_factors"]))
                for row in reference["individual_profiles"]}
    require(len(expected) == len(reference["individual_profiles"]) and profiles == expected, "Reference ratios")
    reversed_pairs = sum((x[0] - y[0]) * (x[1] - y[1]) < 0 for x, y in combinations(profiles.values(), 2))
    require(reversed_pairs == 153, "Every unordered pair must have opposite strict differences")
    removals = {}
    for key in counts:
        remaining = counts.copy()
        del remaining[key]
        try:
            distinct = len({signed_ratios(remaining, family) for family in families})
        except ValueError as err:
            require(key[0] == QUERY and str(err) == "Both complete query keys must be occupied", "Unexpected refusal")
            distinct = "unoccupied query"
        else:
            require(key[0] != QUERY and distinct == 13, "Expected collision for this table")
        removals["".join(key[0]) + ":" + key[1]] = distinct
    unit_count = len({signed_ratios(dict.fromkeys(counts, 1), family) for family in families})
    require(unit_count == 7, "Unit counts")
    output = dict(word_sha256=WORD_DIGEST, reference_sha256=REFERENCE_DIGEST,
                  occupied_joint_keys=len(counts), observations=sum(counts.values()), rule_count=len(families),
                  reversed_unordered_pairs=reversed_pairs, distinct_profiles_with_unit_counts=unit_count,
                  distinct_profiles_after_one_removal=removals,
                  signed_factors=[dict(branch_masks=family, target_a=str(pair[0]), target_b=str(pair[1]))
                                  for family, pair in profiles.items()])
    print(json.dumps(output, sort_keys=True, indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
