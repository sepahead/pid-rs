"""Render the three specified full-support count distributions after verifying all 324 comparisons."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from html import escape
from pathlib import Path

HERE=Path(__file__).resolve().parent
STUDY=HERE.parent
WORD_SHA256=(
    "8e205fd267a43ec439b29604ac92c1acd73afaa25a8ad7ea63372063b037b5c1",
    "fa3e2cb3c3e560ef4a4013ac9c3119bbc52f6691cf4089f35a57525f34b5f61a",
    "25770fd4858373e7c5b52e7fcb1b027d3ebb4894510a7b18d37d516e367acfc2")
NATIVE_SHA256="017d3a64455a67a268e92c9f59f039f90af615bb3974ef070938f170aad0c0cd"
RESULT_SHA256="fbe9e7c69586c12a0e1c3d1338fca7328ae3bfc9532fd117b8fd96ae71c2247f"
LAPIS,TURQUOISE,INK,MINERAL,IVORY,BRONZE,POMEGRANATE=("#1F3F60","#1F6968","#2C3E50","#D2E0E2","#F7F3E9","#916400","#743E37")


def verify(path,expected,name):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise ValueError(f"Source identity differs for {name}.")


def values(tables,native,record):
    for i,h in enumerate(WORD_SHA256,1):
        verify(tables/f"chain-{i}.json",h,f"table {i}")
    verify(native,NATIVE_SHA256,"the 108 original counts")
    verify(record,RESULT_SHA256,"the full order calculation")
    cmd=[sys.executable,"-I","-S","-B"]+(["-O"] if sys.flags.optimize else [])
    p=subprocess.run(cmd+[str(STUDY/"reference/judge.py"),str(tables),str(native)],capture_output=True,timeout=35)
    if p.returncode or p.stderr or p.stdout!=record.read_bytes():
        raise ValueError("The full finite count and order result did not reproduce.")
    checked=json.loads(record.read_bytes())
    singles=[checked["registry"].index([j]) for j in (1,2,4)]
    counts=[[v["first-target-counts"][index] for index in singles] for v in checked["admitted"]]
    gone=[(0,2),(1,0),(2,1)]
    failures=[]
    for row,(a,b) in zip(checked["deletions"],gone,strict=True):
        if [singles[a],singles[b]] not in row["new-false-positions"]:
            raise ValueError("The displayed incorrect inclusion is absent from the full result.")
        failures.append(len(row["new-false-positions"]))
    if len(set(failures))!=1 or checked["true"]!=129 or checked["false"]!=195:
        raise ValueError("Changed overview quantities.")
    return counts,failures[0]


def draw(counts,lost):
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="456" viewBox="0 0 1000 456" role="img" aria-labelledby="title desc">',
         '<title id="title">Three independent count distributions at target zero</title>',
         '<desc id="desc">Each table contains 256 observations, with all 16 joint keys occupied. The fixed source query is 000. At target zero, the counts of matches on source one, two or three are 112,64,16 in table one, 16,112,64 in table two and 64,16,112 in table three. Omitting any one of the three tables gives fifteen false rule implications. For example, omitting table one falsely suggests that source one implies source three.</desc>',
         '<rect width="1000" height="456" fill="#fff"/>']
    def text(x,y,s,size=20,fill=INK,style=400,anchor='start'):
        out.append(f'<text x="{x}" y="{y}" font-family="Atkinson Hyperlegible,DejaVu Sans,sans-serif" font-size="{size}" font-weight="{style}" text-anchor="{anchor}" fill="{fill}">{escape(str(s))}</text>')
    def line(x1,y1,x2,y2,color,width=1,dashes=False):
        dash=' stroke-dasharray="3 7"' if dashes else ''
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{dash}/>')
    def marker(ix,x,y):
        if ix==0:out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{TURQUOISE}"/>')
        elif ix==1:out.append(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" fill="{BRONZE}"/>')
        else:out.append(f'<path d="M{x} {y-9} l9 16 h-18 z" fill="{POMEGRANATE}"/>')
    text(22,39,'Four independent variables in each table',32,LAPIS,700)
    text(23,76,'Each table has 256 observations. At query 000, count each source match at target zero.',22)
    for i,x in enumerate((45,191,337)):
        marker(i,x,116);text(x+16,123,f'Source {i+1}',20)
    x0,dx=150,3.45
    for tick in (0,32,64,96,128):
        x=x0+dx*tick
        line(x,156,x,341,MINERAL,1.5,True)
        text(x,369,tick,18,INK,400,'middle')
    text(646,120,'If this table is omitted',22,TURQUOISE,700)
    text(646,146,'One false implication between matches',17)
    line(621,101,621,342,MINERAL,2)
    pairs=((1,3),(2,1),(3,2))
    for j,row in enumerate(counts):
        y=185+70*j
        text(23,y+6,f'Table {j+1}',21,LAPIS,700)
        line(x0,y,x0+dx*128,y,MINERAL,1.5)
        for i,v in enumerate(row):
            x=x0+v*dx
            marker(i,x,y)
            text(x,y-14,v,19,INK,600,'middle')
        a,b=pairs[j]
        text(646,y+7,f'Match {a} implies match {b}',21,INK,500)
    text(371,400,'Count for the specified source at target zero',17,TURQUOISE,700,'middle')
    line(23,415,976,415,MINERAL,1.5)
    text(23,443,f'All 16 joint keys occur in each table. Each omission produces {lost} false inclusions among 324 comparisons.',18,LAPIS,500)
    out.append('</svg>')
    return ('\n'.join(out)+'\n').encode()


def main():
    par=argparse.ArgumentParser(description=__doc__)
    par.add_argument("--output",type=Path,required=True)
    par.add_argument("--tables",type=Path,default=STUDY/"tables")
    par.add_argument("--native",type=Path,default=STUDY/"observed/stock-108.txt")
    par.add_argument("--record",type=Path,default=STUDY/"observed/three-tables.json")
    args=par.parse_args()
    counts,lost=values(args.tables,args.native,args.record)
    content=draw(counts,lost)
    args.output.mkdir(parents=True,exist_ok=True)
    svg=args.output/"product-source-counts.svg"
    svg.write_bytes(content)
    env={**os.environ,"SOURCE_DATE_EPOCH":"1795651200","LC_ALL":"C","TZ":"UTC"}
    subprocess.run(["rsvg-convert","-f","pdf","-o",str(args.output/"product-source-counts.pdf"),str(svg)],check=True,env=env)


if __name__=="__main__":
    main()
