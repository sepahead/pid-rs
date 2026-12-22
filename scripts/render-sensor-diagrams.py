#!/usr/bin/env python3
"""Reproduce the three sensor diagrams. Read from the repository, write to a fresh directory.

The source SVGs contain group filters. Exporting them in a single pass
rasterizes their words and creates transparency masks. Render the paper,
shadows and textures on their own first. Keep text and arrows in the
foreground so that words remain searchable. Do not copy any text into
the background. This command never installs, accepts or repins a PDF.
"""
from __future__ import annotations

import argparse
import base64
import copy
import os
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "audit/formal/latex/figures/pid-sensor-placement-and-galadriel-guide"
SVG = "{http://www.w3.org/2000/svg}"
LINK = "{http://www.w3.org/1999/xlink}"
ET.register_namespace("", SVG[1:-1])
ET.register_namespace("xlink", LINK[1:-1])
EPOCH = "1788324182"  # Fixed file timestamps only.
# Source stem, number of shadow groups, number of white frames and number of labels.
INVENTORY = {
    "current-versus-proposed": (2, 8, 30),
    "measurement-to-estimand": (2, 6, 37),
    "placement-evidence-funnel": (1, 4, 43),
}


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def convert(tree: ET.Element, fmt: str, *options: str) -> bytes:
    result = subprocess.run(
        ["rsvg-convert", "--format=" + fmt, *options, "-"],
        input=ET.tostring(tree, encoding="utf-8"), capture_output=True,
        env={**os.environ, "SOURCE_DATE_EPOCH": EPOCH}, check=True, timeout=90,
    )
    require(bool(result.stdout) and not result.stderr, f"renderer diagnostics: {result.stderr!r}")
    return result.stdout


def background_item(node: ET.Element) -> bool:
    # Preserve the white cards and the placement illustration's internal
    # grid and curve as one layer. The dots and curve use partial opacity.
    return (node.tag == SVG + "rect" and
            (node.get("fill") in {"#FFFFFF", "url(#dots)"} or node.get("y") == "318")
            or node.get("stroke") == "#B7CACC" or node.get("opacity") is not None)


def render(stem: str, output: Path) -> None:
    tree = ET.fromstring((ASSETS / (stem + ".svg")).read_bytes())
    underlay = copy.deepcopy(tree)
    groups = cards = 0
    before = [ET.tostring(item) for item in tree.iter(SVG + "text")]
    canvas = None
    for node, lower in zip(list(tree), list(underlay), strict=True):
        if node.tag == SVG + "defs":
            continue
        if node.tag == SVG + "rect" and node.get("fill") == "#F7F3E9":
            require(canvas is None and all(tree.get(k) == node.get(k) for k in ("width", "height")),
                    "expected one page-sized background")
            canvas = node
        elif (stem == "current-versus-proposed" and node.tag == SVG + "rect"
              and node.get("y") in ("211", "755")):
            # The two frames and their crosshatching must be behind the shadows.
            tree.remove(node)
        elif node.tag == SVG + "g" and node.get("filter") == "url(#shadow)":
            groups += 1
            del node.attrib["filter"]
            for item, backing in zip(list(node), list(lower), strict=True):
                if background_item(item):
                    cards += int(item.tag == SVG + "rect" and item.get("fill") == "#FFFFFF")
                    node.remove(item)
                else:
                    lower.remove(backing)
        else:
            underlay.remove(lower)
    require(canvas is not None and (groups, cards, len(before)) == INVENTORY[stem],
            f"unexpected source inventory for {stem}: {groups}, {cards}, {len(before)}")
    require(not list(underlay.iter(SVG + "text")), "text in the background layer")
    require([ET.tostring(item) for item in tree.iter(SVG + "text")] == before, "text changed")
    png = convert(underlay, "png", "--zoom=3")
    require(png.startswith(b"\x89PNG\r\n\x1a\n"), "missing background")
    canvas.tag = SVG + "image"
    del canvas.attrib["fill"]
    canvas.set(LINK + "href", "data:image/png;base64," + base64.b64encode(png).decode("ascii"))
    result = convert(tree, "pdf")
    require(result.startswith(b"%PDF-") and b"/SMask" not in result, "unexpected output mask")
    dest = output / (stem + ".pdf")
    with dest.open("xb") as stream:
        stream.write(result)
    print(f"{stem}: {len(before)} source labels. {len(result)} output bytes.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(mode=0o700)
    for stem in INVENTORY:
        render(stem, args.output)


if __name__ == "__main__":
    main()
