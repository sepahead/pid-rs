"""Draw the two selected three-observation examples from their complete, independently read products."""
import argparse
from fractions import Fraction
import hashlib
from html import escape
import json
import math
import os
from pathlib import Path
import subprocess
import sys

STUDY = Path(__file__).resolve().parents[1]
PANEL = "ed77061160bf1c33825aad4d8307b9b7579cb9f8b151e82de00ff97d5d11d5f3"


def draw(panel):
    examples = [panel["uneven"], panel["revealing"]]
    first_records = examples[0]["source_1_and_2"]
    second_records = examples[1]["source_1_and_2"]
    result = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 342" width="940" height="342" role="img" aria-labelledby="title description">',
        '<title id="title">The same source counts give two different signed results</title>',
        '<desc id="description">Three observations with unchanged source values are assigned either a constant target or a target that the second source reveals. Matching sources one and two gives signed cumulative products one and twenty-seven fourths.</desc>',
        '<rect width="940" height="342" fill="#ffffff"/>',
    ]
    def text(x, y, words, size=21, color="#2c3e50", weight=400, align="start"):
        result.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="DejaVu Sans" '
                      f'font-size="{size}" font-weight="{weight}" fill="{color}">{escape(str(words))}</text>')
    def line(x1,y1,x2,y2,color="#d2e0e2",width=1.5):
        result.append(f'<path d="M {x1} {y1} L {x2} {y2}" fill="none" stroke="{color}" stroke-width="{width}"/>')
    text(16,33,"Three observations, two target assignments",30,"#1f3f60",700)
    text(16,63,"Matching rule: sources 1 and 2 both match their values in the observation.",20)
    line(16,79,924,79,"#1f6968",2)
    text(16,111,"Observed values and counts",23,"#1f6968",700)
    text(464,111,"Product over all three observations",23,"#1f6968",700)
    for x,word in ((16,"Sources"),(156,"Count"),(252,"Target A"),(352,"Target B")):
        text(x,146,word,19,"#1f3f60",600)
    for i,(one,two) in enumerate(zip(first_records,second_records,strict=True)):
        y=180+36*i
        text(16,y," ".join(one["key"][:3]),23)
        text(185,y,one["count"],23,align="middle")
        text(288,y,one["key"][3],23,align="middle")
        text(386,y,two["key"][3],23,align="middle")
    line(440,100,440,236)
    text(472,146,"Component",19,"#1f3f60",600)
    text(786,146,"A",19,"#1f3f60",600,"middle")
    text(881,146,"B",19,"#1f3f60",600,"middle")
    for j,(index,label) in enumerate(((2,"Informative"),(20,"Misinformative"),(38,"Signed quotient"))):
        y=177+28*j
        text(472,y,label,21)
        for x,ex in zip((786,881),examples):
            text(x,y,ex["products"][index],21,"#1f3f60",600,"middle")
    line(16,252,924,252,"#1f6968",2)
    text(16,284,"Mean signed information",22,"#1f3f60",700)
    text(16,315,"Take the natural logarithm of the signed product and divide by 3.",18)
    values=[math.log(Fraction(ex["products"][38]))/ex["N"] for ex in examples]
    text(665,287,"A",19,"#1f6968",700)
    text(688,287,f"{values[0]:.0f} nats",21)
    text(776,287,"B",19,"#1f6968",700)
    text(799,287,f"{values[1]:.4f} nats",21)
    result.append("</svg>")
    return ("\n".join(result)+"\n").encode()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study",type=Path,default=STUDY)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    study=args.study.resolve()
    flags=["-I","-S","-B"]+(["-O"] if sys.flags.optimize else [])
    data=subprocess.check_output([sys.executable,*flags,str(study/"examples/check.py")])
    if hashlib.sha256(data).hexdigest()!=PANEL or data!=(study/"examples/checked.json").read_bytes():
        raise ValueError("the 432 checked, source-labeled products have changed")
    args.output.mkdir(parents=True,exist_ok=True)
    svg=args.output/"count-products.svg"
    svg.write_bytes(draw(json.loads(data)))
    env={**os.environ,"SOURCE_DATE_EPOCH":"1795651200","TZ":"UTC","LC_ALL":"C"}
    subprocess.run(["rsvg-convert","-f","pdf","-o",str(args.output/"count-products.pdf"),str(svg)],
                   env=env,check=True)


if __name__=="__main__":
    main()
