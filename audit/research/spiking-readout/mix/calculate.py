"""Recompute all conditional price contrasts from matched action matrices for the print and web figures."""
from __future__ import annotations

from fractions import Fraction as F
import json
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parent
CASES=("clean","drop","mask")
METHODS=("bound","variation","pair")


def need(ok,message):
    if not ok:
        raise ValueError(message)


def prices(matrix):
    m=matrix[1][0]+matrix[1][2]
    f=matrix[0][1]+matrix[2][1]
    r=matrix[2][0]+matrix[0][2]
    return (m,f,r)


def table(report):
    counts={}
    for letter,method in zip("ABL",METHODS,strict=True):
        records=[report[case]["matched"]["scores"][method] for case in CASES]
        counts[letter]=tuple(prices(v["matrix"]) for v in records)
        for obj,triple,n in zip(records,counts[letter],(3600,3240,3240),strict=True):
            need(obj["n"]==n==sum(map(sum,obj["matrix"])) and obj["errors"]==sum(triple) and
                 all(type(i) is int and i>=0 for row in obj["matrix"] for i in row),"teacher counts")
            need(triple==tuple(obj[k] for k in ("missed","false_move","opposite")),"error order")
    need(counts==runpy.run_path(str(ROOT/"real.py"))["COUNTS"],"solver coefficients")
    return counts


def calculation(report):
    totals=table(report)
    def contrast(i,j):
        return tuple(tuple(i*(a-b)+j*(a-lv) for a,b,lv in zip(*triples,strict=True))
                     for triples in zip(*totals.values(),strict=True))
    dx,dy=contrast(1,0),contrast(0,1)
    # Cancel clean extra commands, then clean misses, then sensor misses.
    def cancel(condition,column):
        p,q=abs(dy[condition][column]),abs(dx[condition][column])
        ratio=F(p,q)
        i,j=ratio.numerator,ratio.denominator
        out=contrast(i,j)
        need(out[condition][column]==0,"contrast cancellation")
        return (i,j),out
    pairs=[cancel(c,k) for c,k in ((0,1),(0,0),(1,0))]
    need([key for key,rows in pairs]==[(19,30),(29,42),(8,15)],"contrast ratios")
    need(all(min(rows[0]+rows[2])>=0 for _,rows in pairs[:2]),"unrestricted tables")
    need([F(-b,c) for a,b,c in pairs[2][1]]==[F(45,209),F(10,63),F(28,55)],"extra cost ratios")

    # Lines are f = intercept + slope*r for a unit miss. Preserve the rational endpoints.
    def line(triple):
        a,b,c=triple
        return -F(a,b),-F(c,b)
    upper,lower=line(dx[1]),line(dy[1])
    high,low=(line(rows[1]) for _,rows in pairs[:2])
    ix=(upper[0]-lower[0])/(lower[1]-upper[1])
    iy=upper[0]+upper[1]*ix
    end=-high[0]/high[1]
    need(all(k+g*ix==iy for k,g in (upper,lower,high,low)) and
         0<lower[0]<upper[0]<low[0]<high[0] and 0<ix<end<1,"intersection")
    need((ix,iy,end)==(F(30,109),F(189,109),F(15,16)),"price endpoints")

    def scenario(args,expected):
        rows=[[sum(c*p for c,p in zip(triple,vec,strict=True)) for triple in triples]
              for triples,vec in zip(zip(*totals.values(),strict=True),args,strict=True)]
        scores=[sum(col) for col in zip(*rows,strict=True)]
        informed=min(rows[1][1:])+min(rows[0][k]+rows[2][k] for k in (1,2))
        individual=sum(min(row[1:]) for row in rows)
        need(scores==expected and individual<=informed<=min(scores[1:]),"price example")
        return dict(prices=args,by_condition=rows,fixed=scores,sensor_known=informed,
                    every_condition_known=individual)

    positive=scenario(((1,22,1),(15,1,5),(1,1,1)),[9812,9832,9828])
    failed=scenario(((1,28,1),(20,1,10),(1,1,1)),[12642,12692,12636])
    close=scenario(((1,278,1),(210,1,189),(1,1,1)),[121370,121372,121386])
    zero=(0,0,0)
    tie=scenario(((0,21,0),(16,0,15),zero),[9152]*3)
    second=scenario((zero,(79,0,0),(0,165,84)),[46178]*3)
    need((positive["sensor_known"],positive["every_condition_known"])==(7890,7802),"two kinds of access")

    def point(a,b):
        return [str(a),str(b)]
    return dict(order=["A","B","L"],variables=["miss","extra","opposite"],conditions=CASES,
                totals=totals,contrasts=pairs,failed=failed,positive=positive,near=close,
                tie=tie,extra_tie=second,
                fixed=[point(0,0),point(end,0),point(ix,iy),point(0,low[0])],
                informed=[point(0,lower[0]),point(ix,iy),point(0,upper[0])])


def checked(report):
    values=calculation(report)
    need((ROOT/"calculation.json").read_text()==json.dumps(values,indent=2)+"\n","recorded calculation")
    return values


if __name__=="__main__":
    data=json.loads((ROOT.parent/"results"/"metrics.json").read_bytes())["evaluation"]
    print(json.dumps(calculation(data),indent=2))
