"""Figures for the training, recordings and control comparison. No embedded image data."""
from __future__ import annotations

import hashlib
from itertools import combinations, groupby
import json
import lzma
from math import fsum, sqrt
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE.parent/"results"
BASE = runpy.run_path(str(HERE.parents[1] / "symmetric-response/figures/draw.py"))
Canvas, NAVY, INK, TEAL, WINE, GREY, RULE, GOLD, BRONZE = (
    BASE[k] for k in ("Canvas","NAVY","INK","TEAL","WINE","GREY","RULE","GOLD","BRONZE")
)
PALE, SKY, PINK, WHITE, GREEN = "#F7F3E9","#E6ECF2","#F8EDE9","#FFFFFF","#E6F2F1"


def need(ok,what):
    if not ok:
        raise ValueError(what)


def path(pic,xy,pen,width=1,dash=""):
    points = " ".join(f"{x:.3f},{y:.3f}" for x,y in xy)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    pic.lines.append(f'    <polyline points="{points}" fill="none" stroke="{pen}" '
                     f'stroke-width="{width}" stroke-linejoin="round"{style}/>')


def dot(pic,x,y,color,r=2.1,hollow=False):
    fill = WHITE if hollow else color
    pic.lines.append(f'    <circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{fill}" '
                     f'stroke="{color}" stroke-width="0.85"/>')


def read(name):
    return json.loads((DATA/(name+".json")).read_bytes())


def fmt(x, digits=2):
    return f"{x:.{digits}f}".replace("-","−")


def runs():
    with lzma.open(DATA/"evaluation.jsonl.xz") as fh:
        cases = [json.loads(line) for line in fh]
    need(len(cases)==468 and len({(e["method"],e["condition"],e["x"],e["v"]) for e in cases})==468,
         "evaluation records")
    return cases


def pick(group,method,condition):
    rows = [e for e in group if e["method"]==method and e["condition"]==condition]
    need(len(rows)==12 and all(len(e["rows"])==300 for e in rows) and
         (rows[0]["x"],rows[0]["v"])==(-8,-.5),"missing starts")
    return rows


def step(records,fit):
    episode = pick(records,"bound","clean")[0]
    x,v,mark,spikes,_,a,pos,vel = episode["rows"][0]
    raw = [b+g*y for b,g in ((600,180),(1000,350)) for y in (-x,x,-2*v,2*v)]
    amps = [max(0,min(i,2500)) for i in raw]
    p,q = (spikes[i]-spikes[i+1]+spikes[i+4]-spikes[i+5] for i in (0,2))
    i,j,h = fit["rows"][fit["ties"]["bound"][0]]["setting"]
    value = i*p+j*q
    need(mark==0 and value>h and a==2 and vel==v+a*.02 and abs(pos-(x+.01*(v+vel)))<1e-12,
         "first decision")
    pic = Canvas(278,"FROM SPIKES TO MOTION    /    THE FIRST DECISION",
                 "A rule trained on other starts controls an east acceleration in a simulation.")
    pic.text(14,36,"Eight neurons report counts. One rule requests acceleration.",11.6,NAVY,bold=True)
    pic.text(14,49,f"Start at {fmt(x,0)} m, moving at {fmt(v,1)} m/s. The east target is 0 m. Positive acceleration acts east.",8.65)
    left = 95
    for z,label in enumerate(("Lower current scale","Higher current scale")):
        pic.box(left+163*z,61,158,17,SKY if z==0 else GREEN)
        pic.text(left+79+163*z,72.5,label,8.6,NAVY,"middle",True)
    xs = [left+19.75+39.5*(k%4)+163*(k//4) for k in range(8)]
    pic.text(14,91,"Input",8.5,NAVY,bold=True)
    for k,t in enumerate(("Position","Velocity")*2):
        pic.text((xs[2*k]+xs[2*k+1])/2,91,t,8.35,NAVY,"middle",True)
    for y,tag in ((106,"Current (pA)"),(135,"Spikes"),(154,"Subtract")):
        pic.text(14,y,tag,8.4,NAVY,bold=True)
    for k,u in enumerate(xs):
        pic.text(u,106,f"{amps[k]:,.0f}",8.3,INK,"middle")
        pic.box(u-15,113,30,.6,RULE)
        for t in range(spikes[k]):
            dot(pic,u+(t-(spikes[k]-1)/2)*5.5,121,TEAL if k%2==0 else WINE,1.7)
        pic.text(u,135,spikes[k],9.5,NAVY,"middle",True)
    for k in range(0,8,2):
        f,s=spikes[k:k+2]
        pic.box(xs[k]-15,141,69.5,18,PALE)
        pic.text((xs[k]+xs[k+1])/2,153.4,f"{f} − {s} = {f-s}",8.8,INK,"middle",True)
    pic.text(14,174,"Add the differences from the two scales for each input.",8.5)
    pic.text(14,188,f"Position gives {p}. Velocity gives {q}. The learned rule gives {i} × {p} + {j*q} = {value}.",10,NAVY,bold=True)
    pic.box(14,197,403,39,GREEN)
    pic.box(14,197,2.4,39,TEAL)
    pic.text(24,212,f"The result exceeds {h}. Apply +{a:g} m/s² for 20 ms.",10,TEAL,bold=True)
    pic.text(24,226,f"Velocity becomes {fmt(vel)} m/s. Position becomes {fmt(pos,4)} m. The body still moves west.",8.6)
    pic.text(14,249,"Filter the new measurement. Use the resulting estimate for the next command.",8.5)
    return pic.finish("pid-rs   ·   One CREBAIN step. NEST records spikes in the first 19 ms here. Currents are in picoamperes (pA).")


def grid(details,report):
    table=details["rows"]
    n=len(table)
    tally=report["decisions"]["tally"]
    total=sum(tally.values())
    reverse=sum((a["capped"]-b["capped"])*(a["errors"]-b["errors"])<0 for a,b in combinations(table,2))
    need(n==224 and reverse==tally["reverse"] and total==n*(n-1)//2, "ranking census")
    best=details["ties"]["bound"]
    need(len(best)==1 and best==details["ties"]["error"],"winner")
    cap=table[0]["cap"]
    edge=sum(r["capped"]==cap for r in table)
    a,b=table[84],table[45]
    need(a["errors"]>b["errors"] and a["capped"]<b["capped"] and
         a["permutations"]==b["permutations"]==[0],"observed reversal")
    pic=Canvas(274,"TRAINING    /    WHEN A SMALLER ERROR LIMIT SELECTS A WORSE RULE",
               "Training errors and upper limits for all settings. Two settings reverse order.")
    pic.text(14,36,"Two criteria choose the same rule but rank others differently.",11.6,NAVY,bold=True)
    pic.text(14,49,f"{n} settings on {sum(details['labels']):,} commands. Lower values are better on both axes.",8.5)
    pic.text(14,66,"Capped integer limit",8.55,NAVY,bold=True)
    def x(v):
        return 42+(v-400)*173/2000
    def y(v):
        return 193-(v-1200)*111/1200
    for tick in (1200,1600,2000,2400):
        pic.box(42,y(tick),173,.7,RULE)
        pic.text(36,y(tick)+3,f"{tick:,}",7.8,GREY,"end")
    for tick in (400,900,1400,1900,2400):
        pic.text(x(tick),206,f"{tick:,}",7.6,GREY,"middle")
    pic.text(128.5,219,"Actual minimum errors",8.4,NAVY,"middle",True)
    for row in table:
        if row["index"] not in best:
            dot(pic,x(row["errors"]),y(row["capped"]),TEAL,1.18,True)
    r=table[best[0]]
    dot(pic,x(r["errors"]),y(r["capped"]),WINE,2.4)
    path(pic,[(x(r["errors"])+2,y(r["capped"])+1.5),(70,187),(83,187)],WINE,.9)
    pic.text(87,189,f"Best  {r['errors']} errors",8.0,WINE,bold=True)
    pic.text(126,74,f"{edge} hit the cap of {cap:,}",7.9,GREY,"middle")
    pic.box(231,61,.8,159,RULE)
    pic.text(244,68,"One reversal",9.6,NAVY,bold=True)
    for j,row in enumerate((a,b)):
        u=354+j*43
        pic.text(u,87,f"Rule {row['index']}",8.05,INK,"middle",True)
    for j,(tag,key) in enumerate((("Limit","capped"),("Actual errors","errors"),("Reversed signs","opposite"))):
        v=95+24*j
        pic.box(242,v,175,20,SKY if not j else PINK)
        pic.text(248,v+13.2,tag,8.5,INK)
        for k,r in enumerate((a,b)):
            num=r[key] if j<2 else r["table"][0][2]+r["table"][2][0]
            pic.text(354+k*43,v+13.5,f"{num:,}",9.25,NAVY if j==0 else WINE,"middle",True)
    pic.text(244,179,f"The limit prefers rule {a['index']}.",8.65,NAVY,bold=True)
    pic.text(244,193,f"Rule {b['index']} makes {a['errors']-b['errors']} fewer errors.",8.5)
    pic.text(244,207,"Neither rule needs new action names.",8.5)
    pic.box(14,228,403,19,PALE)
    pic.text(21,240.7,f"{reverse:,} of {total:,} pairs reverse order. A tie on either measure does not count as a reversal.",8.7,NAVY,bold=True)
    return pic.finish("pid-rs   ·   Train on the unrounded G2 objective. Plot its integer limit capped at two thirds of the sample size. Points can overlap.")


def reset(records):
    a=pick(records,"teacher","drop")[0]
    b=pick(records,"teacher","mask")[0]
    loss,mask=a["rows"],b["rows"]
    need([row[2] for row in loss[39:52]]==[1]+[-1]*4+[-2]*6+[0,2],"restart")
    need(all(x[6:]==y[6:] for x,y in zip(loss[:55],mask[:55],strict=True)),"matched state")
    first=next(i+1 for i,(x,y) in enumerate(zip(loss,mask,strict=True)) if x[5]!=y[5])
    pic=Canvas(283,"SENSOR GAP    /    WHAT THE FILTER KNOWS WHEN A TRACK STARTS AGAIN",
               "Speed before and after the first ten-step gap on two teacher-driven trajectories.")
    pic.text(14,36,"A new track starts with the true simulated velocity.",11.6,NAVY,bold=True)
    pic.text(14,49,f"Teacher control from {fmt(a['x'],0)} m and {fmt(a['v'],1)} m/s. Both send zero for decisions 41 to 50.",8.65)
    pic.text(14,66,"East velocity (m/s)",8.6,NAVY,bold=True)
    def x(v):
        return 36+(v-35)*13.2
    def y(v):
        return 177-v*67
    pic.box(x(39.5),72,x(49.5)-x(39.5),105,PALE)
    for t in (0,.5,1,1.5):
        pic.box(x(35),y(t),x(55)-x(35),.6,RULE)
        pic.text(30,y(t)+2.6,f"{t:.1f}",7.9,GREY,"end")
    for t in (35,39,40,44,49,50,55):
        pic.text(x(t),189,t,7.6,GREY,"middle")
    pic.text(x(44.5),66,"Ten missing inputs",8.25,BRONZE,"middle",True)
    pic.text(x(45),201,"Body step (20 ms each)",8.25,NAVY,"middle",True)
    def truth(k):
        return loss[k-1][7]
    path(pic,[(x(t),y(truth(t))) for t in range(35,56)],NAVY,1.6)
    path(pic,[(x(t),y(mask[t][1])) for t in range(35,56)],TEAL,1.55,"3.2 1.8")
    for lo,hi in ((35,43),(50,55)):
        path(pic,[(x(t),y(loss[t][1])) for t in range(lo,hi+1)],WINE,1.25)
        for t in range(lo,hi+1):
            dot(pic,x(t),y(loss[t][1]),WINE,1.95,t>=40 and t<50)
    for t in (39,50):
        dot(pic,x(t),y(truth(t)),NAVY,1.9)
    dot(pic,x(50),y(truth(50)),WINE,3.8,True)
    dot(pic,x(50),y(truth(50)),NAVY,1.55)
    pic.text(x(46.4),160,"No track",7.9,WINE,"middle",True)
    pic.box(x(44),165,x(49)-x(44),.9,WINE)
    for idx,(text,color) in enumerate((("Actual velocity",NAVY),("Gap at the sensor",WINE),("Gap at the controller",TEAL))):
        v=88+31*idx
        path(pic,[(314,v-3),(330,v-3)],color,1.45,"3 2" if idx==2 else "")
        if idx==1:
            dot(pic,322,v-3,WINE,2.1)
        pic.text(335,v,text,7.95,color,bold=True)
        detail=("Identical in this plot","Filter loses input","Filter keeps input")[idx]
        pic.text(335,v+11,detail,7.5,GREY)
    pic.text(314,175,"Open points 40 to 43",7.9,WINE,bold=True)
    pic.text(314,186,"are hidden predictions.",7.8)
    pic.box(14,210,403,47,SKY)
    pic.text(23,224,f"At step 50 the velocity is {fmt(truth(50))} m/s. The restarted filter reports {fmt(loss[50][1])} m/s.",9.1,NAVY,bold=True)
    pic.text(23,237,f"The uninterrupted filter reports {fmt(mask[50][1])} m/s. Each controller uses its estimate for decision 51.",8.4)
    pic.text(23,249,f"The teacher sends the same command then. The first different command is at decision {first}.",8.35)
    return pic.finish("pid-rs   ·   One CREBAIN start. A velocity comes with each new track. Later Kalman corrections use position only.")


def outcomes(records,report):
    pic=Canvas(330,"CONTROL TEST    /    WHICH ERROR SHOULD THE RULE REDUCE?",
               "Two rules imitate a teacher and control their own trajectories on the same initial conditions.")
    names=("bound","variation")
    x=(133,188,279,333,395)
    pic.text(14,36,"Closer imitation can lead to worse position control.",11.6,NAVY,bold=True)
    pic.text(14,49,"Rule A minimizes the G2 limit before rounding. Rule B minimizes variation of information.",8.55)
    pic.box(109,60,106,17,GREEN)
    pic.box(237,60,123,17,SKY)
    pic.text(162,71.3,"Teacher mismatches",8.5,TEAL,"middle",True)
    pic.text(298.5,71.3,"Position error (m)",8.5,NAVY,"middle",True)
    pic.text(14,89,"Test condition",8.25,NAVY,bold=True)
    for loc,tag in zip(x,("A","B","A","B","B wins"),strict=True):
        pic.text(loc,89,tag,8.35,NAVY,"middle",True)
    for h,(tag,title) in enumerate(zip(("clean","drop","mask"),("No gap","Sensor gap","Controller gap"),strict=True)):
        block=report["evaluation"][tag]
        y=105+h*30
        pic.box(14,y-11,403,.6,RULE)
        pic.text(14,y,title,8.6,INK,bold=True)
        matched=block["matched"]
        n=matched["exposure"]["n"]
        pic.text(14,y+11,f"{n:,} commands",7.6,GREY)
        rms = []
        keys = []
        wrong = []
        for name in names:
            wrong.append(matched["scores"][name]["errors"])
            group=pick(records,name,tag)
            keys.append([(e["x"],e["v"]) for e in group])
            rms.append([sqrt(fsum(r[6]**2 for r in e["rows"])/300) for e in group])
        need(keys[0]==keys[1]==[(p,v) for p in (-8,-4,-1,1,4,8) for v in (-.5,.5)],"pair each start")
        for name in names:
            need([(e["x"],e["v"]) for e in block["physical"][name]["per_start"]]==keys[0],"plotted start")
        wins=sum(v>u+1e-10 for v,u in zip(*rms,strict=True))
        need(wins==block["comparisons"]["bound/variation"]["physical"]["losses"],"paired losses")
        for idx,(a,b) in enumerate((wrong,[fsum(g)/len(g) for g in rms])):
            for col,num in enumerate((a,b)):
                center=x[2*idx+col]
                if num<max(a,b):
                    pic.box(center-19,y-5,38,16,GREEN if idx==0 else SKY)
                pic.text(center,y+6,str(num) if not idx else fmt(num,3),9.2,
                         TEAL if idx==0 else NAVY,"middle",num<max(a,b))
        pic.text(x[-1],y+6,f"{wins}/{len(rms[0])}",8.65,WINE,"middle",True)
    pic.box(14,185,403,.7,RULE)
    pic.text(14,199,"Sensor gap  /  Extra position error of A over B at each of the 12 starts (m)",8.8,NAVY,bold=True)
    group=report["evaluation"]["drop"]["physical"]
    diffs=[a["measure"]["rms"]-b["measure"]["rms"] for a,b in
           zip(*(group[k]["per_start"] for k in names),strict=True)]
    need(all(0<d<.30 for d in diffs),"signed positions")
    for col,d in enumerate(diffs):
        center=31+32.95*col
        height=39*d/.3
        pic.box(center-7,254-height,14,height,WINE)
        pic.text(center,248-height,fmt(d,3),7.2,WINE,"middle",True)
    pic.box(14,254,403,.8,NAVY)
    for k,case in enumerate(group["bound"]["per_start"]):
        center=31+32.95*k
        pic.text(center,265,fmt(case["x"],0),7.8,INK,"middle",True)
        pic.text(center,275,fmt(case["v"],1),7.5,GREY,"middle")
    pic.text(14,288,"Labels give start position (m) above velocity (m/s). Mirror starts give the same difference.",8.05)
    pic.text(14,301,"Count disagreements on teacher paths. Measure position on each rule’s own paths. Both gap tests reverse order.",8.05)
    return pic.finish("pid-rs   ·   Mean of 12 root mean square errors over 300 positions each. B wins where its position error is smaller.")


def trajectories(records):
    pic=Canvas(291,"FEEDBACK    /    POSITION AND COMMANDS ON ONE UNINTERRUPTED RUN",
               "Three policies change commands at different rates. They start together and follow different paths.")
    names=("teacher","bound","sign")
    series=[pick(records,k,"clean")[0] for k in names]
    colors=(NAVY,WINE,TEAL)
    starts=[e["x"] for e in series]
    pic.text(14,36,"A simple rule tracks closely but switches often.",11.6,NAVY,bold=True)
    pic.text(14,49,f"Initial east position {fmt(starts[0],0)} m and velocity {fmt(series[0]['v'],1)} m/s. All three aim for 0 m.",8.5)
    def x(t):
        return 62+258*t/300
    def y(pos):
        return 111-pos*7.7
    pic.text(14,65,"East position (m)",8.6,NAVY,bold=True)
    for val in (-8,-4,0,4):
        pic.box(x(0),y(val),258,.6,RULE if val else GREY)
        pic.text(54,y(val)+2.8,fmt(val,0),7.9,GREY,"end")
    issued=[]
    for i,run in enumerate(series):
        points=[run["x"]]+[r[6] for r in run["rows"]]
        need(max(points)<4 and min(points)>-9,"curve extent")
        path(pic,[(x(k),y(val)) for k,val in enumerate(points)],colors[i],1.45,
             ("","5 1.5","2 1.6")[i])
        out=y(points[-1])
        mid=(116,83,147)[i]
        path(pic,[(x(300),out),(333,mid),(341,mid)],colors[i],.85)
        pic.text(346,mid-2,("Teacher","G2 rule","Sign rule")[i],8.3,colors[i],bold=True)
        pic.text(346,mid+9,f"{fmt(points[-1],3)} m",8.1)
        issued.append([row[5] for row in run["rows"]])
    for t in range(7):
        pic.text(x(t*50),187,t,7.7,GREY,"middle")
    pic.text(334,187,"Time (s)",8.05,NAVY,bold=True)
    pic.text(14,205,"Command",8.35,NAVY,bold=True)
    for j,(tag,col) in enumerate((("−2 m/s²",WINE),("0",RULE),("+2 m/s²",TEAL))):
        pic.box(101+62*j,198,12,7,col)
        pic.text(118+62*j,205,tag,8.1)
    pic.text(392,205,"Changes",8.15,NAVY,"end",True)
    for j,actions in enumerate(issued):
        yy=213+15*j
        pic.text(14,yy+8,("Teacher","G2 rule","Sign rule")[j],8.05,colors[j],bold=True)
        k=0
        for cmd,seq in groupby(actions):
            stop=k+len(list(seq))
            pic.box(x(k),yy+(2 if cmd==0 else 0 if cmd>0 else 4),x(stop)-x(k),5,
                    {-2:WINE,0:RULE,2:TEAL}[cmd])
            k=stop
        need(k==300,"all command intervals")
        pic.text(392,yy+8,sum(a!=b for a,b in zip(actions,actions[1:])),8.7,INK,"end",True)
    pic.text(14,266,"Each strip covers six seconds. Positive commands occupy the upper row. Negative commands sit lower.",8.0)
    return pic.finish("pid-rs   ·   The sign rule uses the sign of the sum of two spike differences. Direct training also selects the G2 rule. One simulated start.")


def prices(report):
    """Minimum of three affine totals, for a close view of the small exceptional region."""
    from fractions import Fraction as F
    group=report["evaluation"]["drop"]["matched"]
    n=group["exposure"]["n"]
    data=[tuple(group["scores"][name][k] for k in ("missed","false_move","opposite"))
          for name in ("bound","variation","pair")]
    a,b,lut=data
    def line(left,right):
        scale=right[1]-left[1]
        return tuple(F(left[i]-right[i],scale) for i in (0,2))
    (p,q),(u,v),(s,t)=(line(a,b),line(a,lut),line(b,lut))
    rx=(p-u)/(v-q)
    fy=p+q*rx
    low,high,stop=F(33,20),F(183,100),F(2,5)
    need(low<u<p<high and q<t<v and 0<rx<stop and fy==s+t*rx and low<s+t*stop<high,"triangle")
    def costs(r,f):
        return [i+k*f+j*r for i,k,j in data]
    points=(F(1,8),F(14,8))
    test=costs(*points)
    need(min(test[1:])>test[0] and len(set(costs(rx,fy)))==1,"exception")
    pic=Canvas(316,"COST OF IMITATION   /   SENSOR GAP",
               "One rule has the lowest cost only when reversing a command is much cheaper than missing one.")
    pic.text(14,36,"Which rule fits the price of an error?",11.6,NAVY,bold=True)
    pic.text(14,50,f"Same {n:,} decisions on the teacher’s paths. A missed acceleration costs one unit. Lower totals win.",8.65)
    pic.text(14,63,"A uses the shared-exclusion bound. B uses variation of information. L looks up both spike differences.",8.45)
    pic.text(14,84,"Cost of accelerating when the teacher requests zero",8.6,NAVY,bold=True)
    def x(z):
        return 46+196*float(z/stop)
    def y(z):
        return 235-139*float((z-low)/(high-low))
    def fill(points,color):
        coords=" ".join(f"{x(i):.3f},{y(j):.3f}" for i,j in points)
        pic.lines.append(f'    <polygon points="{coords}" fill="{color}"/>')
    fill([(0,low),(0,u),(rx,fy),(stop,s+t*stop),(stop,low)],SKY)
    fill([(0,high),(0,p),(rx,fy),(stop,s+t*stop),(stop,high)],GREEN)
    fill([(0,p),(0,u),(rx,fy)],PINK)
    for k in range(165,184,3):
        at=y(F(k,100))
        pic.text(39,at+2.7,f"{k/100:.2f}",7.9,GREY,"end")
        path(pic,[(46,at),(242,at)],RULE,.45)
    for k in range(5):
        xp=x(F(k,10))
        pic.text(xp,248,f"{k/10:.1f}",7.9,GREY,"middle")
        path(pic,[(xp,96),(xp,235)],RULE,.45)
    path(pic,[(46,96),(46,235),(242,235)],INK,.85)
    path(pic,[(46,y(p)),(x(rx),y(fy)),(46,y(u))],WINE,1.15)
    path(pic,[(x(rx),y(fy)),(x(stop),y(s+t*stop))],NAVY,1.15)
    dot(pic,x(rx),y(fy),INK,2.25)
    dot(pic,x(points[0]),y(points[1]),WINE,2.5,True)
    pic.text(65,154,"A",11,WINE,"middle",True)
    pic.text(195,119,"B",11,TEAL,"middle",True)
    pic.text(181,216,"L",11,NAVY,"middle",True)
    pic.text(145,262,"Cost of accelerating with the wrong sign",8.45,NAVY,"middle",True)
    pic.text(266,87,"An exception inside A",9.15,WINE,bold=True)
    dot(pic,269,101,WINE,2.5,True)
    pic.text(277,104,f"Wrong sign costs {float(points[0]):.3f}.",8.1)
    pic.text(277,116,f"Extra command costs {float(points[1]):.2f}.",8.1)
    for k,(rule,value) in enumerate(zip(("A   Bound","B   Variation","L   Lookup"),test,strict=True)):
        y0=136+k*17
        pic.box(266,y0-11,151,15,(PINK,GREEN,SKY)[k])
        pic.text(272,y0,rule,8.35,INK,bold=True)
        pic.text(410,y0,f"{float(value):.2f} units",8.35,INK,"end",k==0)
    dot(pic,269,189,INK,2.25)
    pic.text(277,192,"All three rules tie",8.85,NAVY,bold=True)
    pic.text(266,207,f"Wrong sign costs {rx}.",8.25)
    pic.text(266,220,f"Extra command costs {fy}.",8.25)
    pic.text(266,237,"At or above this sign cost,",8.35)
    pic.text(266,250,"A cannot beat both B and L.",8.35)
    pic.text(14,281,"Each region labels the cheapest rule. Dark boundaries mark ties. Only part of the price range is shown.",8.3)
    return pic.finish("pid-rs   ·   Prices relative to one missed acceleration. Fixed rules on 12 simulated starts with sensor loss. No physical cost was measured.")


def availability(report):
    """What can varying prices achieve if the comparator sees the sensor condition?"""
    from fractions import Fraction as F
    study=runpy.run_path(str(HERE.parent/"mix/calculate.py"))["checked"](report["evaluation"])
    fixed,known=([[F(v) for v in point] for point in study[key]] for key in ("fixed","informed"))
    example=study["positive"]
    a,b,c=example["prices"]
    px,py=F(b[2],b[0]),F(b[1],b[0])
    stop=fixed[1][0]
    edge=fixed[2][0]
    need(edge<px<stop and 0<py<fixed[2][1]*(stop-px)/(stop-edge),"point inside fixed region")
    def x(v):
        return 37+193*float(v)
    def y(v):
        return 245-67*float(v)
    def area(poly,colour):
        coords=" ".join(f"{x(i):.3f},{y(j):.3f}" for i,j in poly)
        pic.lines.append(f'    <polygon points="{coords}" fill="{colour}"/>')
    pic=Canvas(337,"COST OF IMITATION   /   INFORMATION AVAILABLE BEFORE CHOOSING A RULE",
               "The bound-selected rule can beat both fixed alternatives for some prices. "
               "The possible range narrows if a competitor knows whether the sensor will fail.")
    pic.text(14,36,"Can the competitor choose a different rule for sensor loss?",11.45,NAVY,bold=True)
    pic.text(14,50,"Set the cost of a miss during sensor loss to one. Allow other conditions to have different prices.",8.65)
    pic.text(14,63,"Shading means that some choice of those prices lets A win. Sloping edges exclude a strict win.",8.45)
    pic.text(14,83,"Cost of an extra command during sensor loss",8.65,NAVY,bold=True)
    area(fixed,GREEN)
    for k in range(5):
        xp=x(F(k,4))
        at=y(F(k,2))
        path(pic,[(37,at),(230,at)],RULE,.50)
        path(pic,[(xp,94),(xp,245)],RULE,.50)
        pic.text(31,at+2.7,f"{k/2:g}",7.8,GREY,"end")
        pic.text(xp,257,f"{k/4:g}",7.8,GREY,"middle")
    path(pic,[(x(i),y(j)) for i,j in fixed[1:]],TEAL,1.3)
    area(known,BRONZE)
    path(pic,[(x(i),y(j)) for i,j in known],BRONZE,.7)
    path(pic,[(37,94),(37,245),(230,245)],INK,.85)
    pic.text(59,184,"Against fixed B and L",8.2,TEAL,bold=True)
    pic.text(59,196,"A can win here.",8.2,TEAL)
    pic.text(161,110,"No strict win",8.5,GREY,bold=True)
    pic.text(161,121,"in this area",8.15,GREY)
    path(pic,[(x(F(1,12)),y(F(7,4))),(62,103),(69,103)],BRONZE,.8)
    pic.text(73,105,"Sensor status known",8.25,BRONZE,bold=True)
    dot(pic,x(px),y(py),WINE,2.4,True)
    path(pic,[(x(px)+2,y(py)-2),(114,220),(124,220)],WINE,.8)
    pic.text(128,223,"Example",8.2,WINE,bold=True)
    pic.text(130,271,"Wrong-sign cost during sensor loss",8.35,NAVY,"middle",True)
    pic.text(251,83,"An example with all prices positive",8.95,NAVY,bold=True)
    pic.text(251,98,"Prices for miss, extra, wrong sign",8.25)
    for k,(label,values) in enumerate(zip(("No gap","Sensor gap","Controller gap"),(a,b,c),strict=True)):
        pic.text(251,111+11*k,label,8.2)
        pic.text(414,111+11*k,",  ".join(map(str,values)),8.2,INK,"end",True)
    pic.text(251,148,f"Divide by {b[0]} for the point on the left.",8.1,GREY)
    pic.text(251,166,"Totals at the listed prices",8.9,NAVY,bold=True)
    for k,(rule,value) in enumerate(zip(("A   Bound","B   Variation","L   Lookup","B or L, status known"),
                                        [*example["fixed"],example["sensor_known"]],strict=True)):
        at=182+k*16
        pic.box(251,at-10,166,14,(PINK,SKY,SKY,GREEN)[k])
        pic.text(256,at,rule,8.3,INK,bold=k in (0,3))
        pic.text(412,at,f"{value:,}",8.3,INK,"end",True)
    pic.text(251,248,"Choose L during sensor loss and B",8.15)
    pic.text(251,260,"in both other conditions.",8.15)
    pic.text(14,291,f"A strict win requires a wrong-sign cost below {stop} against both fixed rules.",8.55,NAVY,bold=True)
    pic.text(14,305,f"With advance warning, only the thin triangle remains. The upper limit falls to {edge}.",8.55)
    return pic.finish("pid-rs   ·   Full teacher paths. Prices are illustrative. Selecting the cheaper rule after a test does not show that it could be selected in advance.")


def drawings():
    records = runs()
    settings = read("ranks")
    report = read("metrics")
    return {"readout-step":step(records,settings),"readout-grid":grid(settings,report),
            "readout-gap":reset(records),"readout-loss":outcomes(records,report),
            "readout-motion":trajectories(records),"readout-prices":prices(report),
            "readout-availability":availability(report)}


if __name__=="__main__":
    need(sys.argv[1:] in ([],["--write"]),"arguments")
    for name,picture in drawings().items():
        target = HERE/(name+".svg")
        if sys.argv[1:]:
            target.write_bytes(picture.encode())
        need(target.read_bytes()==picture.encode(),"stale drawing")
        print(name,hashlib.sha256(picture.encode()).hexdigest())
