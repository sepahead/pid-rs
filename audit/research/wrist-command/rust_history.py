"""Audit every binary64 PID result from the isolated release client."""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
study = runpy.run_path(str(HERE / "worlds.py"))
lib, sw, need = (study[k] for k in ("lib", "sw", "need"))


def inputs():
    need(lib["digest"](HERE/"worlds.json") ==
         "dfb492c0570011288161e2379a1a4c72bf2ecd79070c6e1897928117647f1046",
         "changed finite table")
    need(lib["digest"](HERE/"rust-history-plan.md") ==
         "ffe28685faac39d7d44b22b567bf11b8fe92ce74b28a4b381ff6b0f7942acc75",
         "changed plan")
    runs = lib["load"](seals=study["SEALS"])
    payload, points = [], []
    for version_id, name in enumerate(lib["BUILDS"]):
        for label, entries in runs[name].items():
            run = 10*version_id + int(label)
            e, w, _ = sw["partitions"]({k: v["rows"] for k, v in entries.items()})
            for t in range(1, 65):
                for i in range(4):
                    values = (run, t, i, *e[i][t-1], *w[i][t-1])
                    payload.append(" ".join(map(str, values))+"\n")
                points.append(([h[:t] for h in e], [h[:t] for h in w]))
    need(len(points) == 1280 and len(payload) == 5120, "input count")
    return "".join(payload).encode(), points + [("0011", "0101"), ("0012", "0122")]


def factors(east, west, i):
    terms, atoms = sw["local"](east, west, i)
    # Each setting has exactly one row. All misinformative components vanish.
    return ([v for q in atoms for v in [q, Fraction(1), q]], list(terms[:3]))


def expected(points):
    exact = {}
    synergies = {}
    for step, (east, west) in enumerate(points):
        group = [factors(east, west, i) for i in range(4)]
        mean = sw["combine"]([a+b for a, b in group])
        for i, (atoms, _) in enumerate(group):
            keys = [east.index(east[i]), west.index(west[i])]
            exact[step, str(i)] = (keys, atoms, 1)
            synergies[step, i] = atoms[-1]
        for tag in ("full", "average"):
            exact[step, tag] = ([], mean, 4)
    need(len(exact) == 7692 and len(synergies) == 5128, "answer count")
    need(all(val == (Fraction(4, 3) if step == 1280 else 1)
             for (step, _), val in synergies.items()), "exact positive and zero controls")
    return exact


def verify(lines, reference):
    need(len(lines) == len(reference), "line count")
    seen = set()
    largest = Decimal(0)
    total = 0
    logs = {}
    with localcontext() as ctx:
        ctx.prec = 60
        for line in lines:
            words = line.split()
            need(len(words) >= 2, "record")
            key = (int(words[0]), words[1])
            need(key not in seen and key in reference, "row identity")
            seen.add(key)
            labels, quantities, size = reference[key]
            need(len(words) == 2+len(labels)+len(quantities), "width")
            need(list(map(int, words[2:2+len(labels)])) == labels, "swapped labels")
            for token, value in zip(words[2+len(labels):], quantities, strict=True):
                x = Decimal.from_float(float(token))
                need(x.is_finite(), "nonfinite")
                if (value, size) not in logs:
                    logs[value, size] = (Decimal(value.numerator)/value.denominator).ln()/size
                error = abs(x - logs[value, size])
                need(error <= Decimal("1e-12"), "atom or information discrepancy")
                largest = max(largest, error)
                total += 1
    need(seen == set(reference) and total == 1282*(4*12+2*15), "numeric coverage")
    return total, largest


def check_rejections(lines, answers):
    def altered(k, word, new):
        changed = lines.copy()
        fields = changed[k].split()
        need(fields[word] != new, "unchanged mutation")
        fields[word] = new
        changed[k] = " ".join(fields)
        return changed

    last_crossed = 1280*6
    wrong_side = next(i for i, row in enumerate(lines) if len(row.split()) == 16 and
                      row.split()[2] != row.split()[3])
    swapped = lines.copy()
    fields = swapped[wrong_side].split()
    fields[2], fields[3] = fields[3], fields[2]
    swapped[wrong_side] = " ".join(fields)
    tests = [
        (lines[:-1], "line count"), (lines + lines[:1], "line count"),
        ([lines[1], *lines[1:]], "row identity"), (swapped, "swapped labels"),
        (altered(0, 2, "4"), "swapped labels"), (altered(0, 4, "nan"), "nonfinite"),
        (altered(0, 4, "1e-5"), "atom or information discrepancy"),
        (altered(last_crossed, -1, "0"), "atom or information discrepancy"),
        (altered(-1, -3, "-1"), "atom or information discrepancy"),
        ([*lines[:-1], lines[-1]+" 0"], "width"),
    ]
    for mutated, why in tests:
        try:
            verify(mutated, answers)
        except ValueError as exc:
            need(str(exc) == why, "wrong rejection")
        else:
            raise ValueError("missed rejection " + why)
    return len(tests)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    p = parser.parse_args()
    stdin, points = inputs()
    answers = expected(points)
    program = p.executable.resolve(strict=True)
    data = subprocess.run([program], input=stdin, capture_output=True, check=True, timeout=600)
    need(not data.stderr and data.stdout.endswith(b"\n"), "output streams")
    lines = data.stdout.decode("ascii").splitlines()
    total, error = verify(lines, answers)
    count = check_rejections(lines, answers)
    for wrong, reason in [(stdin.replace(b"0 1 0 ", b"0 1 1 ", 1), b"out of bounds"),
                          (stdin.split(b"\n", 1)[0]+b"\n", b"missing request"),
                          (stdin+b"1\n", b"unexpected inventory")]:
        result = subprocess.run([program], input=wrong, capture_output=True, timeout=600)
        need(result.returncode == 1 and reason in result.stderr, "client rejection")
    print("1282 inputs, 7692 records,", total, "numbers,", count, "reader and 3 client rejections.")
    print("Maximum absolute difference (nats):", error)
    print("Input and output SHA256:", sha256(stdin).hexdigest(), sha256(data.stdout).hexdigest())


if __name__ == "__main__":
    main()
