"""Independent finite test of the seven rounds, using the original Lean literals."""
from ast import literal_eval
from pathlib import Path
import re
import sys


def rows(file, name):
    lines = file.read_text().split("def " + name + " ", 1)[1].split("match i.val with\n", 1)[1]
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
    families = rows(src / "RegistryData.lean", "registryMasks")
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
    for name in ("zeta", "mobius"):
        words = rows(src / "A2Rows.lean", name)
        matrix = [[sum(1 if sign else -1 for sign, k in w if k == j)
                   for j in n] for w in words]
        expected = current if name == "mobius" else [
            [int(j in below[i] or j == i) for j in n] for i in n]
        if expected != matrix:
            raise ValueError(name)
        print(name, sum(map(len, words)), "terms")
    residual = [(i, j, previous[i][j]-current[i][j]) for i in n for j in n
                if previous[i][j] != current[i][j]]
    print("six minus seven", residual)
    if residual != [(6, 16, -48)]:
        raise ValueError("unexpected short iteration")


if __name__ == "__main__":
    compare(Path(sys.argv[1]))
