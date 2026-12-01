"""Check a three-target refinement on its actual canonical 24-key input."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def literal_rows():
    rows = []
    for s in product("01", repeat=3):
        for t in "012":
            old_t = "0" if t == "0" else "1"
            parity = "1" if s[0] != s[1] else "0"
            n = (3 if old_t == parity else 1) * (2 if t == "0" else 1)
            rows.append((tuple((b,) for b in (*s, t)), n))
    return tuple(rows)


def check(data, parent):
    codec = runpy.run_path(str(HERE/"check.py"))["original_codec"]()
    table = codec.decode(data)
    require(codec.encode(table) == data and table == literal_rows(), "fixed three-target counts")
    individuals = [(tuple(state[0] for state in key[:3]), key[3][0])
                   for key, n in table for _ in range(n)]
    source_counts = Counter("".join(s) for s, _ in individuals)
    margins = Counter(t for _, t in individuals)
    require(len(table) == 24 and len(individuals) == 64 and set(source_counts.values()) == {8}
            and [margins[t] for t in "012"] == [32,16,16], "observed margins")
    checker = runpy.run_path(str(HERE/"audit.py"))
    registry = checker["build_truth"]()
    names = sorted(registry)
    counts = {}
    factors = {}
    for name in names:
        selected = Counter(t for s, t in individuals
                           if sum(1 << i for i in range(3) if s[i] == "0") in registry[name])
        c = [selected[t] for t in "012"]
        counts[name] = c
        factors[name] = [str(Fraction(64*v, sum(c)*margins[t])) for t, v in zip("012", c)]
        p = parent["profiles"][name]
        a, b = p["counts"]
        f, g = p["signed_factors"]
        require(c == [2*a, b, b] and factors[name] == [f,g,g], "per-rule refinement")
    matrix = []
    false_pairs = []
    for left in names:
        line = ""
        for right in names:
            logical = registry[left] <= registry[right]
            numeric = all(x <= y for x,y in zip(counts[left], counts[right]))
            line += {(True,True):"T", (False,False):"-", (False,True):"F", (True,False):"!"}[logical,numeric]
            if numeric and not logical:
                false_pairs.append((left,right))
        matrix.append(line)
    original_false = [(item["left"],item["right"]) for item in parent["false_acceptances"]]
    require(matrix == parent["matrix"] and false_pairs == original_false, "all 324 decisions and 42 false directions")
    return {"query":"000", "observations":len(individuals), "occupied_keys":len(table),
            "source_counts":dict(source_counts), "target_counts":dict(margins),
            "profiles":counts, "signed_factors":factors, "name_order":names,
            "matrix":matrix, "false_directions":false_pairs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=HERE/"three-target-counts.json")
    args = parser.parse_args()
    print(json.dumps(check(args.input.read_bytes(), json.loads((HERE/"expected.json").read_bytes())),
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
