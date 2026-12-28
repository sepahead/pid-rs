"""Independent linear checks for how the two kinds of weighting affect imitation losses."""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[2]/"spiking-readout"
DATA=ROOT/"mix"/"calculation.json"
TARGETS=("A","B","L")
PRICES=((1,22,1),(15,1,5),(1,1,1))


def need(ok,name):
    if not ok:
        raise ValueError(name)


def render(values):
    rows=values["totals"]
    need(list(rows)==list(TARGETS) and values["conditions"]==["clean","drop","mask"]
         and values["variables"]==["miss","extra","opposite"],"matrix order")
    commands=["(set-logic QF_LRA)","(declare-const x Real)","(declare-const y Real)",
              "(assert (and (>= x 0) (>= y 0)))"]
    for name in TARGETS:
        need(len(rows[name])==3,"condition count")
        for idx,(counts,prices) in enumerate(zip(rows[name],PRICES,strict=True)):
            need(all(type(c) is int and c>=0 for c in counts),"nonnegative integer")
            weight="x" if idx==0 else "y"
            terms=" ".join(f"(* {c*p} {weight})" for c,p in zip(counts,prices,strict=True))
            commands.append(f"(define-fun {name}{idx} () Real (+ {terms}))")
        commands.append(f"(define-fun {name} () Real (+ {name}0 {name}1 {name}2))")
    commands.extend(["(define-fun win () Bool (and (< A B) (< A L)))",
                     "(define-fun interval () Bool (and (< (* 187 y) (* 191 x)) (< (* 631 x) (* 641 y))))"])
    expected=[]
    changed=[]

    def query(test,claim,yes=False,flip=False):
        commands.extend(["; "+test,"(push 1)","(assert "+claim+")","(check-sat)","(pop 1)"])
        expected.append("sat" if yes else "unsat")
        changed.append("sat" if yes!=flip else "unsat")
    query("Remove the ambiguity at y=0","(and (= y 0) win)")
    query("Both weights zero","(and (= x 0) (= y 0) (= A B) (= B L))",True)
    query("A minus B","(not (= (- A B) (- (* 1262 x) (* 1282 y))))",flip=True)
    query("A minus L","(not (= (- A L) (- (* 748 y) (* 764 x))))",flip=True)
    query("Outside the interval","(and win (not interval))")
    query("Inside the interval","(and interval (not win))",flip=True)
    query("Equality with L","(not (= (= A L) (= (* 191 x) (* 187 y))))",flip=True)
    query("Equality with B","(not (= (= A B) (= (* 631 x) (* 641 y))))",flip=True)
    query("Lower endpoint","(and (= x 187) (= y 191) (= A L) (< A B))",True,True)
    query("Upper endpoint","(and (= x 641) (= y 631) (= A B) (< A L))",True,True)
    query("Totals","(and (= x 1) (= y 1) (= A 9812) (= B 9832) (= L 9828) win)",True,True)
    query("Means","(and (= x 9) (= y 10) (= A 96232) (= B 97694) (= L 95628) (< L A) (< L B))",True,True)
    query("Both choices of cheaper rule are strict somewhere","(and (> x 0) (> y 0) win)",True)
    query("A choice for lookup","(and (> x 0) (> y 0) (< L A) (< L B))",True)
    query("A choice for variation","(and (> x 0) (> y 0) (< B A) (< B L))",True)
    text="\n".join(commands)+"\n"
    need(text.count("(check-sat)")==len(expected)==len(changed)==15,"solver roster")
    return text,"\n".join(expected)+"\n","\n".join(changed)+"\n"


def mutate(text):
    old="(define-fun A2 () Real (+ (* 522 y) (* 44 y) (* 10 y)))"
    need(text.count(old)==1,"one reversal change")
    return text.replace(old,old.replace("(* 10 y)","(* 11 y)"))


if __name__=="__main__":
    script,_,_=render(json.loads(DATA.read_bytes()))
    print(script,end="")
