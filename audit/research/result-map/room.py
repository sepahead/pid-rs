"""Reproduce the constructed light and motion example. No sensor files are read."""
import argparse
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
PAINT = runpy.run_path(str(HERE.parent / "symmetric-response/figures/draw.py"))
Canvas, NAVY, INK, TEAL, WINE, GREY, RULE, GOLD, BRONZE = (
    PAINT[k] for k in ("Canvas", "NAVY", "INK", "TEAL", "WINE", "GREY", "RULE", "GOLD", "BRONZE")
)
# Ordered fields. Light on, motion detected, occupied cases, empty cases.
# All sixteen constructed cases have weight 1/16. No fitting or resampling.
DESIGN = ((1, 0, 2, 1), (1, 1, 3, 0), (0, 0, 0, 8), (0, 1, 1, 1))
QUERIES = tuple(v[:2] for v in DESIGN)
PRICES = (1, 2)
RULES = ("all", "either", "both")
PALE, HINT = "#F7F3E9", "#F1F4F7"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def count(design):
    need(tuple(row[:2] for row in design) == QUERIES and
         all(len(row) == 4 and all(type(k) is int and k >= 0 for k in row) and sum(row[2:]) > 0
             for row in design), "ordered positive input frequencies")
    rows = [(a, b, y) for a, b, present, absent in design
            for y, n in ((1, present), (0, absent)) for _ in range(n)]
    need(len(rows) == 16 and sum(r[2] for r in rows) == 6, "six of sixteen")
    return rows


def decision(yes, total, price):
    # Choose occupied only if the expected loss of a false alarm is smaller.
    return int(total - yes < price * yes)


def calculate(design):
    cases = count(design)
    outputs = []
    for a, b in QUERIES:
        groups = {}
        for rule in RULES:
            kept = [y for x, v, y in cases
                    if rule == "all" or (rule == "either" and (a == x or b == v))
                    or (rule == "both" and a == x and b == v)]
            yes, n = sum(kept), len(kept)
            need(n > 0, "empty pool")
            groups[rule] = dict(occupied=yes, total=n,
                                decisions=[decision(yes, n, cost) for cost in PRICES])
        outputs.append(groups)
    losses = {}
    for rule in RULES:
        errors = []
        for j, miss_cost in enumerate(PRICES):
            misses = false = 0
            for a, b, y in cases:
                act = outputs[QUERIES.index((a, b))][rule]["decisions"][j]
                misses += y > act
                false += act > y
            errors.append([false, misses, false + miss_cost * misses])
        losses[rule] = errors
    return {"case": "constructed", "rows": [list(r) for r in design],
            "miss_costs": list(PRICES), "false_alarm_cost": 1, "tie": 0,
            "queries": outputs, "false_miss_cost": losses}


def validate(report):
    """Use marginal counts and inclusion-exclusion. No expansion into observations."""
    need(report["case"] == "constructed" and report["rows"] == [list(r) for r in DESIGN],
         "declared design")
    need(report["miss_costs"] == [1, 2] and report["false_alarm_cost"] == 1 and
         report["tie"] == 0, "declared costs")
    totals = Counter()
    for (a, b, y, n), row in zip(DESIGN, report["queries"], strict=True):
        need(set(row) == set(RULES), "all rules")
        for rule, value in row.items():
            pos, neg = {"both": (y, n), "all": (6, 10)}.get(rule, (0, 0))
            if rule == "either":
                pos, neg = -y, -n
                for c, d, x, v in DESIGN:
                    pos += ((c == a) + (d == b)) * x
                    neg += ((c == a) + (d == b)) * v
            need(0 <= pos <= pos + neg and pos + neg > 0 and
                 pos == value["occupied"] and pos + neg == value["total"], "matching")
            probability = Fraction(pos, pos + neg)
            for price, action in zip(PRICES, value["decisions"], strict=True):
                need(type(action) is int and action == (probability > Fraction(1, price + 1)), "action")
                totals[rule, price, "miss"] += (1 - action) * y
                totals[rule, price, "false"] += action * n
    result = report["false_miss_cost"]
    need(set(result) == set(RULES), "cost coverage")
    for rule in RULES:
        for price, stored in zip(PRICES, result[rule], strict=True):
            f, m = totals[rule, price, "false"], totals[rule, price, "miss"]
            need([f, m, f + price * m] == stored, "loss")
    need(result == {"all": [[0, 6, 6], [10, 0, 10]],
                    "either": [[0, 3, 3], [1, 1, 3]], "both": [[1, 1, 2], [2, 0, 2]]},
         "cost by action")
    need(report["queries"][3]["both"]["decisions"] == [0, 1], "action at equality")


def fraction(value):
    return str(value["occupied"]) + "/" + str(value["total"])


def mark(canvas, x, y, present):
    if present:
        canvas.lines.append(f'    <circle cx="{x}" cy="{y}" r="3.1" fill="{NAVY}"/>')
    else:
        canvas.box(x - 3.2, y - 0.65, 6.4, 1.3, GREY)


def drawing(data):
    validate(data)
    focus, contrast = data["queries"][0], data["queries"][3]
    height = 306
    c = Canvas(height, "LIGHT AND MOTION    /    WHAT DOES A MATCH MEAN?",
               "Sixteen constructed cases. A dot means occupied. A dash means empty. "
               "The two ways to match can lead to different decisions.")
    c.text(14, 37, "The light is on. The motion sensor is quiet. Is anyone there?", 10.1, NAVY, bold=True)
    c.box(14, 48, 403, 1, RULE)
    for x, label in ((16, "Light"), (62, "Motion"), (126, "Cases"), (244, "Occupied"), (321, "Either"), (383, "Both")):
        c.text(x, 62, label, 8.3, GREY, bold=True)
    for i, (light, motion, y, n) in enumerate(data["rows"]):
        top = 69 + 20 * i
        same = (light == 1, motion == 0)
        if any(same):
            c.box(14, top, 403, 19, PALE if all(same) else HINT)
        c.text(16, top + 12.5, "On" if light else "Off", 9, INK, bold=same[0])
        c.text(62, top + 12.5, "Detected" if motion else "Quiet", 9, INK, bold=same[1])
        for j in range(y + n):
            mark(c, 129 + 12 * j, top + 9.5, j < y)
        c.text(260, top + 12.5, fraction(data["queries"][i]["both"]), 9, NAVY, "middle", True)
        for x, keep in ((332, any(same)), (392, all(same))):
            c.text(x, top + 12.5, "Keep" if keep else "Skip", 8.6,
                   TEAL if keep else GREY, "middle", keep)
    mark(c, 19, 159, True)
    c.text(27, 162, "occupied", 8.3)
    mark(c, 84, 159, False)
    c.text(92, 162, "empty", 8.3)
    c.text(417, 162, "Count each case once, even if both readings match.", 8.3, GREY, "end")
    c.box(14, 172, 403, 1, RULE)
    c.text(14, 187, "Set the price of a missed occupant. A false alarm costs one.", 9.4, NAVY, bold=True)
    for x, label in ((15, "Readings"), (113, "Match"), (175, "Occupied"), (255, "Miss costs 1"), (349, "Miss costs 2")):
        c.text(x, 203, label, 8.0, GREY, bold=True)
    for j, (name, group) in enumerate((("On, quiet", focus), ("Off, detected", contrast))):
        y = 218 + 35 * j
        c.text(15, y + 7, name, 9.0, NAVY, bold=True)
        for i, rule in enumerate(("either", "both")):
            item = group[rule]
            c.text(113, y + 14 * i, rule.capitalize(), 8.7)
            c.text(191, y + 14 * i, fraction(item), 9, INK, "middle", True)
            for k, action in enumerate(item["decisions"]):
                x = 278 + 94 * k
                if group["either"]["decisions"][k] != group["both"]["decisions"][k]:
                    c.box(x - 33, y - 9.5 + 14 * i, 66, 13, PALE)
                c.text(x, y + 14 * i, "Occupied" if action else "Empty", 8.7,
                       TEAL if action else WINE, "middle", True)
        if j == 0:
            c.box(14, y + 23, 403, 0.7, RULE)
    return c.finish("Constructed cases, equal weights. Use the fraction for the selected match. If expected losses tie, answer empty.")


def artifacts(data):
    return {"room-match.json": json.dumps(data, indent=2, sort_keys=True) + "\n",
            "figures/room-match.svg": drawing(data)}


def verify_artifacts(files, expected):
    need(files.keys() == expected.keys(), "file set")
    for path, want in expected.items():
        need(files[path].encode() == want.encode(), "changed " + path)


def challenge(report):
    """Distinguish a reported probability, a code, an action and a cost."""
    forecasts = [Fraction(r["either"]["occupied"], r["either"]["total"])
                 for r in report["queries"]]
    need(len(set(forecasts)) == 4, "ambiguous code")
    order = sorted(range(4), key=forecasts.__getitem__)
    need(order == [2, 3, 0, 1], "order")
    calibrated = {q: Fraction(y, y+n) for q, (_, _, y, n) in zip(forecasts, DESIGN, strict=True)}
    need(all(calibrated[v] < calibrated[w] for v, w in zip(sorted(calibrated),
                                                           sorted(calibrated)[1:])),
         "rank reversal")
    first = forecasts[0]
    need(first / Fraction(6, 16) == Fraction(20, 21) and
         (1-first) / Fraction(10, 16) == Fraction(36, 35), "shared factors")

    def loss(answers, price):
        return sum(n if flag else price*y
                   for flag, (_, _, y, n) in zip(answers, DESIGN, strict=True))

    from itertools import product
    all_rules = list(product((0, 1), repeat=4))
    need(len(set(all_rules)) == 16, "binary rules")
    fixed = [int(a or b) for a, b in QUERIES]
    for j, (price, threshold) in enumerate(((1, Fraction(1, 3)), (2, Fraction(1, 4)))):
        exact = [r["both"]["decisions"][j] for r in report["queries"]]
        need([int(q > threshold) for q in forecasts] == exact ==
             [int(calibrated[q] > Fraction(1, 1+price)) for q in forecasts], "lookup")
        need([k for k in range(4) if fixed[k] != exact[k]] ==
             ([3] if j == 0 else []), "action on the tie")
        need(loss(exact, price) == loss(fixed, price) ==
             min(loss(r, price) for r in all_rules) == 2, "minimum cost")


def controls(case, expected):
    def reject(message, function, *args):
        try:
            function(*args)
        except ValueError as exc:
            need(str(exc) == message, "different refusal")
        else:
            raise ValueError("missed " + message)

    reject("ordered positive input frequencies", count, DESIGN[::-1])
    reject("six of sixteen", count, ((1, 0, 1, 2),) + DESIGN[1:])
    for name in ("duplicate match", "tie", "denominator", "wrong price", "loss"):
        changed = json.loads(json.dumps(case))
        first = changed["queries"][0]["either"]
        if name == "duplicate match":
            first.update(occupied=7, total=17)
            reason = "matching"
        elif name == "tie":
            changed["queries"][3]["both"]["decisions"][0] = 1
            reason = "action"
        elif name == "denominator":
            first.update(total=16)
            reason = "matching"
        elif name == "wrong price":
            changed["miss_costs"][1] = 3
            reason = "declared costs"
        else:
            changed["false_miss_cost"]["both"][0][1] = 0
            reason = "loss"
        need(changed != case, "inactive example")
        reject(reason, validate, changed)
    for path, old, new in (("figures/room-match.svg", ">5/14<", ">7/17<"),
                           ("figures/room-match.svg", ">Empty<", ">Occupied<"),
                           ("room-match.json", '"constructed"', '"recorded"')):
        changed = dict(expected)
        changed[path] = changed[path].replace(old, new, 1)
        need(changed != expected, "unused change")
        reject("changed " + path, verify_artifacts, changed, expected)
    for mode in ("ambiguous code", "order", "shared factors"):
        changed = json.loads(json.dumps(case))
        rows = changed["queries"]
        if mode == "ambiguous code":
            rows[1]["either"] = rows[0]["either"]
        elif mode == "order":
            rows[1]["either"], rows[0]["either"] = rows[0]["either"], rows[1]["either"]
        else:
            rows[0]["either"]["total"] = 15
        need(changed != case, "unchanged control")
        reject(mode, challenge, changed)
    print("Thirteen specific changes rejected")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="create a new folder for the table and drawing")
    args = parser.parse_args()
    data = calculate(DESIGN)
    validate(data)
    challenge(data)
    expected = artifacts(data)
    controls(data, expected)
    where = args.out or HERE
    if args.out:
        where.mkdir()
        (where / 'figures').mkdir()
        for name, value in expected.items():
            (where / name).write_bytes(value.encode())
    verify_artifacts({name: (where / name).read_bytes().decode() for name in expected}, expected)
    print("Sixteen constructed cases. Ordered pairs of costs with misses priced at one and two.")
    print(data["false_miss_cost"])


if __name__ == "__main__":
    main()
