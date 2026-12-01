"""Draw a worked byte example and the two exact state-length bounds."""
import argparse
from html import escape
import os
from pathlib import Path
import subprocess

INK='#2C3E50'
BLUE='#1F3F60'
TEAL='#1F6968'
LIGHT='#D2E0E2'
PAPER='#F7F3E9'
BRONZE='#916400'
WHITE='#FFFFFF'

def diagram():
    elements=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 470" width="900" height="470" role="img" aria-labelledby="title description">',
        '<title id="title">Reading one categorical state and bounding its length</title>',
        '<desc id="description">The example has two one-byte tokens A and A. Bytes 91,34,65,34,44,34,65,34,93 form a 9-byte state. The following comma 44 and byte 255 remain in the suffix. For m from one through 64 tokens, with one to 128 allowed ASCII bytes per token, the exact minimum and maximum encoded lengths are 1+4m and 1+131m bytes. The global limits are five and 8,385 bytes.</desc>',
        f'<rect width="900" height="470" fill="{WHITE}"/>']
    def line(x,y,z,v,color=INK,width=1,dash=''):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        elements.append(f'<path d="M{x:.2f},{y:.2f} L{z:.2f},{v:.2f}" stroke="{color}" stroke-width="{width}" fill="none"{d}/>')
    def text(x,y,t,size=17,color=INK,anchor='start',bold=False):
        font='bold' if bold else 'normal'
        elements.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{font}" fill="{color}">{escape(t)}</text>')
    text(22,28,'The closing bracket ends the state',22,BLUE,bold=True)
    vals=[91,34,65,34,44,34,65,34,93,44,255]
    glyph=['[','"','A','"',',','"','A','"',']',',','255']
    for i,(n,v) in enumerate(zip(vals,glyph,strict=True)):
        x=23+i*77+(12 if i>=9 else 0)
        color=(WHITE if i>=9 else PAPER if i in (0,4,8) else LIGHT)
        elements.append(f'<rect x="{x}" y="44" width="68" height="54" rx="3" fill="{color}" stroke="{TEAL if i<9 else BRONZE}" stroke-width="1.6"/>')
        text(x+34,65,str(n),15,INK,'middle')
        text(x+34,89,v if n!=255 else 'raw',19,BLUE,'middle',True)
    line(23,109,708,109,TEAL,2);line(728,109,872,109,BRONZE,2,'6 3')
    text(23,131,'State prefix · 9 bytes · two tokens',16,TEAL,bold=True)
    text(727,131,'Suffix · 2 bytes',16,BRONZE,bold=True)
    line(23,152,875,152,LIGHT)
    text(23,180,'How many bytes can a legal state use?',21,BLUE,bold=True)
    text(23,202,'Each token contains 1 to 128 permitted ASCII bytes.',16)
    left,right,bottom,top=106,658,407,225
    X=lambda m:left+(m-1)*(right-left)/63
    Y=lambda v:bottom-v*(bottom-top)/8600
    for tick in (0,2000,4000,6000,8000):
        y=Y(tick)
        line(left,y,right,y,LIGHT);text(left-9,y+4,f'{tick:,}',14,INK,'end')
    for m in (1,16,32,48,64):
        x=X(m);line(x,bottom,x,bottom+5,INK);text(x,bottom+22,str(m),14,INK,'middle')
    line(left,top,left,bottom,INK);line(left,bottom,right,bottom,INK)
    elements.append(f'<polygon points="{X(1)},{Y(5)} {X(64)},{Y(257)} {X(64)},{Y(8385)} {X(1)},{Y(132)}" fill="{LIGHT}" opacity="0.45"/>')
    line(X(1),Y(132),X(64),Y(8385),BLUE,3)
    line(X(1),Y(5),X(64),Y(257),TEAL,3,'8 5')
    for val,col,shape in ((8385,BLUE,'diamond'),(257,TEAL,'square')):
        x,y=X(64),Y(val)
        if shape=='square':elements.append(f'<rect x="{x-4}" y="{y-4}" width="8" height="8" fill="{col}"/>')
        else:elements.append(f'<path d="M{x},{y-5} l5,5 -5,5 -5,-5 z" fill="{col}"/>')
    text(right+13,Y(8385)+5,'8,385 bytes',16,BLUE,bold=True)
    text(right+13,Y(8385)+26,'maximum 1 + 131m',15,BLUE)
    text(right+13,Y(257)+3,'257 bytes',16,TEAL,bold=True)
    text(right+13,Y(257)+24,'minimum 1 + 4m',15,TEAL)
    text(20,223,'Bytes',15,INK,bold=True)
    text((left+right)/2,454,'Tokens in one state (m)',16,INK,'middle')
    return ('\n'.join(elements+['</svg>'])+'\n').encode()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-dir',required=True,type=Path)
    a=p.parse_args();a.output_dir.mkdir(parents=True,exist_ok=True)
    src=a.output_dir/'state-array-bytes.svg';vec=a.output_dir/'state-array-bytes.pdf'
    src.write_bytes(diagram())
    e={**os.environ,'SOURCE_DATE_EPOCH':'1795564800','TZ':'UTC','LC_ALL':'C'}
    subprocess.run(['rsvg-convert','-f','pdf','-o',str(vec),str(src)],check=True,env=e)

if __name__=='__main__':main()
