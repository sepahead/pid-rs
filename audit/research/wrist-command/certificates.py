"""Rebuild possible reports, certify each minimum and optionally check the graph with two solvers."""
from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SPECS = {
    "one": (3, 10, 2520),
    "any": (4, 20, 80640),
    "arbitrary": (8, 59, 18984),
}


def checked(name, digest):
    data = (HERE / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(name)
    return json.loads(data)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def reports(rule, tracks):
    # Generate reports directly. In place of c retain its origin. A clean
    # report or a faulty label alone leaves u,v,w,q correct. Such a row
    # cannot conflict with one new q because u,v still determine q.
    if rule == "arbitrary":
        used = set()
        for i, run in enumerate(tracks):
            for j, t in enumerate(run):
                if t in used:
                    continue
                used.add(t)
                u, v, w, q = t
                for a, b in itertools.product(range(51), range(11)):
                    yield (a, b, w, q), q, (i, j+1, "A", None)
                for a, b in itertools.product(range(11), repeat=2):
                    yield (u, a, b, q), q, (i, j+1, "B", None)
                for a in range(101):
                    yield (u, v, w, a), q, (i, j+1, "C", None)
                for _ in range(8):
                    yield t, q, (i, j+1, "D", None)
        require(len(used) == 24, "clean set")
    else:
        for i, run in enumerate(tracks):
            for j, t in enumerate(run):
                for k in range(j):
                    if rule == "one" and j-k != 1:
                        continue
                    for indices, name in (((0, 1), "A"), ((1, 2), "B"), ((3,), "C"), ((), "D")):
                        projection = tuple(run[k][i_col] if i_col in indices else t[i_col]
                                           for i_col in range(4))
                        yield projection, t[3], (i, j+1, name, k+1)


def graph(rule, tracks, entry):
    size, n_edges, trial_count = SPECS[rule]
    labels = {int(k): v for k, v in entry["code_by_command"].items()}
    require(set(labels) == {r[3] for series in tracks for r in series}, "label domain")
    require(set(labels.values()) == set(range(size)) and size == entry["symbols"], "label count")
    choices = defaultdict(dict)
    count = 0
    for projection, q, origin in reports(rule, tracks):
        choices[projection].setdefault(q, origin)
        count += 1
    require(count == entry["assignments"] == trial_count, "incomplete assignments")
    # Every unaltered row, including the first, must also decode.
    for i, run in enumerate(tracks):
        for j, row in enumerate(run):
            choices[row].setdefault(row[3], (i, j+1, "clean", None))
    witnesses = {}
    for projection, possible in choices.items():
        for edge in itertools.combinations(sorted(possible), 2):
            a, b = edge
            require(possible[a][2] != "D" and possible[b][2] != "D", "label-site collision")
            require(labels[a] != labels[b], "unseparated")
            origins = [possible[a], possible[b]]
            witnesses.setdefault(edge, {"commands": edge, "report": projection, "origins": origins})
    require(len(witnesses) == n_edges and sorted(witnesses) == list(map(tuple, entry["edges"])),
            "edge set")
    clique = entry["clique"]
    require(len(set(clique)) == len(clique) == size and
            all(pair in witnesses for pair in itertools.combinations(sorted(clique), 2)),
            "clique lower bound")
    return labels, witnesses


def solver_text(labels, witnesses):
    lines = ["(push 1)"]
    size = len(set(labels.values()))
    for q in labels:
        lines.append(f"(declare-const c{q} Int)")
    for a, b in witnesses:
        lines.append(f"(assert (distinct c{a} c{b}))")
    # Test a smaller alphabet, the recorded solution and one merged pair.
    for capacity, force in ((size-1, False), (size, True)):
        lines.append("(push 1)")
        for q, value in labels.items():
            lines.append(f"(assert (and (>= c{q} 0) (< c{q} {capacity})))")
            if force:
                lines.append(f"(assert (= c{q} {value}))")
        lines.extend(["(check-sat)", "(pop 1)"])
    lines.extend(["(assert (= c30 c40))", "(check-sat)", "(pop 1)"])
    return lines


def run(z3, cvc5):
    data = checked("observations.json", "311e6cbcb83478faee1050baa56e8e155e71eb3472faa762d136836af02cb0ce")
    classes = checked("classes.json", "0fa702384b3177ccd876a77136cce7013320353c6c42da882c0179038a09db42")
    tracks = []
    for i in range(10):
        a, b = (data[f"{v}-{i:02}"]["ticks"] for v in ("3.10.0", "3.11.0"))
        require(len(a) == 64 and a == b, "paired completeness")
        tracks.append([tuple(row[3:]) for row in a])
    cases = {}
    script = ["(set-logic QF_LIA)"]
    for rule in SPECS:
        mapping, edges = graph(rule, tracks, classes[rule])
        cases[rule] = [edges[k] for k in sorted(edges)]
        script.extend(solver_text(mapping, edges))
    if z3 is not None or cvc5 is not None:
        require(z3 and cvc5, "supply both solvers")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "Colouring.smt2"
            path.write_text("\n".join([*script, "(exit)", ""]), encoding="ascii")
            for cmd in ([z3, "-smt2", "-T:120"], [cvc5, "--lang=smt2", "--incremental", "--tlimit=120000"]):
                answer = subprocess.run([*cmd, path], capture_output=True, timeout=150, check=True)
                require(not answer.stderr and answer.stdout == b"unsat\nsat\nunsat\n"*3, "solver answers")
    return cases


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--z3", type=Path)
    parser.add_argument("--cvc5", type=Path)
    a = parser.parse_args()
    print(json.dumps(run(a.z3, a.cvc5), sort_keys=True, indent=2))
