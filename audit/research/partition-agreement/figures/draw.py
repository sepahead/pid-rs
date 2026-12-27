"""Check error limits and whole-train or activity comparisons on fixed tables."""

from fractions import Fraction
from hashlib import sha256
from itertools import permutations
import json
from math import fsum, log
from pathlib import Path

import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "observed.json"
PRIMITIVES = runpy.run_path(str(HERE.parents[1] / "symmetric-response/figures/draw.py"))
Canvas, NAVY, TEAL, WINE, GREY = (
    PRIMITIVES[k] for k in ("Canvas", "NAVY", "TEAL", "WINE", "GREY")
)
EXAMPLES = runpy.run_path(str(HERE.parent / "check.py"))["EXAMPLES"]

DATA_HASH = "4cb17fbf4d37112acb1aeac87b7a48e5dce3d1987a48d0a81fa675c3bffee82b"


def results(path):
    data = path.read_bytes()
    if sha256(data).hexdigest() != DATA_HASH:
        raise ValueError("checked run table")
    return json.loads(data)["runs"]


def example(table):
    n = sum(table)
    a = [sum(table[k : k + 3]) for k in range(0, 9, 3)]
    b = [sum(table[k::3]) for k in range(3)]
    if not a == b == [1, 1, 2] or n != 4 or max(table) != 1:
        raise ValueError("joint and marginal masses")
    # Prefer the first optimum in lexicographic order. Do not select empty cells.
    keep = max(
        (
            [3 * i + j for i, j in enumerate(p) if table[3 * i + j]]
            for p in permutations(range(3))
        ),
        key=len,
    )
    d, v = Fraction(1), Fraction(1)
    for k, c in enumerate(table):
        if c:
            i, j = divmod(k, 3)
            d *= Fraction((a[i] + b[j] - c) ** 2, a[i] * b[j]) ** c
            v *= Fraction(a[i] * b[j], c * c) ** c
    return n, keep, d, v


def certifies(product, n, limit):
    """The log bound is sufficient. Equality at the permitted error passes."""
    if product < 1 or n <= 0 or not 0 <= limit <= 1:
        raise ValueError("bound inputs")
    return product**limit.denominator <= 4 ** (n * limit.numerator)


def matching():
    limit = Fraction(2, 5)
    fig = Canvas(
        188,
        "ONE LABEL PER PARTNER    /    WHAT CAN THE SUMMARY CERTIFY?",
        "Two tables have the same entropies. A matching keeps two of four cases in A and three in B. "
        "The limit from the informative unique contributions certifies B at a tolerance of two errors per five cases.",
    )
    fig.text(
        14,
        35,
        "A white 1 on a dark square marks a case kept by one best matching.",
        9.2,
        NAVY,
        bold=True,
    )
    fig.text(
        14,
        48,
        f"Each 1 counts once. Keep at most one per row and column. Allow at most {float(limit):.0%} errors.",
        7.65,
    )
    for i, (tag, raw) in enumerate(zip(("A", "B"), EXAMPLES, strict=True)):
        n, keep, d, v = example(raw)
        x = 14 + 207 * i
        fig.text(x, 66, f"{tag}    Keep {len(keep)} of {n}", 8.3, NAVY, bold=True)
        for k, c in enumerate(raw):
            row, col = divmod(k, 3)
            a = x + 19 * col
            b = 74 + 18 * row
            fig.box(a, b, 17, 16, TEAL if k in keep else "#F7F3E9" if c else "#E6ECF2")
            fig.text(
                a + 8.5,
                b + 11,
                str(c),
                8.7,
                "#FFFFFF" if k in keep else WINE if c else GREY,
                "middle",
                True,
            )
        actual = Fraction(n - len(keep), n)
        for j, (label, val) in enumerate(
            (
                ("Actual error", float(actual)),
                ("Limit from V", log(v) / (n * log(4))),
                ("Limit from D", log(d) / (n * log(4))),
            )
        ):
            y = 84 + 18 * j
            col = TEAL if j == 2 else NAVY
            fig.text(x + 66, y, label, 7.65, col, bold=True)
            fig.text(x + 184, y, f"{100 * val:.2f}%", 8.4, col, "end", True)
        # Direct matching settles the decision. A large bound is inconclusive.
        if (n, len(keep), d, v) != ((4, 2, 16, 16), (4, 3, 9, 16))[i]:
            raise ValueError("example counts and products")
        if certifies(d, n, limit) != (tag == "B") or certifies(v, n, limit):
            raise ValueError("displayed certificates")
        if certifies(d, n, limit) and actual > limit:
            raise ValueError("a claimed upper limit failed")
        if tag == "B" and (actual != Fraction(1, 4) or certifies(d, n, actual)):
            raise ValueError("passing table with inconclusive bound")
        if tag == "A" and not certifies(d, n, actual):
            raise ValueError("inclusive boundary")
        text = "Passes" if actual <= limit else "Fails"
        fig.text(
            x,
            141,
            f"{text} the {float(limit):.0%} test by direct count.",
            8.1,
            TEAL if actual <= limit else WINE,
            bold=True,
        )
    fig.text(
        14,
        159,
        "Only in B does an upper limit certify the decision. A large upper limit alone cannot prove failure.",
        7.5,
        NAVY,
        bold=True,
    )
    return fig.finish(
        "pid-rs   ·   V is variation of information. D sums the two mean informative unique parts. Divide nats by ln 4 for each limit."
    )


def spikes(runs):
    fig = Canvas(
        202,
        "SPIKE DELIVERY    /    WHICH ERRORS DOES A TOTAL CONCEAL?",
        "Errors for whole trains and activity bits count different events. At four threads and eight threads, "
        "predicting silence on every interval makes fewer equal-cost mistakes than passing the received bit.",
    )
    fig.text(
        14, 35, "What fraction of the original record is wrong?", 9.25, NAVY, bold=True
    )
    fig.text(
        14,
        48,
        "The scale is 0 to 100% in each column. Means use eight seeds. Both connection forms agree.",
        7.45,
    )
    specs = (
        (65, "Whole trains", "per channel"),
        (182, "Activity bits", "per channel and ms"),
        (303, "Missed activity", "per active bin"),
    )
    for x, label, desc in specs:
        fig.text(x, 65, label, 8.0, NAVY, bold=True)
        fig.text(x, 76, desc, 7.05, GREY)
    fig.text(14, 76, "Threads", 7.1, GREY, bold=True)
    for i, t in enumerate((1, 2, 4, 8)):
        records = []
        for seed in range(20261025, 20261033):
            r = runs[f"{seed}-{t}-each"]
            if r != runs[f"{seed}-{t}-list"]:
                raise ValueError("connection forms")
            n0, alarm, miss, hit = r["bins"]["cells"]
            records.append(
                (
                    1 - r["observed"][-1] / 1000,
                    (alarm + miss) / (n0 + alarm + miss + hit),
                    miss / (miss + hit),
                )
            )
        y = 91 + 18 * i
        fig.text(30, y, t, 8.4, NAVY, "middle", True)
        for j, ((x, _, _), values) in enumerate(
            zip(specs, zip(*records, strict=True), strict=True)
        ):
            v = fsum(values) / len(values)
            color = (NAVY, TEAL, WINE)[j]
            fig.box(x, y - 6, 68, 6, "#E6ECF2")
            if v:
                fig.box(x, y - 6, 68 * v, 6, color)
            fig.text(x + 104, y, f"{v:.2%}", 7.8, color, "end", True)
    ranges = []
    for t in (2, 4, 8):
        v = [
            runs[f"{s}-{t}-each"]["bins"]["miss_rate"]
            for s in range(20261025, 20261033)
        ]
        ranges.append(f"{t} threads   {min(v):.2%} to {max(v):.2%}")
    fig.text(
        14,
        162,
        "Range of missed activity over eight seeds where delivery errors occurred",
        7.55,
        NAVY,
        bold=True,
    )
    fig.text(14, 175, "       ".join(ranges), 7.4)
    return fig.finish(
        "pid-rs   ·   NEST and MUSIC. Compare a received train or one millisecond bit with the same channel in the same run."
    )


def figures():
    labels = runpy.run_path(str(HERE / "labels.py"))
    data = labels["record"]()
    return {"matching": matching(), "spike-agreement": spikes(results(DATA)),
            "renaming": labels["rename"](data["examples"]), "robot-labels": labels["robot"](data)}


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
