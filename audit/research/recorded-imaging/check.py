"""Mutations and small examples for the two imaging analyses."""

import argparse
from copy import deepcopy
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
from pathlib import Path
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
A = runpy.run_path(str(HERE / "compare.py"))
B = runpy.run_path(str(HERE / "direct.py"))
need = A["need"]
law = A["law"]


def structural_control(data):
    """Retain the original incorrect equality test as a counterexample."""

    def prior_loss(table, p):
        total = D(0)
        for (negative, positive), value in zip(table, p, strict=True):
            for count, prob in ((negative, 1 - value), (positive, value)):
                if count:
                    total -= count * A["ln"](prob)
        return total / sum(map(sum, table))

    changes = []
    for key in sorted(k for k in data if k.endswith("ra")):
        train, test = [law(data[key][stage]) for stage in ("train", "test")]
        for side in ("first", "second"):

            def collapse(rows):
                return (
                    A["vector"](rows, A["select"](0, side)),
                    (0, 0),
                    A["vector"](rows, A["select"](3, side)),
                    (0, 0),
                )

            paired = A["fitted"](collapse(train), "pair")
            one = A["fitted"](train, side)
            before = prior_loss(collapse(test), paired) - prior_loss(test, one)
            if before != 0:
                changes.append((key, side, str(before)))
            # The old test compared decimal approximations in different orders.
            # Equality for the corrected loss supplements the exact rational tests.
            result = A["frequency"](test, one)
            need(
                result == A["frequency"](collapse(test), paired), "constant regression"
            )
    expected = [
        ("e1ra", "second", "-4E-60"),
        ("e2ra", "second", "3E-60"),
        ("e5ra", "second", "-4E-60"),
        ("f1ra", "first", "4E-60"),
        ("f3ra", "first", "-4E-60"),
        ("f4ra", "first", "-4E-60"),
        ("f5ra", "first", "4E-60"),
    ]
    need(changes == expected, "old decimal differences changed")
    print("order differences", changes)


def check(rust):
    refused = []

    def reject(expected, fn, *args):
        try:
            fn(*args)
        except ValueError as ex:
            if str(ex) != expected:
                raise
            refused.append(expected)
        else:
            raise ValueError(f"accepted {expected}")

    for bad in (
        [1] * 7,
        [1] * 9,
        [-1] + [1] * 7,
        [1.0] + [1] * 7,
        [False] + [1] * 7,
        [5001] + [0] * 7,
    ):
        reject("cell counts", law, bad)
        reject("table", B["events"], bad)
    for bad in ([0] * 8, [625] * 7 + [626]):
        reject("table size", law, bad)
        reject("table", B["events"], bad)
    table = law([1] * 8)
    reject("incomplete probability", A["frequency"], table, [F(1, 2)] * 3)
    reject("incomplete code", A["recode"], table, [0] * 3, 1)
    reject("forecast range", A["frequency"], table, [F(4, 3)] * 4)
    reject("zero observed probability", A["frequency"], table, [F(0)] * 4)
    reject("tie choice", A["decide"], [F(1, 2)] * 4, 2)
    reject("actions", A["action"], table, [0, 0, 0, 2])
    reject("summary count", A["summarise"], [])
    reject("counts digest", A["read"], "face-task", A["FISH"])
    need(A["fitted"](table, "either") == tuple([F(1, 2)] * 4), "balanced forecast")
    # Two different instruments can print the same number for different posteriors.
    for a in range(2):
        sample = law([a, 1 - a, 1 - a, a, 0, 2, 2, 0])
        q = A["fitted"](sample, "either")
        need(
            q[0] == F(2, 3)
            and len(set(q)) == 4
            and A["fitted"](sample, "pair")[0] == F(2 - a, 3),
            "table identity",
        )
    t = law([0, 1, 1, 0, 1, 1, 1, 1])
    q = A["fitted"](t, "either")
    p = A["fitted"](t, "pair")
    need(q[0] == q[1] == F(1, 2) and p[0] > F(1, 2) > p[1], "query collision")
    for test, loss in (([1, 1, 1, 1], D(0)), ([0, 2, 2, 0], D(2).ln())):
        records, _, _ = A["storage"](law(test + [0] * 4), p, q)
        first = records[0]
        need(
            abs(D(first["loss"]) - loss) < D("1e-14")
            and not first["recover_p"]
            and not any(first["lookup"]),
            "collision cost",
        )
    values = [F(46, 100), F(54, 100), F(1, 4), F(3, 4)]
    for k, target in [(0, (0, 1, 0, 1)), (1, (F(1, 2), F(1, 2), F(1, 5), F(4, 5)))]:
        need(
            A["rounded"](values, k)
            == target
            == tuple(B["rounded"](x, k) for x in values),
            "decimal ties",
        )
    # Require the Rust client to exercise its parser and actual PID output.
    cells = [1, 1, 2, 1, 0, 2, 1, 4]
    _, avg, local = A["empirical"](law(cells))
    want = {"test": (cells, avg, local)}
    source = "test 1 1 2 1 0 2 1 4\n"

    def run(data):
        return subprocess.run(
            [rust], text=True, input=data, capture_output=True, timeout=30
        )

    good = run(source)
    need(
        good.returncode == 0
        and not good.stderr
        and A["check_reply"](good.stdout, want) == 8,
        "Rust baseline",
    )
    lines = good.stdout.splitlines()

    def change(n, index, value):
        copy = lines.copy()
        cells = copy[n].split()
        cells[index] = value
        copy[n] = " ".join(cells)
        return "\n".join(copy)

    for bad, why in [
        ("", "Rust coverage"),
        ("\n".join(lines[1:]), "Rust coverage"),
        ("\n".join(lines[:-1]), "Rust coverage"),
        (good.stdout + lines[0], "Rust roster"),
        (change(1, 1, "4"), "Rust roster"),
        (change(0, 0, "another"), "Rust roster"),
        (change(0, 2, "11"), "Rust frequencies"),
        (change(1, 3, "0.95"), "Rust frequencies"),
        (change(0, 4, "42"), "Rust values"),
        (change(1, 7, "42"), "Rust values"),
        (change(0, -1, ""), "Rust values"),
    ]:
        reject(why, A["check_reply"], bad, want)
    reject("Rust coverage", A["check_reply"], "", {})
    for data, why in [
        ("", "empty input"),
        (source * 2, "duplicate table"),
        ("short 1 2 3\n", "eight counts"),
        ("too_many 0 0 5001 0 0 0 0 0\n", "count bound"),
        ("zero " + "0 " * 8 + "\n", "size"),
        ("huge " + "1000 " * 8 + "\n", "size"),
        ("bad -1 " + "1 " * 7 + "\n", "integer"),
    ]:
        trial = run(data)
        need(
            trial.returncode > 0 and why in trial.stderr and "panicked" in trial.stderr,
            "wrong rejection " + why,
        )
        refused.append(why)
    data = A["read"]("zebrafish", A["FISH"])
    fish = json.loads((HERE / "zebrafish/results.json").read_bytes())
    human = A["read"]("face-task", A["FACE"])
    structural_control(human)
    face = json.loads((HERE / "face-task/results.json").read_bytes())
    reject("cases", A["analyse"], {}, "zebrafish")
    reject("case list", B["all_cases"], "zebrafish", {}, fish)
    absent = deepcopy(human)
    del absent["e5pi"]["alternative"]
    reject("timing comparisons", B["all_cases"], "face-task", absent, face)
    bad = deepcopy(data)
    bad["z00"]["test_last"][0] += 1
    reject("last alignment", A["analyse"], bad, "zebrafish")
    example = fish["cases"]["z00"]
    reject("last target pairs", B["case"], bad["z00"], example)

    def replace(root, route, value):
        copy = deepcopy(root)
        row = copy
        for key in route[:-1]:
            row = row[key]
        row[route[-1]] = value
        return copy

    B["case"](data["z00"], example)
    for route, value, why in [
        (("train", "support"), 0, "support"),
        (("test", "atoms", 0), "10", "information"),
        (("test", "signs", 11), 1, "atom sign"),
        (("test", "signs", 0), 0, "atom sign"),
        (("codes", 0, "distinct"), 3, "rounding"),
        (("codes", 0, "loss"), "0.1", "coding loss"),
        (("codes", 0, "recover_p"), False, "reconstruction"),
        (("codes", 0, "same_rates"), False, "collision"),
        (("codes", 0, "lookup", 0), False, "action recovery"),
        (("one_bit", "mask"), 5, "training selection"),
        (("one_bit", "refits"), [], "masks"),
        (("scores", "first", "ties"), 1, "tie count"),
        (("scores", "first", "false_miss", 0), [4, 2], "errors"),
        (("scores", "first", "log"), "-0.4", "log loss"),
        (("scores", "first", "square"), "1/2", "squared error"),
        (("scores", "first", "p", 0), "1/2", "probabilities"),
        (("mae", 0), "1", "absolute error"),
        (("directions", "base-pair"), [-1, 1], "gain"),
        (("unseen",), 999, "constants or unseen"),
    ]:
        reject(why, B["case"], data["z00"], replace(example, route, value))
    B["grouped"](fish["cases"], fish["groups"])
    for route, value, why in [
        (("n",), 63, "group count"),
        (("scores", "base", 0), "0.1", "mean log loss"),
        (("scores", "base", 2, 0), [-1, 0], "total errors"),
        (("test_signs", 0), [0, 0, 0], "sign total"),
        (("codes", "0", 4), [-1, -1], "action totals"),
        (("gain", "pair-bit", 0), [-1, 0, 0], "gain total"),
        (("mae", 2), "-1", "mean absolute error"),
        (("unseen",), -1, "unseen total"),
        (("beats_singles", 0), -1, "joint wins"),
        (("pair_gain_lost", "base", 0), -1, "gain lost"),
    ]:
        reject(
            why,
            B["grouped"],
            fish["cases"],
            replace(fish["groups"], ("fish",) + route, value),
        )
    # Python equality accepts False == 0 and True == 1 == 1.0.
    # Alter one field at a time without changing its numerical value.
    for source, results, key in [(data, fish, "z00"), (human, face, "e1ra")]:
        original = results["cases"][key]
        B["case"](source[key], original)
        for route, new in [
            (("train", "support"), 8.0),
            (("codes", 0, "recover_p"), 1),
            (("scores", "first", "ties"), False),
            (("codes", 0, "lookup", 0), 1),
            (("one_bit", "actions", "pair0", "flip"), key == "e1ra"),
        ]:
            old = original
            for field in route:
                old = old[field]
            need(old == new and type(old) is not type(new), "invalid type control")
            reject("result type", B["case"], source[key], replace(original, route, new))
    for route in [
        ("n",),
        ("scores", "pair", 3),
        ("codes", "0", 5, 0),
        ("test_signs", 0, 0),
    ]:
        summary = fish["groups"]["fish"]
        for field in route:
            summary = summary[field]
        need(type(summary) is int, "invalid group control")
        reject(
            "result type",
            B["grouped"],
            fish["cases"],
            replace(fish["groups"], ("fish",) + route, float(summary)),
        )
    for s in ['{"support":7,"support":8}', '{"a":[{"n":1,"n":1}]}']:
        reject("duplicate key", B["decode"], s)
    for token in ("NaN", "Infinity", "-Infinity"):
        reject("nonfinite token", B["decode"], "[" + token + "]")
    reject("result fields", B["case"], data["z00"], {**example, "extra": 0})
    reject(
        "result length",
        B["case"],
        data["z00"],
        replace(example, ("codes", 0, "threshold"), [True, True, True]),
    )

    # A formerly omitted timing-control input did not affect the saved scores.
    # Generate the actual request again and compare with a second derivation.
    _, original = A["analyse"](human, "face-task")
    _, variant = A["analyse"](
        {k: r.get("alternative", r) for k, r in human.items()}, "face-task"
    )
    original.update({"alt" + k: v for k, v in variant.items() if k.startswith("e")})
    planned = A["expected_inputs"]("face-task")
    coverage = A["require_coverage"]
    need(coverage(original, planned) == 1199, "complete comparison")
    label = "alte1rafirsttrain"
    partial = original.copy()
    cells, means, atoms = partial.pop(label)
    need(len(partial) == 179 and len(atoms) == 4, "missing table control")
    reject("requested tables", coverage, partial, planned)
    reject(
        "requested tables",
        coverage,
        {**partial, "unexpected": original[label]},
        planned,
    )
    reject("requested tables", coverage, {}, {})
    changed = cells.copy()
    changed[0] += 1
    changed[1] -= 1
    need(changed[1] > 0, "count shift")
    reject(
        "requested counts",
        coverage,
        {**original, label: (changed, means, atoms)},
        planned,
    )
    reject(
        "requested support",
        coverage,
        {**original, label: (cells, means, {k: v for k, v in atoms.items() if k})},
        planned,
    )
    reject(
        "requested terms",
        coverage,
        {**original, label: (cells, means[:-1], atoms)},
        planned,
    )
    reject(
        "requested terms",
        coverage,
        {**original, label: (cells, means, {**atoms, 0: atoms[0][:-1]})},
        planned,
    )
    need(len(refused) == 105, f"expected 105 rejections, saw {len(refused)}")
    print("imaging", len(refused), "rejections including seven Rust refusals")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rust", type=Path, required=True)
    with localcontext() as ctx:
        ctx.prec = 60
        check(parser.parse_args().rust.resolve())
