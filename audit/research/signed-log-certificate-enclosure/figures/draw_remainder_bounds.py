"""Draw two rational enclosures for ln(2) - 2/3 on the same linear scale."""
import argparse
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree as ET

LAPIS = "#1F3F60"
TURQUOISE = "#1F6968"
INK = "#2C3E50"
GRID = "#D2E0E2"

def half_bounds(x, n):
    exponent = 2 * n + 1
    first = x**exponent / exponent
    return first, first / (1 - x*x)

def draw(output):
    x = Fraction(1, 3)
    first, upper = half_bounds(x, 1)
    next_term, next_upper = half_bounds(x, 2)
    wide = (2*first, 2*upper)
    narrow = (2*(first + next_term), 2*(first + next_upper))
    ratio = (wide[1] - wide[0]) / (narrow[1] - narrow[0])
    if ratio != 15 or not wide[0] < narrow[0] < narrow[1] < wide[1]:
        raise ValueError("unexpected exact interval widths")
    root = ET.Element("svg", {"xmlns":"http://www.w3.org/2000/svg", "width":"960", "height":"415",
                              "viewBox":"0 0 960 415", "role":"img", "aria-labelledby":"title desc"})
    ET.SubElement(root, "title", id="title").text = "Two bounds for the logarithm error"
    ET.SubElement(root, "desc", id="desc").text = (
        f"The error ln(2) minus 2/3 lies strictly inside both intervals. "
        f"The outer interval runs from {wide[0]} to {wide[1]}. "
        f"Using one more term gives {narrow[0]} to {narrow[1]}. "
        f"The inner width is the outer width divided by {ratio}. Both rows use the same linear scale."
    )
    ET.SubElement(root, "rect", x="0", y="0", width="960", height="415", fill="#FFFFFF")
    group = ET.SubElement(root, "g", {"font-family":"Source Sans Pro, sans-serif"})

    def label(px, py, value, size=20, color=INK, anchor="start", weight=400):
        ET.SubElement(group, "text", {"x":str(px), "y":str(py), "text-anchor":anchor,
                                     "font-size":str(size), "fill":color, "font-weight":str(weight)}).text = str(value)

    def line(x1, y1, x2, y2, color, width, dash=None):
        attrs = {"x1":str(x1), "y1":str(y1), "x2":str(x2), "y2":str(y2),
                 "stroke":color, "stroke-width":str(width)}
        if dash:
            attrs["stroke-dasharray"] = dash
        ET.SubElement(group, "line", attrs)

    def position(value):
        return round(float(150 + 650*(value-wide[0])/(wide[1]-wide[0])), 3)

    label(30, 40, "Two bounds for the same logarithm error", 29, LAPIS, weight=600)
    label(30, 72, "Full logarithm error = ln 2 minus 2/3. Both rows use the same scale.", 20)
    for value in (*wide, *narrow):
        px = position(value)
        line(px, 112, px, 310, GRID, 1.5)
    label(30, 111, "First bound", 21, LAPIS, weight=600)
    label(30, 212, "One more term", 21, TURQUOISE, weight=600)
    for (low,high), y, color, dash in ((wide,158,LAPIS,None),(narrow,255,TURQUOISE,"7,4")):
        left, right = position(low), position(high)
        line(left,y,right,y,color,6,dash)
        for end in (left,right):
            line(end,y-10,end,y+10,color,4)
        label(left-7, y-17, low, 22, color, "end", 600)
        label(right+7, y-17, high, 22, color, "start", 600)
    line(99,310,856,310,INK,1.5)
    for value in (Fraction(25,1000),Fraction(26,1000),Fraction(27,1000)):
        px = position(value)
        line(px,305,px,316,INK,2)
        label(px,343,format(float(value),".3f"),19,anchor="middle")
    label(30,373,f"One more term reduces the width from {wide[1]-wide[0]} to {narrow[1]-narrow[0]}.",20,INK)
    label(30,402,"Series from NIST DLMF 4.6.4. Project calculation for the count verifier, before rounding.",17,INK)
    ET.indent(root)
    with output.open("wb") as file:
        ET.ElementTree(root).write(file, encoding="utf-8", xml_declaration=True)
        file.write(b"\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    draw(parser.parse_args().output)
