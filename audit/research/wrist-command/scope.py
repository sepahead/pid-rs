"""Minimum alphabet on exposed trajectories only. No transfer to other currents."""
from __future__ import annotations

from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from decision import GROUPS, inject, need, refuse, label


def edges(tracks, rule):
    # Group D leaves every input and q intact. Hence it can agree with
    # another group only if the true command also agrees.
    if rule == "arbitrary":
        points = set(t for run in tracks for t in run)
        return {tuple(sorted((a[-1], b[-1]))) for a, b in combinations(points, 2)
                if a[-1] != b[-1] and (a[0] == b[0] or a[1] == b[1])}
    need(rule in ("one", "any"), "lag rule")
    choices = defaultdict(set)
    for run in tracks:
        for k, now in enumerate(run):
            choices[now].add(now[3])
            for old in run[k-1:k] if rule == "one" else run[:k]:
                u, v, w, q = now
                for message in ((old[0], old[1], w, q), (u, old[1], old[2], q), (u, v, w, old[3])):
                    choices[message].add(q)
    return {pair for group in choices.values() for pair in combinations(sorted(group), 2)}


def colour(vertices, pairs):
    # A clique is a set of commands that are all in conflict with each other.
    # Exhaust all subsets from small sizes up to the first size without one.
    def clique(subset):
        return all(edge in pairs for edge in combinations(subset, 2))

    lower = ()
    for n in range(1, len(vertices)+1):
        candidate = next((s for s in combinations(vertices, n) if clique(s)), None)
        if candidate is None:
            break
        lower = candidate
    neighbours = {x: {y for y in vertices if tuple(sorted((x, y))) in pairs} for x in vertices}
    result = {node: colour for colour, node in enumerate(lower)}

    def attempt(n):
        if len(result) == len(vertices):
            return True
        blocked = {x: {result[y] for y in neighbours[x] if y in result}
                   for x in vertices if x not in result}
        x = max(blocked, key=lambda v: (len(blocked[v]), len(neighbours[v]), -v))
        for i in range(n):
            if i not in blocked[x]:
                result[x] = i
                if attempt(n):
                    return True
                del result[x]
        return False

    for n in range(len(lower), len(vertices)+1):
        if attempt(n):
            return lower, result
    raise ValueError("even the identity failed")


def validate(rows, rule, codes):
    if rule == "arbitrary":
        support = sorted({(*t, codes[t[3]]) for run in rows for t in run})
        totals = inject(support, len(set(codes.values())))
        need(all(t["ambiguous"] == 0 for t in totals.values()), "ambiguous")
        return sum(t["tried"] for t in totals.values())
    seen = {}
    attempted = 0
    for run in rows:
        full = [(*t, codes[t[3]]) for t in run]
        for k, row in enumerate(full):
            need(seen.setdefault(row, row[3]) == row[3], "ambiguous")
            for j in range(max(0, k-1) if rule == "one" else 0, k):
                for group in GROUPS:
                    trial = list(row)
                    for i in group:
                        trial[i] = full[j][i]
                    need(seen.setdefault(tuple(trial), row[3]) == row[3], "ambiguous")
                    attempted += 1
    need(attempted == {"one": 2520, "any": 80640}[rule], "attempt count")
    return attempted


def analyse(data):
    tracks = []
    for k in range(10):
        a, b = (data[f"{v}-{k:02}"]["ticks"] for v in ("3.10.0", "3.11.0"))
        need(a == b and len(a) == 64, "track pairing")
        tracks.append([tuple(row[3:]) for row in a])
    commands = sorted({t[3] for run in tracks for t in run})
    need(len(commands) == 19, "wrong command set")
    first, second, third = tracks[0][:3]
    case = (second[0], first[1], first[2], second[3])
    need(case == (third[0], third[1], third[2], second[3]) == (50, 3, 3, 40)
         and (third[3], second[3]) == (30, 40), "lag-one witness")
    result = {"steps_1_to_3": [first, second, third], "report": case,
              "rank_labels_2_and_3": [label(s[3]) % 31 for s in (second, third)]}
    for rule in ("one", "any", "arbitrary"):
        pairs = edges(tracks, rule)
        lower, codes = colour(commands, pairs)
        need(set(codes) == set(commands) and all(codes[x] != codes[y] for x, y in pairs), "colouring")
        total = validate(tracks, rule, codes)
        bad = dict(codes)
        bad[40] = bad[30]
        refuse("ambiguous", lambda: validate(tracks, rule, bad))
        result[rule] = {"edges": sorted(pairs), "clique": lower, "symbols": len(set(codes.values())),
                        "code_by_command": codes, "assignments": total}
    return result


if __name__ == "__main__":
    print(json.dumps(analyse(json.loads((HERE / "observations.json").read_bytes())),
                     sort_keys=True, indent=2))
