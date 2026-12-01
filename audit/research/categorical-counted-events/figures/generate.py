"""Draw exact source and joint event counts for the specified three-row table."""
import argparse
from html import escape
import os
from pathlib import Path
import subprocess

LAPIS = "#1F3F60"
TEAL = "#1F6968"
INK = "#2C3E50"
MINERAL = "#D2E0E2"
IVORY = "#F7F3E9"
ROWS = (((0, 0, 0, 0), 2), ((0, 0, 0, 1), 5), ((0, 1, 0, 0), 7))
QUERY = (0, 0, 0, 0)

def counts(branches):
    total = source = target = both = 0
    for key, count in ROWS:
        matches_source = any(all(key[j] == QUERY[j] for j in mask) for mask in branches)
        matches_target = key[3] == QUERY[3]
        total += count
        source += count * matches_source
        target += count * matches_target
        both += count * (matches_source and matches_target)
    return total, source, target, both

def diagram():
    intersection = counts(((0, 1),))
    union = counts(((0,), (1,)))
    if intersection != (14, 7, 9, 2) or union != (14, 14, 9, 9):
        raise ValueError("figure data disagree with the specified counted events")
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="427" viewBox="0 0 900 427" role="img" aria-labelledby="title desc">',
        '<title id="title">Changing the source rule changes two exact counts</title>',
        '<desc id="desc">For query (0,0,0,0) the occupied keys (0,0,0,0), (0,0,0,1) and (0,1,0,0) represent respectively two, five and seven observations. Compare a single branch requiring sources one and two to a rule allowing either source. Both rules have total fourteen and target count nine. The one-branch source and joint counts are seven and two. For either source the counts are fourteen and nine. Bar lengths give observations and the values at the ends also give the exact counts.</desc>',
        '<rect x="0" y="0" width="900" height="427" fill="#FFFFFF"/>',
    ]
    def text(x, y, value, size=17, color=INK, weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Atkinson Hyperlegible,DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(str(value))}</text>')
    def rect(x, y, width, height, fill, stroke="none"):
        svg.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{fill}" stroke="{stroke}"/>')
    def line(x1, y1, x2, y2, color=MINERAL):
        svg.append(f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{color}" stroke-width="1"/>')
    text(25, 34, "Three occupied rows represent fourteen observations", 25, LAPIS, 700)
    text(25, 61, "The query is (0, 0, 0, 0). The first three positions are sources. The last is the target.")
    for (key, count), x in zip(ROWS, (26, 314, 602)):
        rect(x, 77, 270, 45, IVORY, MINERAL)
        text(x + 13, 106, f"{key}   ×   {count}", 20, INK, 700)
    text(25, 156, "Count each matching observation once", 23, LAPIS, 700)
    text(25, 181, "Dark bars count source matches. Outlined bars count source and target matches.", 17)
    start, step = 281, 38
    for n in (0, 2, 4, 6, 8, 10, 12, 14):
        x = start + step * n
        line(x, 201, x, 344)
        text(x, 365, n, 15, INK, 400, "middle")
    for top, label, values in [(206, "Source 1 AND source 2", intersection), (281, "Source 1 OR source 2", union)]:
        text(26, top + 26, label, 18, TEAL, 700)
        for y, value, fill, outline in ((top, values[1], LAPIS, LAPIS), (top + 28, values[3], IVORY, LAPIS)):
            rect(start, y, step * value, 22, fill, outline)
            text(start + step * value + 9, y + 17, value, 17, INK, 700)
    text(553, 390, "Number of observations", 17, INK, 400, "middle")
    text(25, 416, "The total count is 14 and the target count is 9 under both source rules.", 16)
    return ("\n".join([*svg, "</svg>"]) + "\n").encode()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    output = parser.parse_args().output_dir
    output.mkdir(parents=True, exist_ok=True)
    svg = output / "counted-event-example.svg"
    svg.write_bytes(diagram())
    env = {**os.environ, "SOURCE_DATE_EPOCH": "1795651200", "TZ": "UTC", "LC_ALL": "C"}
    subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(output / "counted-event-example.pdf"), str(svg)], check=True, env=env)

if __name__ == "__main__":
    main()
