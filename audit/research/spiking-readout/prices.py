"""Independent solver input. Build from the ten examples and the two confusion matrices."""
from __future__ import annotations

from itertools import permutations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def need(ok,key):
    if not ok:
        raise ValueError(key)


def sequence(op,terms):
    if len(terms)==1:
        return terms[0]
    return "("+op+" "+" ".join(terms)+")"


def encoded(p,q):
    # For -1 the teacher votes negative twice, positive once. For +1, twice and five times.
    out = [p]*3+[q]*7
    teacher = [0,0,2,0,0,2,2,2,2,2]
    choices = list(permutations((0,1,2)))
    costs=[]
    for f in choices:
        costs.append(sequence("+",[f"(ite (= {f[x]} {y}) 0 1)"
                                   for x,y in zip(out,teacher,strict=True)]))
    rows = []
    cols = []
    for x,y in zip(out,teacher,strict=True):
        a,b = out.count(x),teacher.count(y)
        union = sum(u==x or v==y for u,v in zip(out,teacher,strict=True))
        rows.append(f"(* {union} {union})")
        cols.append(f"(* {a} {b})")
    return sequence("*",rows),sequence("*",cols),costs


def render():
    report=json.loads((HERE/"results/metrics.json").read_bytes())
    lines=["(set-logic QF_NIA)"]
    expected=[]
    def query(test,answer):
        lines.extend(("(push 1)","(assert "+test+")","(check-sat)","(pop 1)"))
        expected.append(answer)
    def define(name,expr):
        lines.append(f"(define-fun {name} () Int {expr})")
        return name
    for i,j in product(range(3),repeat=2):
        numerator,denominator,errors=encoded(i,j)
        a,b = define(f"N{i}{j}",numerator),define(f"D{i}{j}",denominator)
        cost = define(f"C{i}{j}_0",errors[0])
        for h,z in enumerate(errors[1:],1):
            t=define(f"C{i}{j}_{h}",z)
            cost=define(f"E{i}{j}_{h}",f"(ite (< {cost} {t}) {cost} {t})")
        band,e,top,bot = (4,4,9765625,11664) if i==j else (5,3,2621440000,2470629)
        query(f"(not (and (> {b} 0) (= (* {a} {bot}) (* {b} {top})) "
              f"(<= (* {4**band} {b}) {a}) (< {a} (* {4**(band+1)} {b})) (= {cost} {e})))","unsat")
    query("(and (< (* N00 D02) (* N02 D00)) (> E00_5 E02_5))","sat")
    lines.extend(["(declare-const p Int)","(declare-const q Int)","(assert (>= p 0))","(assert (> q 0))"])
    for cond,num,den in (("clean",12,13),("drop",10,3),("mask",26,5)):
        for name in ("bound","variation"):
            row=report["evaluation"][cond]["matched"]["scores"][name]
            table=row["matrix"]
            paid,opposite=0,0
            for i,j in product(range(3),repeat=2):
                count=table[i][j]
                if abs(i-j)==1:
                    paid += count
                if abs(i-j)==2:
                    opposite += count
            need(paid+opposite==row["errors"] and opposite==row["opposite"],"tagged counts")
            define(cond+name,f"(+ (* {opposite} p) (* {paid} q))")
        cmp=f"{cond}bound {cond}variation"
        price=f"(* {den} p) (* {num} q)"
        query(f"(or (xor (< {cmp}) (< {price})) (xor (= {cmp}) (= {price})))","unsat")
        query(f"(and (= p {num}) (= q {den}) (= {cmp}))","sat")
        query(f"(xor (= {cmp}) (= (* {den} p) (* {num+1} q)))","sat")
    need(len(expected)==19 and expected.count("unsat")==12,"solver count")
    return "\n".join(lines+["(exit)",""]), "\n".join(expected)+"\n"


if __name__=="__main__":
    need(sys.argv[1:] in ([],["--write"]),"arguments")
    for name,value in zip(("costs.smt2","answers.txt"),render(),strict=True):
        p=HERE/name
        if sys.argv[1:]:
            p.write_bytes(value.encode())
        need(p.read_bytes()==value.encode(),name)
