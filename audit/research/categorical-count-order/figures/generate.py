"""Draw the nine occupied rows and independently compute three exact event counts."""
import argparse
from hashlib import sha256
import json
import os
from html import escape
from pathlib import Path
import subprocess

STUDY = Path(__file__).resolve().parents[1]
INK = "#2C3E50"
LAPIS = "#1F3F60"
TURQUOISE = "#1F6968"
MINERAL = "#D2E0E2"
IVORY = "#F7F3E9"


def diagram():
    word = (STUDY / "finite/words/combined.json").read_bytes()
    if sha256(word).hexdigest() != "56078de1c0d8a693c2e109e4df342e2110f235e361078d513edba8a393144849":
        raise ValueError("the chart requires its selected count file")
    table = json.loads(word)
    groups = {label: [] for label in ("1", "2", "3")}
    for row in table["rows"]:
        target, = row["target_state"]
        a, b, c = row["source_states"]
        if not (len(a) == len(b) == len(c) == 1 and row["count"] == "1"):
            raise ValueError("the illustrated data require one observation per binary key")
        groups[target].append((a[0], b[0], c[0]))
    if any(len(rows) != 3 or ("0", "0", "0") not in rows for rows in groups.values()):
        raise ValueError("the complete nine-row table must include its three query keys")
    rules = [("Source 1 AND source 2", (0, 1)), ("Source 1", (0,))]
    counts = [[sum(all(key[k] == "0" for k in indices) for key in rows)
               for rows in groups.values()] for _, indices in rules]
    if counts != [[2, 1, 1], [3, 1, 2]]:
        raise ValueError("the source rules do not give the two promised count triples")
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="493" viewBox="0 0 900 493" role="img" aria-labelledby="title desc">',
        '<title id="title">One nine-row file, three target queries and an event inclusion</title>',
        '<desc id="desc">Three binary sources are compared with the same source query, zero zero zero. The three target labels each occur with three source rows of weight one. Numbers in a circle mark matching source positions. Requiring both sources one and two gives target-specific counts two, one, one. Requiring source one gives three, one, two. Every component of the first count vector is at most its counterpart in the second. These three targets recover all 324 ordered comparisons of the 18 rules on the specified file.</desc>',
        '<rect width="900" height="493" fill="white"/>',
    ]
    def text(x, y, s, size=17, color=INK, bold=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-family="Atkinson Hyperlegible,DejaVu Sans,sans-serif" font-size="{size}" font-weight="{bold}" text-anchor="{anchor}" fill="{color}">{escape(str(s))}</text>')
    def box(x, y, w, h, fill, stroke):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{stroke}"/>')
    text(24, 34, "Match the same source query at three target values", 26, LAPIS, 700)
    text(24, 64, "Each source query is 000. Each displayed row represents one observation.")
    for idx, (target, rows) in enumerate(groups.items()):
        x = 24 + idx * 289
        box(x, 82, 273, 178, "#FFFFFF", MINERAL)
        box(x, 82, 273, 36, IVORY, MINERAL)
        text(x+15, 107, f"Target {target}", 19, LAPIS, 700)
        text(x+16, 143, "Source row", 15, TURQUOISE, 700)
        text(x+127, 143, "Matches query at", 15, TURQUOISE, 700)
        rows = sorted(rows, key=lambda key: -key.count("0"))
        for n, key in enumerate(rows):
            y = 174 + n * 32
            text(x+18, y, " ".join(key), 21, INK)
            for j, value in enumerate(key):
                if value == "0":
                    cx = x+145+35*j
                    svg.append(f'<circle cx="{cx}" cy="{y-7}" r="11" fill="{LAPIS}"/>')
                    text(cx,y-2,j+1,14,"white",700,"middle")
    text(24, 298, "Count rows that satisfy each rule and target", 23, LAPIS, 700)
    origin = 420
    for j in range(3):
        text(origin+161*j, 331, f"Target {j+1}", 17, TURQUOISE, 700, "middle")
    for n, ((label, _), values) in enumerate(zip(rules, counts, strict=True)):
        y = 363 + 41*n
        text(28,y+7,label,19,INK,700)
        for j,val in enumerate(values):
            cx=origin+161*j
            box(cx-23,y-18,46,33,IVORY if n == 0 else "#FFFFFF",LAPIS)
            text(cx,y+6,val,20,INK,700,"middle")
    text(24, 450, "Both sources can match only where source 1 matches. The three inequalities are", 17)
    text(24, 477, "2 ≤ 3, 1 ≤ 1 and 1 ≤ 2. Reversing the comparison fails at targets 1 and 3.", 18, LAPIS, 700)
    return ("\n".join([*svg, "</svg>"]) + "\n").encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    folder = parser.parse_args().output_dir
    folder.mkdir(parents=True, exist_ok=True)
    svg = folder / "count-order-chains.svg"
    svg.write_bytes(diagram())
    env = {**os.environ, "SOURCE_DATE_EPOCH":"1795651200","LC_ALL":"C","TZ":"UTC"}
    subprocess.run(["rsvg-convert","-f","pdf","-o",str(folder/"count-order-chains.pdf"),str(svg)],env=env,check=True)


if __name__ == "__main__":
    main()
