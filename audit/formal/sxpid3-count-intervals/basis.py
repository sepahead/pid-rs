"""Independent finite test of the seven rounds, using the original Lean literals."""
from ast import literal_eval
from itertools import combinations
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from receipt import pinned, require


def rows(raw, name):
    lines = raw.decode().split("def " + name + " ", 1)[1].split("match i.val with\n", 1)[1]
    result = []
    for line in lines.splitlines()[:18]:
        key, value = line.strip().split(" => ")
        if key != "| " + (str(len(result)) if len(result) < 17 else "_"):
            raise ValueError(key)
        result.append(literal_eval(re.sub(r"\b(true|false)\b", lambda m: m[1].title(), value)))
    if len(result) != 18:
        raise ValueError(name)
    return result


def compare(src):
    registry = (src / "RegistryData.lean").read_bytes()
    literal = (src / "A2Rows.lean").read_bytes()
    families = rows(registry, "registryMasks")
    # Enumerate every nonempty family of incomparable nonempty masks, in source order.
    expected_families = [list(f) for size in range(1, 8)
                         for f in combinations(range(1, 8), size)
                         if all(a & b not in (a, b) for a, b in combinations(f, 2))]
    require(all(type(f) is list and all(type(m) is int for m in f) for f in families)
            and families == expected_families, "mask families")
    truth = [{p for p in range(8) if any(p & a == a for a in f)} for f in families]
    below = [[j for j, t in enumerate(truth) if t > s] for s in truth]
    n = range(len(families))
    eye = [[int(i == j) for j in n] for i in n]
    current = [[0 for j in n] for i in n]
    for _ in range(7):
        previous = current
        current = [[eye[i][j] - sum(previous[k][j] for k in below[i])
                    for j in n] for i in n]
    # Compare only after computing the full matrix from the match patterns.
    counts = {}
    for name, count in (("zeta", 129), ("mobius", 65)):
        words = rows(literal, name)
        for word in words:
            require(type(word) is list and all(type(t) is tuple and len(t) == 2
                    and type(t[0]) is bool and type(t[1]) is int and t[1] in n for t in word),
                    "signed index in " + name)
            columns = [k for _, k in word]
            require(columns == sorted(set(columns)), "column order in " + name)
        counts[name] = sum(map(len, words))
        require(counts[name] == count, "term count in " + name)
        matrix = [[sum(1 if sign else -1 for sign, k in w if k == j)
                   for j in n] for w in words]
        expected = current if name == "mobius" else [
            [int(j in below[i] or j == i) for j in n] for i in n]
        if expected != matrix:
            raise ValueError(name)
    residual = [(i, j, previous[i][j]-current[i][j]) for i in n for j in n
                if previous[i][j] != current[i][j]]
    if residual != [(6, 16, -48)]:
        raise ValueError("unexpected short iteration")
    pinned("RegistryData.lean", registry)
    pinned("A2Rows.lean", literal)
    for name, count in counts.items():
        print(name, count, "terms")
    print("six minus seven", residual)


if __name__ == "__main__":
    compare(Path(sys.argv[1]))
