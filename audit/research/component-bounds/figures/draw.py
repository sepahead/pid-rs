"""Plot certified signs and precision from the six checked methods."""
import runpy
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "results.json"
PLOT = runpy.run_path(str(HERE.parents[1] / "symmetric-response/figures/draw.py"))
Canvas, NAVY, TEAL, GREY = (PLOT[k] for k in ("Canvas", "NAVY", "TEAL", "GREY"))
PIN = "c860b64168d0f66ee854432ddbcdfd464fef326c82afd1e2b49fe2b49e501772"
ROWS = (
    ("second", "Second order"),
    ("convex", "One moment"),
    ("moment", "Two moments"),
    ("mixture", "Mixture"),
    ("log2terms", "Ratio and two terms"),
    ("log5terms", "Ratio and five terms"),
)


def totals(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("component comparison revision")
    d = json.loads(raw)["office"]
    rows = d["cases"]
    ids = {(law, node) for law, node, _, _ in rows}
    keys = d["sign_order"]
    if len(ids) != 252 or len(rows) != len(ids) or len({law for law, _ in ids}) != 14:
        raise ValueError("table and atom roster")
    if len(set(keys)) != len(keys) or len(keys) != 8 or any(len(r[-1]) != len(keys) for r in rows):
        raise ValueError("sign columns")
    expected = Counter(r[2] for r in rows)
    if expected != {"+": 89, "-": 15, "0": 148} or {**expected, "?": 0} != d["exact"]:
        raise ValueError("true signs")
    n = expected["+"] + expected["-"]
    by_width = dict(d["average"])
    totals_all = by_width.pop("all")
    if any(totals_all[k] != sum(t[k] for t in by_width.values()) for k in totals_all):
        raise ValueError("combined width counts")
    if set(by_width) != {"1", "2", "3"} or sum(t["checked"] for t in by_width.values()) != 2 * len(rows):
        raise ValueError("mean roster")
    m = sum(t["positive"] for t in by_width.values())
    if m != 184:
        raise ValueError("number of positive means")
    result = []
    for key, name in ROWS:
        j = keys.index(key)
        marks = Counter(s[j] for _, _, _, s in rows)
        if any(s[j] not in (truth, "?") for _, _, truth, s in rows):
            raise ValueError("wrong conclusion")
        if marks["0"] != expected["0"] or {v: marks[v] for v in "+-0?"} != d["signed"][key]:
            raise ValueError("sign totals")
        count = sum(t[key + "_ppm"] for t in by_width.values())
        if any(not 0 <= t[key + "_ppm"] <= t[key + "_pct"] <= t["positive"] for t in by_width.values()):
            raise ValueError("precision totals")
        result.append((name, marks["+"] + marks["-"], count))
    return n, m, expected["0"], result


def comparison(path):
    n, m, zeros, measures = totals(path)
    fig = Canvas(
        201,
        "OFFICE AND ROOM DATA    /    SIGN AND PRECISION",
        f"Six ways to check {n} nonzero signed averages and {m} positive component means. "
        "Two series terms settle every sign. Five also give the requested precision on every positive mean.",
    )
    fig.text(14, 36, "A settled sign can still leave a wide range of values.", 11.6, NAVY, bold=True)
    fig.text(14, 50, "The same tables enter both comparisons. Each bar starts at zero and ends at the count shown.", 8)
    fig.text(14, 69, "Calculation", 8.2, NAVY, bold=True)
    fig.text(119, 69, "Nonzero signed averages", 8.2, NAVY, bold=True)
    fig.text(276, 69, "Positive component means", 8.2, TEAL, bold=True)
    fig.text(119, 80, f"Sign proved, out of {n}", 7.6, GREY)
    fig.text(276, 80, f"Within 4 parts per million, out of {m}", 7.6, GREY)
    for i, (name, correct, precise) in enumerate(measures):
        y = 95 + i * 13.3
        fig.text(14, y, name, 8.1)
        for x, v, total, color in [(119, correct, n, NAVY), (276, precise, m, TEAL)]:
            fig.box(x, y-6, 114, 6, "#E4EAEB")
            if v:
                fig.box(x, y-6, 114*v/total, 6, color)
            fig.text(x+136, y, str(v), 8.2, color, "end", True)
    fig.text(14, 178, f"All six certify {zeros} more signed averages as zero. Precision excludes {2*(n+zeros)-m} zero component means.", 7.8, NAVY, bold=True)
    return fig.finish(
        "pid-rs   ·   UCI 357 and 864. Fourteen overlapping tables. Bounds on exact arithmetic, with no sampling guarantee."
    )


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    target = HERE / "component-precision.svg"
    value = comparison(DATA).encode()
    if args.write:
        target.write_bytes(value)
    if target.read_bytes() != value:
        raise ValueError("component-precision.svg does not match the record")
    print("component-precision", sha256(value).hexdigest())
