"""Compare replacing a label with selecting observations that already have that label."""

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path


ARCHIVE = Path(
    "audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/"
    "output/CONSTANT_CHANNEL_OCCUPANCY_SCREEN_2026_10_12.md.txt"
)
ARCHIVE_SHA256 = "f80ce815ac954bedad6e1885ca5676839afabb2d2f41084543379c6910d9c65d"


def probabilities(counts):
    total = sum(counts.values())
    if not total:
        raise ValueError("The selected label has no observations.")
    return {key: Fraction(count, total) for key, count in counts.items() if count}


def joint(observations):
    return probabilities(Counter((reading, target) for reading, target, _ in observations))


def describe(observations, selected):
    overall = joint(observations)
    replaced = joint((reading, target, selected) for reading, target, _ in observations)
    chosen = [row for row in observations if row[2] == selected]
    conditional = joint(chosen) if chosen else None

    def render(distribution):
        if distribution is None:
            return None
        return {f"{r},{t}": str(p) for (r, t), p in sorted(distribution.items())}

    if replaced != overall:
        raise ValueError("Changing only the label changed the reading and target frequencies.")
    return {"observations": len(observations), "selected_observations": len(chosen),
            "reading_and_target": render(overall), "after_replacement": render(replaced),
            "after_selection": render(conditional)}


def recorded_table(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("The October report does not match the cited version.")
    counts = {}
    for line in raw.decode("utf-8").splitlines():
        if not line.startswith("| "):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) == 6 and cells[0] in ("00", "01", "10", "11"):
            row = tuple(map(int, cells[1:]))
            if cells[0] in counts or sum(row[:-1]) != row[-1]:
                raise ValueError("Repeated motion label or incorrect row total.")
            counts[cells[0]] = row
    if set(counts) != {"00", "01", "10", "11"}:
        raise ValueError("Incomplete October table.")
    first = counts["00"]
    selected = Fraction(first[0], first[-1])
    overall = Fraction(sum(row[0] for row in counts.values()),
                       sum(row[-1] for row in counts.values()))
    if selected == overall:
        raise ValueError("The original recording did not separate the two target distributions.")
    return {"source_sha256": ARCHIVE_SHA256, "target_zero_given_motion_00": str(selected),
            "target_zero_overall": str(overall),
            "observations": sum(row[-1] for row in counts.values()),
            "selected_observations": first[-1]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path,
                        default=Path(__file__).resolve().parents[3] / ARCHIVE)
    args = parser.parse_args()
    independent = [(0, 0, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1)]
    copied = [(0, 0, 0), (1, 1, 1)]
    fair = {"0,0": "1/2", "1,1": "1/2"}
    same, changed, empty = (describe(independent, 0), describe(copied, 0), describe(copied, 2))
    if (same["after_selection"] != fair or changed["after_selection"] != {"0,0": "1"}
            or empty["after_selection"] is not None
            or any(case["after_replacement"] != fair for case in (same, changed, empty))):
        raise ValueError("Unexpected complete-observation or selected-observation frequencies.")
    partly_informative = describe([*independent[:3], (1, 1, 2)], 0)
    if (partly_informative["after_selection"] != fair
            or describe([*independent[:3], (1, 1, 2)], 1)["after_selection"] != {"0,0": "1"}
            or describe([*independent[:3], (1, 1, 2)], 2)["after_selection"] != {"1,1": "1"}):
        raise ValueError("One unchanged conditional need not imply independence of the label.")
    actual = recorded_table(args.archive)
    print(json.dumps({"four_observations": same, "two_observations": changed,
                      "unobserved_label": empty, "one_equal_conditional": partly_informative,
                      "october_recording": actual},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
