"""Generate a linear real arithmetic check from the three error matrices per condition."""
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def render():
    blocks = json.loads((HERE.parent/"results/metrics.json").read_bytes())["evaluation"]
    parts = ["(set-logic QF_LRA)", *[f"(declare-const {x} Real)" for x in "mfr"],
             "(assert (and (>= m 0) (>= f 0) (>= r 0)))"]
    answers = []

    def ask(goal, sat):
        parts.extend(["(push 1)", "(assert "+goal+")", "(check-sat)", "(pop 1)"])
        answers.append("sat" if sat else "unsat")

    for name in ("clean","drop","mask"):
        for symbol,key in zip("abl",("bound","variation","pair"),strict=True):
            cells = blocks[name]["matched"]["scores"][key]["matrix"]
            miss = cells[1][0] + cells[1][2]
            extra = cells[0][1] + cells[2][1]
            reverse = cells[0][2] + cells[2][0]
            term = f"(+ (* {miss} m) (* {extra} f) (* {reverse} r))"
            parts.append(f"(define-fun {symbol}{name} () Real {term})")
        a,b,lookup = [s+name for s in "abl"]
        domain = "(and (> (+ m f r) 0) (>= r m))"
        compare = f"(+ (* 7 {b}) (* 11 {lookup}))"
        win = f"(and (< {a} {b}) (< {a} {lookup}))"
        ask(f"(and {domain} (>= {compare} (* 18 {a})))",False)
        ask(f"(and (= m 1) (= f 1) (= r 1) (< {compare} (* 18 {a})))",True)
        # With one unit for missed and opposite, the verified margins are 386, 4 and 210.
        delta = {"clean":386,"drop":4,"mask":210}[name]
        ask(f"(and (= m 1) (= f 0) (= r 1) (>= (+ {compare} {delta}) (* 18 {a})))",True)
        ask(f"(and (= m 0) (= f 0) (= r 0) (>= {compare} (* 18 {a})))",True)
        ask(win if name!="drop" else f"(and {win} (>= (* 109 r) (* 30 m)))",False)
    ask("(and (= m 8) (= f 14) (= r 1) (= adrop 4680) (= bdrop 4688) (= ldrop 4686))",True)
    ask("(and (= m 109) (= f 189) (= r 30) (= adrop bdrop) (= bdrop ldrop))",True)
    ask("(and (> (+ m f r) 0) (> r 0) (< r m) (>= (+ (* 7 bdrop) (* 11 ldrop)) (* 18 adrop)))",True)
    ask("(xor (and (< adrop bdrop) (< adrop ldrop)) "
        "(and (< (+ (* 48 m) (* 2 r)) (* 28 f)) (< (+ (* 50 f) (* 12 r)) (* 90 m))))",False)
    parts.append("(exit)")
    return "\n".join(parts)+"\n","\n".join(answers)+"\n"


if __name__=="__main__":
    body,expectation = render()
    for path,text in (("costs.smt2",body),("answers.txt",expectation)):
        if (HERE/path).read_bytes() != text.encode("ascii"):
            raise ValueError(path)
