"""Show the exact byte boundaries of the smallest positive input table."""
import argparse
from html import escape
import os
from pathlib import Path
import subprocess

LAPIS='#1F3F60'
TEAL='#1F6968'
INK='#2C3E50'
MINERAL='#D2E0E2'
IVORY='#F7F3E9'
BRONZE='#916400'
def diagram():
    a=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="428" viewBox="0 0 900 428" role="img" aria-labelledby="title description">',
       '<title id="title">An exact 239-byte table and two different count spellings</title>',
       '<desc id="description">One occupied joint key has four one-byte state tokens. The input uses 86 bytes before the row array, one opening bracket, 70 bytes in its row, one closing bracket and 81 final bytes through the line feed. Byte offsets start at zero and stop before 239. Three bytes supplied by a caller remain an untouched suffix. At this same key, multiplicities one and nine give the same empirical probability one but emit different count digit bytes 49 and 57. Both complete canonical files have 239 bytes.</desc>',
       '<rect x="0" y="0" width="900" height="428" fill="#FFFFFF"/>']
    def text(x,y,s,px=19,color=INK,bold=False,align='start'):
        wt='700' if bold else '400'
        a.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="Atkinson Hyperlegible,DejaVu Sans,sans-serif" font-size="{px}" font-weight="{wt}" fill="{color}">{escape(s)}</text>')
    def line(x,y,u,v,color=MINERAL,width=1,dash=None):
        pat='' if not dash else ' stroke-dasharray="4 4"'
        a.append(f'<path d="M {x} {y} L {u} {v}" fill="none" stroke="{color}" stroke-width="{width}"{pat}/>')
    def box(x,y,w,h,col,out="none",border=1):
        a.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="{col}" stroke="{out}" stroke-width="{border}"/>')
    text(25,34,'The smallest one-row input uses 239 bytes',26,LAPIS,True)
    text(25,62,'Each of its four categorical states contains one token of one byte.',18)
    x0,xend=36,799;scale=(xend-x0)/239;X=lambda v:x0+v*scale
    y,h=98,42
    for left,right,fill in [(0,86,MINERAL),(86,87,BRONZE),(87,157,TEAL),(157,158,BRONZE),(158,239,MINERAL),(239,242,IVORY)]:
        box(X(left),y,(right-left)*scale,h,fill)
    text((X(0)+X(86))/2,125,'86-byte header',18,LAPIS,True,'middle')
    text((X(87)+X(157))/2,125,'70-byte row',18,'#FFFFFF',True,'middle')
    text((X(158)+X(239))/2,125,'81-byte ending',18,LAPIS,True,'middle')
    for x,label,dir_ in [(0,'0',0),(86,'[',-1),(157,']',1),(239,'239',0)]:
        xx=X(x)
        line(xx,140,xx,150,INK);text(xx+dir_*2,172,label,17,INK,True,'middle')
    line(X(239),91,X(239),145,LAPIS,2)
    line(X(240),97,849,78,BRONZE,1)
    text(870,77,'Suffix',17,BRONZE,True,'end')
    text(25,207,'The brackets each use one byte. The last input byte is a line feed.',17)
    line(25,227,875,227)
    text(25,262,'The same empirical probability can have different input bytes',24,LAPIS,True)
    text(25,290,'This example has one occupied key. Its count equals the total count.',17)
    for x,label,prob,code in [(28,'Count 1','1 / 1 = 1','49'),(465,'Count 9','9 / 9 = 1','57')]:
        box(x,309,403,76,IVORY,MINERAL)
        text(x+14,338,label,21,TEAL,True)
        text(x+14,367,'Probability '+prob+', digit byte '+code,17)
    text(25,414,'Both inputs use 239 bytes. The count is 1 in the first input and 9 in the second.',17)
    return ('\n'.join(a+['</svg>'])+'\n').encode()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-dir',required=True,type=Path)
    args=p.parse_args();args.output_dir.mkdir(parents=True,exist_ok=True)
    path=args.output_dir/'count-input-boundaries.svg';path.write_bytes(diagram())
    env={**os.environ,'TZ':'UTC','LC_ALL':'C','SOURCE_DATE_EPOCH':'1795651200'}
    subprocess.run(['rsvg-convert','-f','pdf','-o',str(args.output_dir/'count-input-boundaries.pdf'),str(path)],check=True,env=env)
if __name__=='__main__':main()
