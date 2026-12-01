"""Draw exact-input, integer-label examples in SVG and vector PDF."""

import argparse
from fractions import Fraction
import hashlib
import importlib.util
import json
from math import isclose
import os
from pathlib import Path
import subprocess
from xml.etree import ElementTree as ET


HERE = Path(__file__).resolve().parent
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
INK = "#2C3E50"
LAPIS = "#1F3F60"
TEAL = "#1F6968"
BRONZE = "#916400"
MINERAL = "#D2E0E2"
POMEGRANATE = "#743E37"


def setup():
    spec = importlib.util.spec_from_file_location("independent_label_counts", HERE / "check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    raw = (HERE / "results.json").read_bytes()
    if raw != module.encoded(module.study()):
        raise ValueError("the stored scientific record differs from the count calculation")
    return module, json.loads(raw)


def element(parent, tag, **attrs):
    return ET.SubElement(parent, "{" + NS + "}" + tag,
                         {key.replace("_", "-"): str(val) for key, val in attrs.items()})


def label(parent, x, y, value, size=17, color=INK, align="start", bold=False):
    t = element(parent, "text", x=x, y=y, fill=color, text_anchor=align,
                font_size=size, font_family="Liberation Sans, Arial, sans-serif",
                font_weight="bold" if bold else "normal")
    t.text = value


def line(parent, x1, y1, x2, y2, color, width=1, **attrs):
    element(parent, "line", x1=x1, y1=y1, x2=x2, y2=y2, stroke=color,
            stroke_width=width, **attrs)


def circle(parent, x, y, color):
    element(parent, "circle", cx=x, cy=y, r=5, fill=color)


def diamond(parent, x, y, color):
    pts = f"{x},{y-6} {x+6},{y} {x},{y+6} {x-6},{y}"
    element(parent, "polygon", points=pts, fill="white", stroke=color, stroke_width=2.5)


def mid(row, bits):
    lo, hi = row["means"]["unique_r"]
    if not 0 <= hi - lo <= 4:
        raise ValueError("wide plotted mean enclosure")
    return float(Fraction(lo + hi, 2 << bits))


def draw():
    calc, data = setup()
    root = ET.Element("{" + NS + "}svg",
                      {"width": "820", "height": "425", "viewBox": "0 0 820 425",
                       "role": "img", "aria-labelledby": "title desc"})
    element(root, "title", id="title").text = "How does a finer independent label change the gap?"
    element(root, "desc", id="desc").text = (
        "Left: three uniform designs contain one, two and four labels and each uses two fixed "
        "source-target tables. A deterministic fair copy has the larger gap at all three sizes. "
        "Right: for the same fair copy and equally many labels at each comparison, splitting only "
        "the light half produces a nested sequence whose gap stays above half the logarithm of three halves. Separate equal-weight designs "
        "give a gap that approaches zero. Each marker is computed at an integer label count."
    )
    element(root, "rect", x=0, y=0, width=820, height=425, fill="#ffffff")
    label(root, 36, 31, "What changes when the label gains more values?", 24, LAPIS, bold=True)
    label(root, 36, 62, "A. Uniform labels, two source–target tables", 17, TEAL, bold=True)
    label(root, 430, 62, "B. Fair copy, two label distributions", 17, TEAL, bold=True)
    line(root, 403, 79, 403, 357, MINERAL)
    label(root, 36, 90, "Mean unique contribution of R (nats)", 15)
    label(root, 430, 90, "Mean unique contribution of R (nats)", 15)
    uniform = []
    nested = data["nested"]
    for observed in (1, 2, 4):
        pair = []
        for table in ([[1, 0], [0, 1]], [[9, 1], [1, 9]]):
            matches = [row for row in data["cases"]
                       if row["table"] == table and row["label_weights"] == [1] * observed]
            if len(matches) != 1:
                raise ValueError("uniform count table selection")
            pair.append(mid(matches[0], data["dyadic_bits"]))
        uniform.append(pair)
    for value in (0, .2, .4, .6):
        for x, end, ymax in ((66, 370, .8), (466, 784, .45)):
            if value > ymax:
                continue
            y = 265 - value * (198 if x == 66 else 350)
            line(root, x, y, end, y, MINERAL)
            label(root, x - 8, y + 5, f"{value:.1f}", 13, align="end")
    x_a = [101, 209, 319]
    for pos, (m, pair) in enumerate(zip((1, 2, 4), uniform)):
        x = x_a[pos]
        label(root, x, 289, str(m), 15, align="middle")
        for entry, color, marker, offset in ((pair[0], LAPIS, circle, -6),
                                               (pair[1], BRONZE, diamond, 6)):
            y = 265 - 198 * entry
            marker(root, x + offset, y, color)
            label(root, x + offset + 10, y + 5, f"{entry:.3f}", 14, color)
    label(root, 215, 314, "Number of equally likely labels", 15, align="middle")
    circle(root, 60, 343, LAPIS)
    label(root, 72, 348, "Fair copy", 15, LAPIS)
    diamond(root, 178, 343, BRONZE)
    label(root, 190, 348, "9:1 noisy copy", 15, BRONZE)
    x_b = [485, 551, 620, 689, 758]
    for k, entry in enumerate(nested):
        size = len(entry["label_weights"])
        heavy = mid(entry, data["dyadic_bits"])
        even = mid(calc.summarize([[1, 0], [0, 1]], [1] * size), data["dyadic_bits"])
        x = x_b[k]
        label(root, x, 289, str(size), 15, align="middle")
        diamond(root, x, 265 - 350 * even, TEAL)
        if isclose(heavy, even):
            element(root, "circle", cx=x, cy=265 - 350 * heavy, r=2.7, fill=POMEGRANATE)
        else:
            circle(root, x, 265 - 350 * heavy, POMEGRANATE)
    limit = Fraction(sum(calc.log_grid(Fraction(3, 2))), 4 * calc.GRID)
    ylimit = 265 - 350 * float(limit)
    line(root, 466, ylimit, 784, ylimit, POMEGRANATE, 1.2, stroke_dasharray="4 4")
    label(root, 775, ylimit + 19, "limit 0.2027", 13, POMEGRANATE, "end")
    label(root, 627, 314, "Number of occupied labels", 15, align="middle")
    circle(root, 456, 343, POMEGRANATE)
    label(root, 469, 348, "One half stays intact", 15, POMEGRANATE)
    diamond(root, 654, 343, TEAL)
    label(root, 666, 348, "Equal weights", 15, TEAL)
    line(root, 35, 367, 785, 367, MINERAL)
    label(root, 36, 391, "Each marker uses an integer number of occupied labels. The vertical scales differ.", 16)
    label(root, 36, 414, "At two labels the designs in panel B agree. The open diamond contains the filled dot.", 15)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outdir", type=Path)
    args = parser.parse_args()
    svg = draw()
    args.outdir.mkdir(parents=True, exist_ok=True)
    source = args.outdir / "label-gap.svg"
    vector = args.outdir / "label-gap.pdf"
    source.write_bytes(svg)
    env = dict(os.environ, SOURCE_DATE_EPOCH="1795737600", TZ="UTC", LC_ALL="C")
    subprocess.run(["rsvg-convert", "--format=pdf", "--output", str(vector), str(source)],
                   check=True, env=env)
    print(json.dumps({p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                      for p in (source, vector)}, sort_keys=True))


if __name__ == "__main__":
    main()
