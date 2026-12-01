"""Draw exact changes in the 18-rule comparison from the verified finite result."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from html import escape
from pathlib import Path
import argparse
import json
import os
import subprocess
import shutil
from tempfile import TemporaryDirectory

STUDY = Path(__file__).resolve().parents[1]

def load_steps():
    result = (STUDY / "profiles.json").read_bytes()
    source = (STUDY / "nine-rows.json").read_bytes()
    if sha256(result).hexdigest() != "c99e0f6827bceede1c6114c14818aebc7333427b08a65a7fe048384ba3ac1045":
        raise ValueError("the drawing requires the complete selected result")
    rows = json.loads(result)
    if sha256(source).hexdigest() != rows["subject_sha256"]:
        raise ValueError("the drawing uses a different input table")
    thresholds = Counter(Fraction(value) for value in rows["fails_from"].values())
    steps = [(Fraction(0), 0)]
    for q, count in sorted(thresholds.items()):
        steps.append((q, steps[-1][1] + count))
    return steps

def make_svg():
    steps = load_steps()
    x = lambda p: 90 + 565 * float(p)
    y = lambda n: 291 - 3.15 * n
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="425" viewBox="0 0 760 425" role="img" aria-labelledby="title desc">',
           '<title id="title">False source-rule inclusions after target replacement</title>',
           '<desc id="desc">The number of false inclusions is zero below three fifths, six from three fifths, twenty-four from three quarters, and sixty at one. Filled dots mark included endpoints. Open circles mark excluded endpoints.</desc>',
           '<rect width="760" height="425" fill="#FFF"/>']
    def text(px,py,s,size=17,weight=400,anchor="start",color="#2C3E50"):
        svg.append(f'<text x="{px:g}" y="{py:g}" font-family="Source Sans Pro, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{escape(str(s))}</text>')
    def line(ax,ay,bx,by,color,width=1,dash=""):
        svg.append(f'<line x1="{ax:g}" y1="{ay:g}" x2="{bx:g}" y2="{by:g}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash or "none"}"/>')
    def mark(px,py,closed):
        svg.append(f'<circle cx="{px:g}" cy="{py:g}" r="5.5" fill="{"#1F3F60" if closed else "#FFF"}" stroke="#1F3F60" stroke-width="2.4"/>')
    text(22,34,"How many false inclusions does the count test accept?",23,700,color="#1F3F60")
    text(22,64,"All 129 genuine inclusions hold throughout. The plot counts errors among the other 195 pairs.",16)
    for v in (0,6,24,60):
        line(x(0),y(v),x(1),y(v),"#D2E0E2")
        text(70,y(v)+5,v,16,600,"end")
    for p,v in steps:
        line(x(p),y(0)+6,x(p),y(60),"#D2E0E2",1,"3 4")
        text(x(p),325,str(p),17,600,"middle")
    for (left,a),(right,b) in zip(steps,steps[1:]):
        line(x(left),y(a),x(right),y(a),"#1F6968",3)
        line(x(right),y(a),x(right),y(b),"#916400",1.5,"4 4")
        mark(x(left),y(a),True)
        mark(x(right),y(a),False)
    mark(x(steps[-1][0]),y(steps[-1][1]),True)
    text(371,357,"Probability of replacing each target by an independent draw",17,600,"middle")
    mark(53,391,True);text(69,397,"value at the endpoint",15)
    mark(306,391,False);text(322,397,"value just below the endpoint",15)
    return ("\n".join([*svg,"</svg>"])+"\n").encode()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir",type=Path,required=True)
    parser.add_argument("--assets-root", type=Path, default=STUDY.parents[2],
                        help="repository with the publication fonts")
    args = parser.parse_args()
    out = args.output_dir
    out.mkdir(parents=True,exist_ok=True)
    image = out / "replacement-thresholds.svg"
    image.write_bytes(make_svg())
    environment = {**os.environ,"LC_ALL":"C","TZ":"UTC","SOURCE_DATE_EPOCH":"1795651200"}
    with TemporaryDirectory(prefix="categorical-replacement-fonts-") as temp:
        work = Path(temp)
        fonts = work / "fonts"
        fonts.mkdir()
        archive = args.assets_root / "audit/formal/latex/source-coupling-compression/fonts"
        for name in ("SourceSansPro-Regular.otf", "SourceSansPro-Semibold.otf"):
            shutil.copyfile(archive / name, fonts / name)
        config = work / "fonts.conf"
        config.write_text(
            '<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">'
            f'<fontconfig><dir>{escape(str(fonts))}</dir>'
            f'<cachedir>{escape(str(work / "cache"))}</cachedir></fontconfig>',
            encoding="utf-8",
        )
        environment.update(FONTCONFIG_FILE=str(config), PANGOCAIRO_BACKEND="fc")
        subprocess.run(
            ["rsvg-convert", "-f", "pdf", "-o", str(out / "replacement-thresholds.pdf"), str(image)],
            check=True, env=environment,
        )

if __name__ == "__main__":
    main()
