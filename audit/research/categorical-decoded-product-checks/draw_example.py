"""Draw the negative signed atom from the three original observations and the named reference output."""
from fractions import Fraction
from hashlib import sha256
from html import escape
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
WIRE_HASH = "3c3e8c1779c7f30f07dcd75fbc37aca39eb78de0f4d7fbba1d18335c3bdc5c61"

def figure():
    source = (ROOT / "original/field/words/old-negative.json").read_bytes()
    if sha256(source).hexdigest() != WIRE_HASH:
        raise ValueError("unexpected three-observation input")
    rows = json.loads(source)["rows"]
    observations = [tuple(int(v[0]) for v in row["source_states"] + [row["target_state"]]) for row in rows]
    if len(rows) != 3 or any(row["count"] != "1" for row in rows):
        raise ValueError("expected three distinct unit counts")
    n = len(rows)
    counts = []
    for ref in observations:
        match = [x[1] == ref[1] or x[2] == ref[2] for x in observations]
        target = [x[3] == ref[3] for x in observations]
        counts.append((sum(match), sum(target), sum(a and b for a, b in zip(match, target))))
    plus = math.prod(Fraction(n, u) for u, _, _ in counts)
    minus = math.prod(Fraction(t, v) for _, t, v in counts)
    ratio = plus / minus
    readback = json.loads((ROOT / "original/attempt/ordinary/accepted-old-negative.stdout").read_bytes())
    stored = {name: Fraction(int(a), int(b)) for name, a, b in readback["values"]}
    expected = [stored["atom." + channel + ".02+04"] for channel in ("informative", "misinformative", "net")]
    if expected != [plus, minus, ratio] or ratio >= 1:
        raise ValueError("wrong sign, label or product")
    lapis, teal, ink, rust, light = "#1F3F60", "#1F6968", "#2C3E50", "#743E37", "#D2E0E2"
    body = ['<svg xmlns="http://www.w3.org/2000/svg" width="640pt" height="323pt" viewBox="0 0 640 323" role="img" aria-labelledby="title desc">', '<title id="title">How three observations give a negative signed information contribution</title>', '<desc id="desc">Each observation is used as a reference. A match to source 2 or source 3 gives counts 2, 2 and 3. The ratio of the two products is nine sixteenths.</desc>', '<rect x="0" y="0" width="640" height="323" fill="#fff"/>']
    def text(x, y, value, size, color=ink, anchor="start", bold=False):
        body.append(f'<text x="{x}" y="{y}" font-family="Source Sans Pro, sans-serif" font-size="{size}" text-anchor="{anchor}" font-weight="{700 if bold else 400}" fill="{color}">{escape(str(value))}</text>')
    def line(y, color=light):
        body.append(f'<path d="M18 {y}H622" stroke="{color}" stroke-width="1"/>')
    text(18,24,"COUNTS IN A THREE-SOURCE FREQUENCY TABLE",11,teal,bold=True)
    text(18,52,"How a signed atom becomes negative",23,lapis,bold=True)
    text(18,73,"Count every observation that matches source 2 or source 3 of the reference. Count each match once.",13)
    line(87)
    centers = [51, 141, 224, 318, 409, 500, 581]
    for x, label in zip(centers,["Reference","Sources 1, 2, 3","Target","Source match","Same target","Both","Count"]):
        text(x,106,label,11.6,teal,"middle",True)
    for i, (vals, (u,t,v)) in enumerate(zip(observations,counts),1):
        y=109+i*21
        for x,val in zip(centers,[i,"(" + ", ".join(map(str,vals[:3])) + ")",vals[3],u,t,v,1]):
            text(x,y,val,14,ink,"middle")
    line(184)
    text(18,206,"Informative product",13.6,lapis,bold=True)
    text(280,206,"(3/2) × (3/2) × 1",14.2)
    text(621,206,plus,15,lapis,"end",True)
    text(18,229,"Misinformative product",13.6,lapis,bold=True)
    text(280,229,"2 × 2 × 1",14.2)
    text(621,229,minus,15,lapis,"end",True)
    body.append('<rect x="18" y="243" width="604" height="39" rx="3" fill="#F7F3E9"/>')
    text(29,267,f"Signed product  =  ({plus}) ÷ {minus}  =  {ratio}",16,rust,bold=True)
    text(612,267,f"ln({ratio}) / {n}  =  {math.log(ratio)/n:.5f} nats",15,rust,"end",True)
    text(18,301,"The only lower rule also permits a match to source 1. It always matches because source 1 is constant.",12.2)
    text(18,318,"Both products at that lower rule equal one. Dividing them out leaves the displayed atom products.",12.2)
    return "\n".join(body+["</svg>",""])

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 draw_example.py OUTPUT.svg")
    Path(sys.argv[1]).write_text(figure(), encoding="utf-8")
