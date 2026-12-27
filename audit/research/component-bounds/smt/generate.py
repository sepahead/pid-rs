"""Generate one checked real-arithmetic question per file."""
from fractions import Fraction


def case(name, symbols, premises, test, *, witness=False):
    lines = ["(set-logic QF_NRA)"]
    lines.extend(f"(declare-const {x} Real)" for x in symbols.split())
    lines.extend(f"(assert {p})" for p in premises)
    goal = test if witness else "(not " + test + ")"
    lines.extend(("(check-sat)", f"(assert {goal})", "(check-sat)", "(exit)", ""))
    return name, "\n".join(lines).encode()


def ratio(x):
    x = Fraction(x)
    return f"(/ {x.numerator} {x.denominator})"


def series(n):
    z = Fraction(1, 3)
    start = sum(z**(2*i+1)/(2*i+1) for i in range(n))
    cap = z**(2*n+1)/((2*n+1)*(1-z*z))
    return start, cap


def primitive(x):
    return f"""(+
  (* (+ a (/ (* b v) 2) (/ (* d m) 24)) {x})
  (/ (* (+ (/ b 2) (/ (* d v) 4)) {x} {x} {x}) 3)
  (/ (* d {x} {x} {x} {x} {x}) 120))"""


def second(x):
    return f"""(+
  (/ (* (+ a (/ (* b v) 2) (/ (* d m) 24)) {x} {x}) 2)
  (/ (* (+ (/ b 2) (/ (* d v) 4)) {x} {x} {x} {x}) 12)
  (/ (* d {x} {x} {x} {x} {x} {x}) 720))"""


def generate():
    interior = ["(> a 0)", "(< a 1)", "(> b (* a a))", "(< b a)"]
    den = "(+ (- 1 (* 2 a)) b)"
    yield case("domain", "a b", interior,
               f"(and (> b 0) (> (- 1 a) 0) (> {den} 0) (> (- a b) 0))")
    yield case("order", "a b", interior,
               "(and (< (- a b) (* a (- 1 a))) (< (* a a) b) (< b a))")
    yield case("left", "a b p w", interior + ["(= (* p a) b)", "(= (* w b) (* a a))"],
               "(and (= (* w p) a) (= (* w p p) b) (> w 0) (< w 1))")
    yield case("right", "a b", interior, f"""
(and (= (+ (* (- 1 a) (- a b)) (- b (* a a))) (* a {den}))
     (= (+ (* (- a b) (- a b)) (- b (* a a))) (* b {den}))
     (< (* (- 1 a) (- 1 a)) {den}))""".strip())
    yield case("residual", "x p j", ["(>= x 0)", "(<= x 1)", "(>= j 0)"],
               "(and (>= (* (- x p) (- x p) x j) 0) (<= (* (- x p) (- x p) (- x 1) j) 0))")
    yield case("cross", "x y t", ["(>= x 0)", "(>= y 0)", "(>= t (+ (* x x) (* y y)))"],
               "(<= (* x x y y) (* t x y))")
    yield case("moments", "t u s", ["(> t 0)", "(> s t)", "(< u (* t t))",
               "(<= (- (* t t) u) (* t (- s t)))"],
               "(and (> (- (* 5 t t) (* 2 u)) (* 3 t t)) (< (- (* 5 t t) (* 2 u)) (* 3 s t)))")
    yield case("convert", "t u", [], """
(= (* 5 16 (- (* 3 (/ t 12) (/ t 12)) (/ u 120))) (/ (- (* 5 t t) (* 2 u)) 3))""".strip())
    yield case("insertion", "v u w", [], """
(= (- (* 3 (+ v (/ (* w w) 12)) (+ v (/ (* w w) 12))) (/ (+ u (* w w w w)) 120))
   (+ (- (* 3 v v) (/ u 120)) (/ (* v w w) 2) (/ (* w w w w) 80)))""".strip())
    yield case("recurrence", "x e o", [], """
(and (= (* (+ 1 x) (+ e (* x o))) (+ e (* x x o) (* x (+ e o))))
     (= (* (- 1 x) (- e (* x o))) (- (+ e (* x x o)) (* x (+ e o)))))""".strip())
    yield case("factor", "k h t", ["(>= k 1)", "(<= h 1)", "(<= (* 2 k h) (+ k 2))",
               "(>= t 0)", "(<= t 1)"], "(<= (* k h (+ 1 t)) (+ k (* 2 t)))")
    yield case("switch", "x y t c b d", [],
               "(= (- (+ x (* b d d (+ y (* c d d (+ 1 t))))) (+ x (* b d d)))"
               " (* b d d (- (* c d d (+ 1 t)) (- 1 y))))")
    yield case("square", "u x y", [],
               "(= (- (* (+ u x) (+ u y)) (* u (+ u x y))) (* x y))")
    yield case("cubic", "u x y z", [], """
(= (- (* (+ u x) (+ u y) (+ u z) (+ u x y z))
      (* u (+ u x y) (+ u x z) (+ u y z))) (* 2 x y z (+ u (/ (+ x y z) 2))))""".strip())
    yield case("denominator", "x y z t", [], """
(= (* (- t x) (- t y) (- t z))
   (- (+ (* (- t x y z) t t) (* (+ (* x y) (* y z) (* x z)) t)) (* x y z)))""".strip())
    vp = "(+ v (/ (* w w) 12))"
    mp = "(+ m (/ (* v w w) 2) (/ (* w w w w) 80))"
    lo, hi = "(- x (/ w 2))", "(+ x (/ w 2))"
    rhs = f"(+ a (/ (* b (+ (* x x) {vp})) 2) (/ (* d (+ (* x x x x) (* 6 x x {vp}) {mp})) 24))"
    yield case("first", "a b d v m w x", [],
               f"(= (- {primitive(hi)} {primitive(lo)}) (* w {rhs}))")
    updated = (f"(+ (* (+ a (/ (* b {vp}) 2) (/ (* d {mp}) 24)) x)"
               f" (/ (* (+ (/ b 2) (/ (* d {vp}) 4)) x x x) 3) (/ (* d x x x x x) 120))")
    yield case("second", "a b d v m w x", [],
               f"(= (- {second(hi)} {second(lo)}) (* w {updated}))")
    yield case("signed", "a b c d x y", ["(<= a x)", "(<= x b)", "(<= c y)", "(<= y d)"],
               "(and (<= (- a d) (- x y)) (<= (- x y) (- b c)))")
    for n, bound, tag in [(2, Fraction(1, 100), "percent"), (5, Fraction(4, 10**6), "ppm")]:
        yield case(tag, "z", ["(>= z 0)", "(<= (* 3 z) 1)"],
                   "(<= (* " + " ".join(["z"] * (2*n+1)) + ") "
                   f"(* 2 {ratio(bound)} z {2*n+1} (- 1 (* z z))))")
    # Adverse examples. Each first-stage model must also satisfy the violation.
    yield case("unsupported", "x", ["(= x 0)"], "(not (> x 0))", witness=True)
    yield case("scale", "x v", ["(= x 1)", "(= v (/ 1 3))"],
               "(and (= (* 3 v) (* x x)) (not (= v (* x x))))", witness=True)
    yield case("equal-axes", "u w", ["(= u 1)", "(= w 1)"],
               "(not (= (* (+ u w) (+ u w)) (* (+ u w) (+ u w w))))", witness=True)
    yield case("repeated", "p x j", ["(= p 1)", "(= x p)", "(= j 1)"],
               "(= (* (- x p) (- x p) x j) 0)", witness=True)
    yield case("reverse", "x y", ["(= x 2)", "(= y 3)"],
               "(not (<= (- x 1) (- x y)))", witness=True)
    yield case("touch", "v", ["(= v 0)"], "(not (< v 0))", witness=True)
    # Symmetric offsets at +/-1/4 with masses 1/6 and zero with mass 2/3.
    yield case("nonuniform", "v m d", ["(= v (/ 1 48))", "(= m (/ 1 768))", "(= d 6)"],
               "(and (= m (* 3 v v)) (< (+ (/ 1 7) (* v d d)) 1) (> (* 12 m d d) (* 24 v)))",
               witness=True)
    yield case("wrong-fourth", "v w", ["(= v (/ 1 12))", "(= w 1)"],
               "(not (= (+ (/ 2 80) (/ (* v w w) 2)) (/ 2 80)))", witness=True)
    yield case("wrong-cubic", "u x y z", ["(= u 1)", "(= x 1)", "(= y 1)", "(= z 1)"],
               "(not (= (- (* (+ u x) (+ u y) (+ u z) (+ u x y z))"
               " (* u (+ u x y) (+ u x z) (+ u y z))) (* 2 x y z)))", witness=True)
    yield case("reversal", "u v", ["(= u (/ 76 9))", "(= v (+ (/ 44 81) (* (/ 32 3) (+ 1 (/ 1 15625)))))"],
               "(and (> v u) (> u 4) (< v (/ 1772 81)))", witness=True)
    for n, bound, tag in [(1, Fraction(1, 100), "one"), (4, Fraction(4, 10**6), "four")]:
        lower, cap = series(n)
        yield case(tag, "l h", [f"(= l {ratio(lower)})", f"(= h {ratio(cap)})"],
                   f"(> h (* 2 {ratio(bound)} l))", witness=True)
