#!/usr/bin/env python3
"""Deliberately corrupt one input, calculation or conclusion. Run only local project code."""
from copy import deepcopy
from fractions import Fraction as R
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
PROGRAM = HERE / "compare.py"


def require(result, name):
    if result is not True:
        raise ValueError(name)


class Refusals:
    def __init__(self):
        self.done = []

    def reject(self, tag, message, task):
        require(tag not in self.done, "duplicate control")
        try:
            task()
        except ValueError as exc:
            require(str(exc) == message, f"unrelated failure for {tag}: {exc}")
        else:
            raise ValueError(f"false acceptance of {tag}")
        self.done.append(tag)


def changes(source, old, new):
    require(source.count(old) == 1, "mutation target " + old)
    result = {"__file__": str(PROGRAM), "__name__": "changed_comparison"}
    exec(compile(source.replace(old, new), str(PROGRAM), "exec"), result)
    return result


def main():
    first = runpy.run_path(str(PROGRAM))
    second = runpy.run_path(str(HERE / "recount.py"))
    raw = first["load_data"]()
    good = first["records"](raw)
    prior = second["read"]("analysis-normal.json.txt", second["REPORT"])
    source = PROGRAM.read_text()
    stored = json.loads((HERE / "results.json").read_bytes())["office"]
    actual = first["box"]
    require(len(good) == 14 and len(stored["cases"]) == 252, "unchanged inputs")
    passed = Refusals()
    box = first["box"]
    box(1, (1, 1))
    first["logarithm"](R(2), 2)
    require(box(1, (1, 1))[0] == R(4, 3) and box(1, (0, 1))[0] == 1, "positive and flat controls")
    require(box(1, (1, 1)) is box(1, (1, 1)), "cached path not exercised")
    for tag, error, task in [
        ("non-Boolean", "truth", lambda: first["need"](1, "truth")),
        ("empty widths", "box inputs", lambda: box(3, ())),
        ("zero base", "box inputs", lambda: box(0, (1, 2))),
        ("negative width", "box inputs", lambda: box(1, (-1, 1))),
        ("cached Boolean", "box inputs", lambda: box(True, (1, 1))),
        ("cached field", "box inputs", lambda: box(1, (True, 1))),
        ("cached float", "box inputs", lambda: box(1, (1, 1.0))),
        ("unmodelled k", "box inputs", lambda: box(1, (1, 1, 1, 1))),
        ("empty event", "supported pattern counts", lambda: list(first["inverted"]([1, 0]))),
        ("zero log", "log domain", lambda: first["logarithm"](R(0), 2)),
        ("empty series", "series domain", lambda: first["logarithm"](R(2), 0)),
        ("d outside", "positive switch inputs", lambda: first["switch"](1, R(1), R(0))),
        ("k outside", "positive switch inputs", lambda: first["switch"](0, R(1), R(1))),
        ("c outside", "positive switch inputs", lambda: first["switch"](3, R(-1), R(1))),
        ("reversed ends", "interval endpoints", lambda: first["sign"]((R(2), R(1)))),
        ("inexact end", "interval endpoints", lambda: first["sign"]((R(0), 0.1))),
        ("mixture pole", "integrated power needs k at least two",
         lambda: first["shape"](1, R(1, 2), R(1, 5), True)),
        ("pole", "offset range", lambda: first["shape"](2, R(1), R(1), False)),
        ("impossible moments", "moment feasibility",
         lambda: first["extremes"](R(1, 2), R(1, 8), lambda z: z)),
        ("contradictory sign", "wrong interval sign at A",
         lambda: first["agreement"]("A", R(2), (R(-2), R(-1)), "+")),
        ("false equality", "exact product mismatch",
         lambda: first["agreement"]("A", R(2), (R(0), R(0)), "0")),
        ("unsettled sign", "loss of established sign", lambda: first["test_position"]("+", "?")),
        ("duplicated key", "duplicate key", lambda: first["distinct"]([("a", 0), ("a", 1)])),
    ]:
        passed.reject(tag, error, task)
    require(len(passed.done) == 23, "input control coverage")

    def change_plate(tag, error, edit):
        changed = deepcopy(raw)
        g = changed["results"][0]
        ev = g["evaluations"][0]
        edit(g, ev["diagnostics"], ev["mgw"]["nodes"])
        passed.reject(tag, error, lambda: first["records"](changed))

    change_plate("source swap", "source order", lambda g, d, n: g["source_order"].reverse())
    change_plate("alter class", "outcome identity", lambda g, d, n: g["classes"].__setitem__(1, True))
    change_plate("missing law", "evaluation roster", lambda g, d, n: g["evaluations"].pop())
    change_plate("missing node", "18 reference nodes", lambda g, d, n: n.pop())
    change_plate("wrong mask", "reference masks", lambda g, d, n: n[0]["source_masks"].pop())
    change_plate("wrong decimal", "reference type", lambda g, d, n: n[0]["decimal80"].__setitem__(1, 0))
    change_plate("lost row", "declared row totals", lambda g, d, n: d["joint_counts"].pop())
    change_plate("row order", "input row order", lambda g, d, n: d["joint_counts"].reverse())
    change_plate("Boolean count", "integer fields", lambda g, d, n: d["joint_counts"][0].__setitem__(4, True))
    change_plate("missing weight", "total count", lambda g, d, n: d["joint_counts"][0].__setitem__(4, 1))
    change_plate("target swap", "target counts", lambda g, d, n: d["target_counts"].reverse())
    require(len(passed.done) == 34, "data control coverage")
    for key, old, wrong, error in [
        ("original exponent", "rect*b*d**3*comparison", "rect*b*d*comparison", "switch identity"),
        ("second factor", "w = factor * k*(k+1)*v/2", "w = factor * k*(k+1)*v", "second-order scaling"),
        ("wrong power", "(1+2*d)**(-k-4)", "(1+2*d)**(-k-3)", "switch identity"),
        ("wrong factor", "c = (k+2)*(k+3)*m/(24", "c = (k+2)*(k+3)*m/(25", "switch identity"),
        ("wrong direction", "u4 - u2 == rect", "u2 - u4 == rect", "switch identity"),
        ("second point", "x, y = b/a, (a-b)/(1-a)", "x, y = b/a, a-b", "extreme moments"),
        ("lost weight", "p, q = a*a/b", "p, q = a*a/(2*b)", "extreme moments"),
        ("wrong fourth", "m = 3*v*v - Q(sum(w**4", "m = 3*v*v + Q(sum(w**4", "central moments"),
        ("wrong moment", "s, t = 1-r, 1+r", "s, t = 1+r, 1+r", "small-width ratio"),
    ]:
        changed = changes(source, old, wrong)
        passed.reject(key, error, lambda: changed["box"](3, (1, 2)))
    require(len(passed.done) == 43, "formula controls")

    def previous(tag, section, field, altered, error):
        record = prior["results"][0]["anchors"][0][section][0]
        old = record[field]
        record[field] = altered
        passed.reject(tag, error, lambda: second["recount"](prior, raw, stored, actual))
        record[field] = old

    previous("old endpoint", "plus", "upper", "1/1", "prior interval")
    previous("old count", "plus", "event_count", 1, "event masses")
    previous("old pattern", "plus", "maximal_pattern_counts", [0], "event masses")
    previous("old interval sign", "net", "sign", "wrong", "prior sign")
    previous("old frequency", "minus", "pattern_denominator", 1, "event masses")
    for change, edit, why in [
        ("empty signs", lambda rows: rows.clear(), "sign roster"),
        ("repeated position", lambda rows: rows.append(rows[0]), "duplicate position"),
        ("invented product", lambda rows: rows[0].__setitem__(2, "?"), "product sign"),
        ("invented gain", lambda rows: rows[0].__setitem__(3, "00000000" if rows[0][3] != "00000000" else "++++++++"), "recomputed interval sign"),
    ]:
        altered = deepcopy(stored)
        edit(altered["cases"])
        passed.reject(change, why, lambda: second["recount"](prior, raw, altered, actual))
    require(len(passed.done) == 52, "negative case count")
    print("52 rejected changes. Each failed at the expected input, formula or recorded position.")


if __name__ == "__main__":
    main()
