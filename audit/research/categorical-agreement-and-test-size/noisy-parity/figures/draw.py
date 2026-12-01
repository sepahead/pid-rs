"""Draw the count comparison after checking the complete named observations and the 324 decisions."""

import argparse
from html import escape
import json
import os
from pathlib import Path
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
INK = "#2C3E50"
LAPIS = "#1F3F60"
TEAL = "#1F6968"
RULE = "#A1AEB9"


def panel(word, result):
    compare = runpy.run_path(str(STUDY/"audit.py"))["judge"]
    compare(word, result)
    profile = result["profiles"]
    first, second = profile["1"]["counts"], profile["2/13"]["counts"]
    raw = json.loads(word)
    flags = []
    for source in ("011", "100"):
        actual = {r["target_state"][0]:int(r["count"]) for r in raw["rows"]
                  if "".join(cell[0] for cell in r["source_states"]) == source}
        if set(actual) != {"0","1"} or sum(actual.values()) != 4:
            raise ValueError("displayed source triple must occur four times at two targets")
        flags.append((source, source[0] == "0", source[1] == "0" or (source[0],source[2]) == ("0","0")))
    if (first,second,flags) != ([8,8],[9,11],[("011",True,False),("100",False,True)]):
        raise ValueError("worked comparison")
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="318" viewBox="0 0 760 318" role="img" aria-labelledby="title desc">',
           '<title id="title">Smaller target counts can suggest a false implication</title>',
           '<desc id="desc">At reference 000, rule F requires source 1 to match. Rule G requires source 2, or both 1 and 3. Their target counts on 32 observations are 8 versus 9 for zero and 8 versus 11 for one. Source 011 satisfies only F. Source 100 satisfies only G. Neither rule implies the other.</desc>',
           '<rect width="760" height="318" rx="2" fill="#FFFFFF"/>']
    def text(x,y,label,size=15,fill=INK,weight="normal",align="start",family="DejaVu Sans"):
        svg.append(f'<text x="{x}" y="{y}" fill="{fill}" font-family="{family}" font-size="{size}" font-weight="{weight}" text-anchor="{align}">{escape(str(label))}</text>')
    def line(x1,y1,x2,y2,color=RULE,width=1):
        svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>')
    def rect(x,y,w,h,fill,stroke="none"):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
    text(16,29,"Source matches to 000",25,LAPIS,"bold",family="DejaVu Serif")
    text(17,54,"F   Match source 1.",16)
    text(17,77,"G   Match source 2, or match both sources 1 and 3.",16)
    line(16,91,742,91)
    text(17,118,"Counts by target",19,TEAL,"bold")
    text(463,118,"Two observed source triples",18,TEAL,"bold")
    text(17,143,"Target",14)
    text(112,143,"Rule",14)
    text(153,143,"Number of observations",14)
    text(462,150,"Triple",14)
    text(594,150,"F",15,LAPIS,"bold","middle")
    text(698,150,"G",15,TEAL,"bold","middle")
    line(455,159,739,159)
    for tag,y,record in zip(("0","1"),(178,240),zip(first,second)):
        text(40,y+12,tag,19,LAPIS,"bold","middle")
        for name,iy,val,filled in (("F",y,record[0],True),("G",y+23,record[1],False)):
            text(123,iy+1,name,15,LAPIS if filled else TEAL,"bold","middle")
            rect(153,iy-10,val*19,10,LAPIS if filled else "#FFFFFF",LAPIS if filled else TEAL)
            text(153+val*19+9,iy+1,val,15,LAPIS if filled else TEAL,"bold")
    line(153,283,381,283,INK)
    for mark in (0,4,8,12):
        x=153+19*mark
        line(x,280,x,287,INK)
        text(x,304,mark,13,INK,align="middle")
    for (s,f,g),y in zip(flags,(187,245)):
        text(462,y,s,19,LAPIS,"bold",family="DejaVu Sans Mono")
        for ok,x in ((f,594),(g,698)):
            text(x,y,"yes" if ok else "no",17,INK,"bold" if ok else "normal","middle")
    line(455,205,739,205)
    line(455,264,739,264)
    text(461,295,"Each triple occurs four times.",14)
    return ("\n".join(svg)+"\n</svg>\n").encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="destination directory for the SVG and vector PDF")
    parser.add_argument("--word", type=Path, default=STUDY/"parity-counts.json")
    parser.add_argument("--result", type=Path, default=STUDY/"expected.json")
    args = parser.parse_args()
    svg = panel(args.word.read_bytes(), json.loads(args.result.read_bytes()))
    pdf = subprocess.run(["rsvg-convert","--format","pdf"], input=svg, capture_output=True,
                         env={**os.environ,"SOURCE_DATE_EPOCH":"1795651200","TZ":"UTC","LC_ALL":"C"},
                         check=True, timeout=30).stdout
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output/"counts-and-implications.svg").write_bytes(svg)
    (args.output/"counts-and-implications.pdf").write_bytes(pdf)


if __name__ == "__main__":
    main()
