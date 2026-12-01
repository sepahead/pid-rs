"""Render the inspected UCI group means and the two constructed retained-source cases."""
import argparse
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
import json
import os
import subprocess


HERE = Path(__file__).resolve().parent
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
LAPIS, TEAL, INK = "#1F3F60", "#1F6968", "#2C3E50"
BRONZE, RULE, IVORY = "#916400", "#D2E0E2", "#F7F3E9"
EXPECTED = {"RESULT.json": "b49fa056256d24df2dcc2b37bdc348761af1539b76ab0776caa19633a9e4183d",
            "DETAILS.json": "4d93ab732b42956706e6bd57a15d4de710bb4124754e0912d45c20e9a8b7268a"}


def original(name, source):
    raw = (source / name).read_bytes()
    if sha256(raw).hexdigest() != EXPECTED[name]:
        raise ValueError("The selected count result differs at " + name)
    return json.loads(raw)


def el(parent, tag, **attrs):
    return ET.SubElement(parent, "{" + NS + "}" + tag, {
        k.replace("_", "-"): str(v) for k, v in attrs.items()
    })


def text(root, x, y, content, *, size=16, color=INK, weight="normal", align="start"):
    node = el(root, "text", x=x, y=y, fill=color, text_anchor=align, font_size=size,
              font_family="Liberation Sans, Arial, sans-serif", font_weight=weight)
    node.text = content


def rule(root, x1, y1, x2, y2, *, color=RULE, width=1):
    el(root, "line", x1=x1, y1=y1, x2=x2, y2=y2, stroke=color, stroke_width=width)


def midpoint(bounds):
    lo, hi = bounds
    if not (type(lo) is int and type(hi) is int and 0 <= hi - lo <= 1):
        raise ValueError("Unusable scientific grid interval")
    return Decimal(lo + hi) / Decimal(2 * 10**12)


def end_label(bounds, side):
    midpoint(bounds)
    low, high = bounds
    step = 10**7
    units = low // step if side == "lower" else -((-high) // step)
    return f"{Decimal(units) / 10**5:.5f}"


def chart(source):
    reported = original("RESULT.json", source)["cases"]
    details = original("DETAILS.json", source)["cases"]
    first, second = reported["uci_constant"], reported["uci_target"]
    measured = details["uci_constant"]
    if (first["atoms"] != second["atoms"] or
            set(measured["group_members"]["shared"]) != {"A+B", "X+A+B"} or
            first["D"] != first["L"] or second["lost"] != [0, 0]):
        raise ValueError("The stated group, completion or zero-loss premise differs")
    root = ET.Element("{" + NS + "}svg", {"width": "960", "height": "332", "viewBox": "0 0 960 332",
                                        "role": "img", "aria-labelledby": "title desc"})
    el(root, "title", id="title").text = "Two motion sensors and one unknown retained source"
    el(root, "desc", id="desc").text = (
        "Left, at least one signed atom drops by at least 0.05363 nats in the shared group, "
        "0.01806 in first only, 0.01973 in second only and 0.00546 in joint only. "
        "Right, total movement is approximately 0.24800 nats for a constant third source and "
        "approximately 1.13327 for a copy of the target on the same 10,129 observations. "
        "For any one retained source total movement is at most 1.71176 nats."
    )
    el(root, "rect", x=0, y=0, width=960, height=332, fill="white")
    rule(root, 465, 15, 465, 300)
    text(root, 16, 30, "(a) A decrease forced in each group", size=21, color=LAPIS, weight="bold")
    text(root, 16, 56, "The largest drop is at least the group mean.", size=16)
    text(root, 16, 86, "Motion group", size=15, weight="bold")
    text(root, 191, 86, "Nodes", size=15, weight="bold", align="end")
    text(root, 408, 86, "Drop at least (nats)", size=15, weight="bold", align="end")
    rule(root, 16, 94, 438, 94)
    rows = [("shared", "Shared"), ("unique_first", "First only"),
            ("unique_second", "Second only"), ("synergy", "Joint only")]
    for i, (key, title) in enumerate(rows):
        y = 121 + 41*i
        mean = midpoint(measured["group_mean_change"][key])
        text(root, 16, y + 4, title, size=17)
        text(root, 181, y + 4, str(first["group_sizes"][key]), align="end")
        end = 213 + float(mean) * 2070
        rule(root, 213, y, end, y, color=TEAL, width=4)
        el(root, "circle", cx=f"{end:.4f}", cy=y, r=4.4, fill=TEAL)
        text(root, 433, y + 4, end_label(measured["group_mean_change"][key], "lower"), size=17, color=LAPIS, align="end")
    text(root, 16, 281, "The two shared rules are A or B, and X or A or B.", size=15)
    text(root, 488, 30, "(b) Two completions of the same table", size=21, color=LAPIS, weight="bold")
    text(root, 488, 56, "Total absolute change of the 18 signed atoms (nats).", size=16)
    base, edge = 619, 893
    def loc(value):
        return base + float(value)/1.8*(edge-base)
    for y, name, scope, row, mark in (
            (122, "X constant", "attained minimum", first["D"], "circle"),
            (179, "X copies T", "constructed value", second["D"], "square"),
            (236, "Any single X", "at most", first["upper"], "diamond")):
        value = midpoint(row)
        x = loc(value)
        text(root, 488, y - 6, name, size=17, weight="bold")
        text(root, 488, y + 13, scope, size=14)
        rule(root, base, y, x, y, color=BRONZE if mark=="diamond" else LAPIS, width=3)
        if mark=="circle":
            el(root, "circle", cx=x, cy=y, r=5, fill=LAPIS)
        elif mark=="square":
            el(root, "rect", x=x-5, y=y-5, width=10, height=10, fill="white", stroke=LAPIS, stroke_width=2)
        else:
            el(root, "path", d=f"M{x},{y-6} l6,6 -6,6 -6,-6 z", fill=IVORY, stroke=BRONZE, stroke_width=2)
        label = end_label(row, "upper") if mark == "diamond" else f"≈{value:.5f}"
        text(root, 947, y+4, label, size=16, align="end")
    for value in (0, 0.5, 1, 1.5):
        x = loc(value)
        rule(root, x, 260, x, 266, color=INK)
        text(root, x, 283, str(value), align="middle", size=14)
    rule(root, base, 260, edge, 260, color=INK)
    rule(root, 16, 298, 941, 298)
    text(root, 16, 320, "The four drop limits round down. The ceiling rounds up. The two attained values are approximate.", size=15)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outdir", type=Path)
    parser.add_argument("--source", type=Path, default=HERE)
    args = parser.parse_args()
    svg = chart(args.source)
    args.outdir.mkdir(parents=True, exist_ok=True)
    name = args.outdir / "motion-groups.svg"
    name.write_bytes(svg)
    subprocess.run(["rsvg-convert", "--format=pdf", "--output", str(name.with_suffix(".pdf")), str(name)],
                   check=True, env=dict(os.environ, SOURCE_DATE_EPOCH="1795737600", TZ="UTC"))
