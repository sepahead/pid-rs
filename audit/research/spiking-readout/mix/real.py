"""Check conditional prices over the nonnegative reals. All linear implications use full count totals."""
from __future__ import annotations

# Columns are miss, extra, reversal. Rows are no gap, sensor gap and controller gap.
COUNTS = {
    "A": ((542,60,26),(482,58,12),(522,44,10)),
    "B": ((626,0,0),(572,8,0),(612,6,0)),
    "L": ((484,98,12),(434,86,10),(454,68,8)),
}
VARS = "abcmfruvw"
KEY = "(define-fun A3 () Real (+ (* 522 u) (* 44 v) (* 10 w)))"
OTHER = KEY.replace("10 w","11 w")


def render():
    lines=["(set-logic QF_LRA)"]
    for var in VARS:
        lines.extend([f"(declare-const {var} Real)",f"(assert (>= {var} 0))"])
    for rule,rows in COUNTS.items():
        for k,values in enumerate(rows):
            terms=" ".join(f"(* {n} {v})" for n,v in zip(values,VARS[3*k:3*k+3],strict=True))
            lines.append(f"(define-fun {rule}{k+1} () Real (+ {terms}))")
        lines.append(f"(define-fun {rule} () Real (+ {rule}1 {rule}2 {rule}3))")
    lines.extend([
        "(define-fun cheaper () Bool (and (< A B) (< A L)))",
        "(define-fun weak () Bool (and (<= A B) (<= A L)))",
        "(define-fun tie () Bool (and (= A B) (= A L)))",
        "(define-fun first () Bool (< (+ (* 110 f) (* 288 r)) (* 270 m)))",
        "(define-fun second () Bool (< (+ (* 274 f) (* 432 r)) (* 594 m)))",
        "(define-fun possible () Bool (and first second))",
        "(define-fun X () Real (- A2 B2))",
        "(define-fun Y () Real (- A2 L2))",
        "(define-fun oracle () Real (+ (ite (< B2 L2) B2 L2) "
        "(ite (< (+ B1 B3) (+ L1 L3)) (+ B1 B3) (+ L1 L3))))",
        "(define-fun noOther () Bool (= (+ a b c u v w) 0))",
        "(define-fun sensorOnly () Bool (and (< A2 B2) (< A2 L2)))",
        "(define-fun low () Bool (< (* 109 r) (* 30 m)))",
        "(define-fun edge () Bool (and (= (+ a c f u v w) 0) (= (* 16 r) (* 15 m)) (= (* 16 b) (* 21 m))))",
        "(define-fun enough () Bool (>= (* 16 r) (* 15 m)))",
        "(define-fun extra () Bool (and (>= (* 55 c) (* 28 b)) (>= (* 55 r) (* 28 f)) "
        "(>= (* 55 w) (* 28 v))))",
    ])
    answers=[]

    def query(label,claim,answer="unsat"):
        lines.extend(["; "+label,"(push 1)","(assert "+claim+")","(check-sat)","(pop 1)"])
        answers.append(answer)

    def inputs(prices):
        conditions=" ".join(f"(= {key} {price})" for key,price in zip(VARS,prices,strict=True))
        return f"(and {conditions})"

    # Check each contrast and both sides of the weak-win boundary.
    query("Sensitivity to an extra reversal", "(not (= A3 (+ (* 522 u) (* 44 v) (* 10 w))))")
    query("19 and 30",
          "(not (= (+ (* 19 (- A B)) (* 30 (- A L))) "
          "(+ (* 144 a) (* 914 c) (- (* 270 m)) (* 110 f) (* 288 r) (* 330 u) (* 2 v) (* 250 w))))")
    query("29 and 42",
          "(not (= (+ (* 29 (- A B)) (* 42 (- A L))) "
          "(+ (* 144 b) (* 1342 c) (- (* 594 m)) (* 274 f) (* 432 r) (* 246 u) (* 94 v) (* 374 w))))")
    query("8 and 15",
          "(not (= (+ (* 8 (- A B)) (* 15 (- A L))) "
          "(+ (* 198 a) (- (* 90 b)) (* 418 c) (- (* 20 f)) (* 126 r) "
          "(* 300 u) (- (* 56 v)) (* 110 w))))")
    query("Necessary pair", "(and cheaper (not possible))")
    query("First inequality is needed", "(and second (not first))","sat")
    query("Second inequality is needed", "(and first (not second))","sat")
    query("Clean misses only",
          "(and possible (>= X 0) (= (+ b c u v w) 0) (= (* 9744 a) (- (* 58 X) (* 84 Y))) (not cheaper))")
    query("Clean extras only",
          "(and possible (>= Y 0) (= (+ a c u v w) 0) (= (* 4560 b) (- (* 60 Y) (* 38 X))) (not cheaper))")
    query("Sensor alone", "(and possible (< X 0) (< Y 0) noOther (not cheaper))")
    query("No missing case", "(and possible (>= X 0) (>= Y 0))")
    query("Weak optimum only on the edge", "(and enough (xor weak edge))")
    query("Three-way equality", "(and edge (not tie))")
    query("Nonzero equality", "(and edge (> m 0) tie)","sat")
    query("The miss bound is sharp",
          "(and (= (+ a c f u v w) 0) (= (* 16 b) (* 21 m)) (xor cheaper (not enough)))")
    query("Extra price restriction", "(and extra cheaper)")
    query("The extra price bound is sharp",
          "(and (= (+ a b c f r u) 0) (= (* 165 m) (* 79 v)) (xor cheaper (< (* 55 w) (* 28 v))))")
    query("Status known", "(and (< A oracle) (not (and sensorOnly low)))")
    query("Status known and common prices, sensor only",
          "(and noOther (= (* 109 f) (* 189 m)) (xor (< A oracle) low))")
    query("Status known, win is possible", "(and noOther (< A oracle))","sat")
    query("All positive", "(and cheaper "+" ".join(f"(> {v} 0)" for v in VARS)+")","sat")
    query("Failed example", "(and "+inputs((1,28,1,20,1,10,1,1,1))+" cheaper)")
    query("Strict positive example", "(and "+inputs((1,22,1,15,1,5,1,1,1))+
          " cheaper (= A 9812) (= B 9832) (= L 9828) (= oracle 7890))","sat")
    query("Near equality", "(and "+inputs((1,278,1,210,1,189,1,1,1))+
          " cheaper (= A 121370) (= B 121372) (= L 121386))","sat")
    query("Zero prices", "(and (= (+ a b c m f r u v w) 0) tie)","sat")
    script="\n".join(lines)+"\n"
    if script.count(KEY)!=1 or len(answers)!=25:
        raise ValueError("solver question list")
    return script,"\n".join(answers)+"\n"
