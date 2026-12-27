"""Two distinctions in recorded imaging data. Shared information, fitted gain and the retained action."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from math import fsum, log, prod
from pathlib import Path

import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent
PRIMITIVES = runpy.run_path(str(HERE.parents[1] / "symmetric-response/figures/draw.py"))
Canvas, NAVY, TEAL, WINE, GREY = (
    PRIMITIVES[k] for k in ("Canvas", "NAVY", "TEAL", "WINE", "GREY")
)


DATA_HASH = {
    "face-task": (
        "a092d55f9756134e4a24518f3a5e91c762e956a311878389c6f4b3e50f3dd459",
        "79354735eae9117ea26412678bb8fda22e5e151f02534d71a33f33e213227f17",
    ),
    "zebrafish": (
        "990c423e689bcf8d18e891f45f3e34bc95f60615c666da0e08a88f7016271a0b",
        "24d91d67016505a5ad5cdff23405bdff7c67706a65abc9774cc76006decd3d41",
    ),
}
TASKS = (
    ("0", "Gain"),
    ("1", "Dots"),
    ("2", "Flash"),
    ("4", "Turning"),
    ("5", "Position"),
    ("6", "Open loop"),
    ("7", "Rotation"),
    ("8", "Dark"),
)
PALE, SOFT = "#E6ECF2", "#D2E0E2"


def need(ok, why):
    if not ok:
        raise ValueError(why)


def read(dataset):
    info = []
    for name, pin in zip(("counts", "results"), DATA_HASH[dataset], strict=True):
        raw = (DATA / dataset / (name + ".json")).read_bytes()
        need(sha256(raw).hexdigest() == pin, dataset + " " + name)
        info.append(json.loads(raw))
    source = info[0]
    cases = info[1]["cases"]
    keys = (
        {f"z{i}{j}" for i, _ in TASKS for j in range(8)}
        if dataset == "zebrafish"
        else {
            f"{m}{i}{w}{r}"
            for i in range(1, 6)
            for m in "ef"
            for w in "pr"
            for r in "ai"
        }
    )
    need(source.keys() == cases.keys() == keys, "case names")
    return source, cases


def measures(case, table):
    """Independently count from the eight frequencies for a single panel."""
    train, test = table["train"], table["test"]
    need(len(train) == len(test) == 8 and sum(test) > 0 and sum(train) > 0, "test size")
    models = {
        "base": lambda i, j: True,
        "pair": lambda i, j: i == j,
        "first": lambda i, j: i // 2 == j // 2,
        "second": lambda i, j: i % 2 == j % 2,
        "either": lambda i, j: i // 2 == j // 2 or i % 2 == j % 2,
    }
    exact, loss, forecast = {}, {}, {}
    for model, match in models.items():
        p = []
        for i in range(4):
            observed = [n for k, n in enumerate(train) if match(i, k // 2)]
            p.append(F(1 + sum(observed[1::2]), 2 + sum(observed)))
        record = case["scores"][model]
        need([F(v) for v in record["p"]] == p, "training fit " + model)
        a = [p[k // 2] if k % 2 else 1 - p[k // 2] for k in range(8)]
        exact[model] = prod(q**n for q, n in zip(a, test, strict=True))
        ll = -fsum(n * log(q) for q, n in zip(a, test, strict=True)) / sum(test)
        need(abs(ll - float(record["log"])) < 1e-14, "loss " + model)
        loss[model] = ll
        forecast[model] = p
    for m in models:
        for other in models:
            if m != other:
                diff = exact[other] - exact[m]
                need(
                    case["directions"][m + "-" + other][0] == (diff > 0) - (diff < 0),
                    "direction",
                )
    odds = []
    for k, n in enumerate(test):
        if not n:
            continue
        union = [u for j, u in enumerate(test) if models["either"](k // 2, j // 2)]
        truth = k % 2
        odds.append(
            (F(sum(union[truth::2]) * sum(test), sum(union) * sum(test[truth::2])), n)
        )
    ratio = prod(q**n for q, n in odds)
    shared = fsum(n * log(q) for q, n in odds) / sum(test)
    need(
        (ratio > 1) - (ratio < 1) == case["test"]["signs"][5]
        and abs(shared - float(case["test"]["atoms"][2])) < 1e-14,
        "signed sharing",
    )
    return exact, loss, forecast, shared


def fish(tables, cases):
    stats = Counter()
    colors = {
        "P": (TEAL, "#FFFFFF"),
        "U": (WINE, "#FFFFFF"),
        "B": (NAVY, "#FFFFFF"),
        "0": (PALE, NAVY),
    }
    canvas = Canvas(
        265,
        "CALCIUM IMAGING    /    ONE FISH, EIGHT RECORDING CONDITIONS",
        "In each cell compare the fitted pair and either-match probability with the recent bit on the same later images. The colours repeat the text.",
    )
    canvas.text(
        14,
        36,
        "Does the older reading reduce log loss on later images?",
        9.4,
        NAVY,
        bold=True,
    )
    canvas.text(
        14,
        49,
        "Each column uses 64 consecutive traces. Each row uses a different time interval.",
        7.7,
    )
    canvas.text(14, 68, "Condition", 7.5, GREY, bold=True)
    canvas.text(138, 68, "Trace group", 7.5, GREY, "middle", True)
    canvas.text(239, 68, "Forecasts with lower loss", 8.6, NAVY, bold=True)
    for j in range(8):
        canvas.text(75 + 18 * j, 80, j, 7.6, NAVY, "middle", True)
    for i, (tag, label) in enumerate(TASKS):
        y = 85 + 16 * i
        canvas.text(14, y + 10.2, label, 7.7, NAVY, bold=True)
        for j in range(8):
            k = f"z{tag}{j}"
            v, _, p, _ = measures(cases[k], tables[k])
            need(v["first"] not in (v["pair"], v["either"]), "tie requires a mark")
            pair = v["pair"] > v["first"]
            either = v["either"] > v["first"]
            symbol = "B" if pair and either else "P" if pair else "U" if either else "0"
            stats[symbol] += 1
            if symbol == "P":
                need(len(set(p["either"])) == 4, "report collision")
            x = 75 + j * 18
            bg, fg = colors[symbol]
            canvas.box(x - 8.3, y, 16.7, 14.7, bg)
            canvas.text(x, y + 10.4, symbol, 8.5, fg, "middle", True)
    for i, (symbol, meaning) in enumerate(
        [
            ("B", "Both"),
            ("P", "Pair only"),
            ("U", "Either match only"),
            ("0", "Neither"),
        ]
    ):
        y = 84 + i * 19
        canvas.box(239, y, 15, 14, colors[symbol][0])
        canvas.text(246.5, y + 10.1, symbol, 8, colors[symbol][1], "middle", True)
        canvas.text(261, y + 10.1, meaning, 8, NAVY)
        canvas.text(405, y + 10.1, stats[symbol], 8, NAVY, "end", True)
    canvas.text(
        239, 176, "In all " + str(stats["P"]) + " cells marked P,", 8, TEAL, bold=True
    )
    canvas.text(239, 188, "the four reports were distinct.", 8)
    canvas.text(239, 200, "A lookup could recover the pair.", 8)
    canvas.text(
        14,
        229,
        "The pair beat the recent bit in "
        + str(stats["B"] + stats["P"])
        + " of "
        + str(sum(stats.values()))
        + " cases. The probability from either match did so in "
        + str(stats["B"] + stats["U"])
        + ".",
        8.1,
        NAVY,
        bold=True,
    )
    return canvas.finish(
        "pid-rs   ·   Lueckmann et al., ZAPBench traces, CC BY 4.0. Groups use the same times. The loss is in nats per image."
    )


def people(tables, cases):
    pic = Canvas(
        259,
        "INTACT OR SCRAMBLED    /    FIVE PEOPLE, TWO SEPARATE VISITS",
        "The signed shared information is positive for all ten evaluations. The pair beats both separate forecasts only for participant 04 with the electrical and magnetic readings.",
    )
    pic.text(
        14, 36, "When did the pair beat both single readings?", 9.4, NAVY, bold=True
    )
    pic.text(
        14,
        50,
        "A gain is the single loss minus the pair loss. Positive values favour the pair.",
        7.8,
    )
    for x, m, head, label1, label2 in [
        (14, "e", "Electrical and magnetic", "EEG", "MEG"),
        (223, "f", "Functional magnetic resonance", "Box 1", "Box 2"),
    ]:
        pic.text(x, 70, head, 8.5, NAVY, bold=True)
        for k, label in enumerate(["ID", "Shared", label1, label2, "Both?"]):
            pic.text(
                x + [8, 56, 101, 145, 176][k],
                86,
                label,
                7.5,
                GREY,
                "end" if k in (1, 2, 3) else "middle",
                True,
            )
        victories = 0
        for j in range(5):
            key = m + str(j + 1) + "ra"
            e, s, _, r = measures(cases[key], tables[key])
            y = 92 + 18 * j
            wins = [e["pair"] > e[k] for k in ("first", "second")]
            victories += all(wins)
            need(
                r > 0 and all(e["pair"] != e[k] for k in ("first", "second")),
                "human result",
            )
            pic.text(x + 8, y + 10.4, f"{j + 1:02d}", 7.9, NAVY, "middle", True)
            pic.text(x + 56, y + 10.4, f"{1000 * r:.2f}", 7.9, NAVY, "end")
            for i, k in enumerate(("first", "second")):
                gain = 1000 * (s[k] - s["pair"])
                need(abs(gain) > 0.005 and (gain > 0) == wins[i], "gain label")
                pic.box(x + 62 + 44 * i, y, 42, 14.5, TEAL if wins[i] else PALE)
                pic.text(
                    x + 101 + 44 * i,
                    y + 10.4,
                    f"{gain:+.2f}".replace("-", "−"),
                    7.8,
                    "#FFFFFF" if wins[i] else WINE,
                    "end",
                    True,
                )
            pic.text(
                x + 176,
                y + 10.4,
                "Yes" if all(wins) else "No",
                7.9,
                TEAL if all(wins) else NAVY,
                "middle",
                True,
            )
        pic.text(
            x, 197, f"Lower than both for {victories} of 5 people", 8.3, NAVY, bold=True
        )
    pic.text(
        14,
        216,
        "Shared is the signed average on the evaluation data. Both gains use training fits only.",
        7.7,
    )
    pic.text(
        14,
        229,
        "Every number beside an identifier is in thousandths of a nat per presentation.",
        7.7,
    )
    return pic.finish(
        "pid-rs   ·   Wakeman and Henson, ds000117. Categorical shared exclusions. All eligible presentations in the response window."
    )


def recover(tables, cases):
    totals = Counter()
    for key in sorted(cases):
        record = cases[key]
        p = {m: [F(v) for v in record["scores"][m]["p"]] for m in ("pair", "either")}
        decisions = [v > F(1, 2) for v in p["pair"]]
        found = []
        for j in (0, 1):
            code = [round(v * 10**j) for v in p["either"]]
            possible = len(set(code)) == len(set(zip(code, decisions, strict=True)))
            need(possible == record["codes"][j + 1]["lookup"][0], "decoding")
            found.append(possible)
        totals[tuple(found)] += 1
    _, _, p, _ = measures(cases["z00"], tables["z00"])
    pic = Canvas(
        228,
        "STORING A FORECAST    /    WHOLE NUMBERS OR ONE DECIMAL PLACE?",
        "For two queries the reports lie on opposite sides of one half but both become 0.5. A code can lose an action even with an extra digit.",
    )
    pic.text(
        14,
        36,
        "Can a lookup still recover the pair decision on all four inputs?",
        9.2,
        NAVY,
        bold=True,
    )
    pic.text(
        14,
        50,
        "Use the probability from either match. Round the exact value once. A tie in the pair decision gives 0.",
        7.6,
    )
    pic.text(14, 69, "Gain condition, trace group 0", 8.6, NAVY, bold=True)
    pic.text(271, 69, "All 64 comparisons", 8.6, NAVY, bold=True)
    for x, label in [
        (24, "Bits"),
        (68, "Pair action"),
        (127, "Report"),
        (181, "Whole"),
        (229, "1 decimal"),
    ]:
        pic.text(x, 85, label, 7.3, GREY, "middle", True)
    collisions = {}
    for i, (pair, q) in enumerate(zip(p["pair"], p["either"], strict=True)):
        y = 91 + 18 * i
        act = int(pair > F(1, 2))
        u = int(round(q))
        v = round(q * 10)
        collisions.setdefault(v, set()).add(act)
        need(act == u, "integer decision")
        for x, t in (
            (24, f"{i:02b}"),
            (68, act),
            (127, str(q)),
            (181, u),
            (229, f"{F(v, 10):.1f}"),
        ):
            if x == 229 and i in (1, 2):
                pic.box(x - 19, y, 38, 14.4, WINE)
                pic.text(x, y + 10.2, t, 8.2, "#FFFFFF", "middle", True)
            else:
                pic.text(x, y + 10.2, t, 8.2, NAVY, "middle", x in (68, 181))
    need(collisions[5] == {0, 1}, "lost decision")
    for j, (key, label) in enumerate(
        [
            ((True, False), "Whole only"),
            ((False, True), "One decimal only"),
            ((True, True), "Both precisions"),
            ((False, False), "Neither"),
        ]
    ):
        y = 91 + 18 * j
        pic.text(271, y + 10.2, label, 7.7, NAVY)
        pic.text(411, y + 10.2, totals[key], 8.3, TEAL, "end", True)
    pic.text(
        14,
        179,
        "Inputs 01 and 10 give different actions. Both reports round to 0.5 at one decimal place.",
        8.0,
        WINE,
        bold=True,
    )
    pic.text(
        14,
        194,
        "If the only task is to preserve one fixed decision, the sender can store the action itself.",
        7.6,
    )
    return pic.finish(
        "pid-rs   ·   ZAPBench, Lueckmann et al., CC BY 4.0. Known table and codebook. Action 1 requires pair probability above one half."
    )


def bands():
    """Compare the exact decoder with upper limits, using one specified acquisition."""
    def read_bound(name, expected):
        raw = (DATA / "quantitative" / (name + ".json")).read_bytes()
        need(sha256(raw).hexdigest() == expected, "map input " + name)
        return json.loads(raw)

    acquisition = "BER_20181211/subject1"
    key = acquisition + "/primary/4"
    source = read_bound("tables", "9318f8283b867b7537739f50f74e268790df2c4e874199e281ebfa78487fd189")
    bounds = read_bound("entropy", "70fc3f9d9270c88c7a1375dacc089aa2b771488f4a0b20cacac86b70e4778514")[key]
    order = read_bound("order", "0226dba3171256dfc09371f07992a0196101baabe06566cf145e28c90b228258")[key]
    raw = source[acquisition]["primary"]
    table = raw["bands"]["4"]["table"]
    k = len(table)
    need(k == 4 and all(len(row) == k for row in table), "four bands")
    winners = [max(row) for row in table]
    total = sum(map(sum, table))
    misses = total - sum(winners)
    for i, row in enumerate(table):
        j = k - 1 - i
        need(row[j] == winners[i] and 2 * row[j] > max(sum(row), sum(r[j] for r in table)),
             "strict reverse majority")
    need(total == raw["n"] == bounds["n"] == order["n"], "mask size")
    need(order["aligned"] and misses == order["errors"] == order["cuts"] == bounds["errors"],
         "boundary errors")
    inv, g = (bounds["limits"][name] for name in ("inverse", "G2"))
    need(0 < misses < inv < g, "bound direction")
    pic = Canvas(
        169,
        "7 TESLA    /    WHAT SURVIVES WHEN WE STORE ONLY THE BAND?",
        f"Berlin, first person. Reversal gives {misses:,} errors. Upper limits are {inv:,} "
        f"from two entropy summaries and {g:,} from the two informative means.",
    )
    pic.text(14, 35, "A   Count the paired labels", 9.3, NAVY, bold=True)
    pic.text(231, 35, "B   Compare errors with limits", 9.3, NAVY, bold=True)
    pic.box(219, 28, .65, 113, SOFT)
    pic.text(14, 49, "Contrast", 7.5, GREY)
    pic.text(133, 49, "Time band", 7.5, GREY, "middle")
    for j in range(k):
        pic.text(73+40*j, 61, j, 8, NAVY, "middle", True)
    for i,row in enumerate(table):
        y = 65 + 15*i
        pic.text(31, y+9.6, i, 8, NAVY, "middle", True)
        for j,c in enumerate(row):
            x = 54 + 40*j
            winner = j == k-1-i
            pic.box(x, y, 38, 13.5, TEAL if winner else "#F7F3E9" if c else PALE)
            pic.text(x+19, y+9.5, f"{c:,}", 7.7, "#FFFFFF" if winner else WINE if c else GREY,
                     "middle", bool(c))
    pic.text(14, 138, "Reverse the order. The four largest cells win.", 7.5, NAVY)
    for i, (name, value, shade) in enumerate((
        ("Count from reversal", misses, TEAL),
        ("Limit from entropy", inv, NAVY),
        ("Limit from G2", g, WINE),
    )):
        y = 53 + 25*i
        pic.text(231, y, name, 8.3, shade, bold=True)
        pic.text(417, y, f"{value:,}", 8.6, shade, "end", True)
        pic.box(231, y+4, 186, 5, PALE)
        pic.box(231, y+4, 186*value/g, 5, shade)
    pic.text(231, 126, "All bars start at zero errors.", 7.5, NAVY)
    pic.text(231, 138, "A limit does not identify the rule.", 7.5, NAVY)
    return pic.finish(
        f"Völker, Traveling Heads 2.0    /    Berlin, person 1    /    {total:,} positions with positive T1    /    pid-rs calculation"
    )


def figures():
    tables, cases = read("zebrafish")
    return {
        "trace-forecast": fish(tables, cases),
        "stored-action": recover(tables, cases),
        "face-forecast": people(*read("face-task")),
        "contrast-bands": bands(),
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    for name, value in figures().items():
        target = HERE / (name + ".svg")
        if args.write:
            target.write_text(value, encoding="utf-8")
        elif value.encode() != target.read_bytes():
            raise ValueError("stale figure " + name)
        print(name, sha256(value.encode()).hexdigest())
