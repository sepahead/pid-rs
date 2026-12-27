"""Produce the fixed SMT-LIB cases, without running a solver."""
from itertools import product
from pathlib import Path
import sys


def expr(operator, *args):
    return "(" + " ".join((operator, *args)) + ")"


def either(items):
    values = tuple(items)
    return expr("or", *values) if len(values) > 1 else values[0] if values else "false"


def all_of(items):
    values = tuple(items)
    return expr("and", *values) if len(values) > 1 else values[0] if values else "true"


def total(items):
    values = tuple(items)
    return expr("+", *values) if len(values) > 1 else values[0] if values else "0"


def declare(kind, names):
    return [f"(declare-const {name} {kind})" for name in names]


def define(name, kind, value):
    return f"(define-fun {name} () {kind} {value})"


def case(logic, definitions, premises, claim):
    # First check that the premises have a model. Then look for a
    # counterexample. In the adverse cases we require a specific witness.
    lines = [f"(set-logic QF_{logic})", *definitions, *[f"(assert {p})" for p in premises],
             "(check-sat)", f"(assert (not {claim}))", "(check-sat)", "(exit)"]
    return ("\n".join(lines) + "\n").encode()


def families():
    # A and B have one Boolean indicator per subset, including the empty set.
    # Label 1 represents the first coordinate, 2 the second and 4 the third.
    idx = range(8)
    d = declare("Bool", [f"{family}{i}" for family in "ab" for i in idx])
    for family in "ab":
        for pattern in idx:
            term = either(f"{family}{i}" for i in idx if i & pattern == i)
            d.append(define(f"ok{family}{pattern}", "Bool", term))
        minimal = all_of(f"(not (and {family}{i} {family}{j}))"
                         for i in idx for j in idx if i != j and (i | j) == j)
        d.append(define("minimal" + family, "Bool", minimal))
    for src, dst in ("ab", "ba"):
        forward = all_of(
            expr("=>", f"{dst}{j}", either(f"{src}{i}" for i in idx if (i | j) == j)) for j in idx)
        inclusion = all_of(f"(=> ok{dst}{j} ok{src}{j})" for j in idx)
        d += [define(src + dst, "Bool", forward), define("implies" + src + dst, "Bool", inclusion)]
    same = all_of(f"(= a{i} b{i})" for i in idx)

    def at(a, b):
        return [f"(= {f}{j} {'true' if j in s else 'false'})"
                for f, s in (("a", a), ("b", b)) for j in idx]

    yield "order", case("UF", d, [], "(and (= ab impliesab) (= ba impliesba))")
    yield "minimal", case("UF", d, ["minimala", "minimalb", "ab", "ba"], same)
    yield "reverse", case("UF", d, at([1], [3]) + ["ab"], "impliesba")
    yield "nonminimal", case("UF", d, at([1], [1, 3]) + ["ab", "ba"], same)
    # If two sources are copies, only patterns 000, 011, 100, 111 can occur.
    yield "restricted", case("UF", d, at([1], [2]) +
                             [f"(= oka{j} okb{j})" for j in (0, 3, 4, 7)], "ab")


def radius():
    d = declare("Bool", ["x", "y", "z", "target"])
    d += [define("distance", "Int", "(+ (ite x 0 1) (ite y 0 1) (ite z 0 1))")]
    claims = []
    for f in range(3):
        patterns = []
        for i in range(1, 8):
            if i.bit_count() == 3 - f:
                patterns.append(all_of(v for j, v in enumerate("xyz") if i & (1 << j)))
        d.append(define(f"match{f}", "Bool", either(patterns)))
        claims += [f"(= match{f} (<= distance {f}))",
                   f"(= (and match{f} target) (and (<= distance {f}) target))"]
    yield "threshold", case("LIA", d, [], all_of(claims + ["(=> match0 match1)", "(=> match1 match2)"]))
    yield "strict", case("LIA", d, ["x", "y", "(not z)"], "(= match1 (< distance 1))")
    yield "lost-target", case("LIA", d, ["x", "y", "z", "(not target)"], "(= (and target match0) match0)")
    d = declare("Real", ["x", "joint", "pool"])
    p = ["(> x 0)", "(<= x joint)", "(<= joint pool)", "(<= pool 1)"]
    yield "tolerated", case("NRA", d, p, "(and (> pool 0) (>= joint (* x pool)))")
    # Mass x lies outside the matching event. All positive event mass has the wrong target.
    yield "uncovered", case("NRA", d, ["(= x (/ 1 4))", "(= joint 0)", "(= pool (/ 1 2))"],
                            "(>= joint (* x pool))")
    yield "empty-event", case("NRA", d, p[1:] + ["(= x 0)", "(= pool 0)"], "(> pool 0)")


def pair():
    # Invert any four cumulative terms. Only the reconstruction identity is needed here.
    d = declare("Real", ["bottom", "first", "second", "both"])
    d += [define(k, "Real", v) for k, v in [
        ("r", "bottom"), ("u", "(- first r)"), ("v", "(- second r)"),
        ("s", "(- both r u v)")]]
    claims = ["(= r bottom)", "(= (+ r u) first)", "(= (+ r v) second)", "(= (+ r u v s) both)"]
    yield "lower", case("LRA", d, [], all_of(claims))
    yield "negative", case("LRA", d, ["(= bottom 1)", "(= first 0)", "(= second 0)", "(= both 0)"],
                           "(>= v 0)")
    masks = ["p00", "p01", "p10", "p11"]
    d += declare("Real", masks)
    p = [f"(>= {x} 0)" for x in masks] + [f"(= {total(masks)} 1)"]
    for k, v in [
        ("a", "(+ p10 p11)"), ("b", "(+ p01 p11)"),
        ("full", "(+ (* p10 first) (* p01 second) (* p11 both))"),
        ("add2", "(- full (* a first))"), ("add1", "(- full (* b second))"),
        ("duplicate", "(* (- 1 a) b)")]:
        d.append(define(k, "Real", v))
    formulas = [
        "(= full (+ (* (+ p10 p01 p11) r) (* a u) (* b v) (* p11 s)))",
        "(= add2 (+ (* p01 r) (* b v) (* p11 s)))",
        "(= add1 (+ (* p10 r) (* a u) (* p11 s)))",
        "(= add2 (+ (* p01 second) (* p11 (- both first))))",
        "(= add1 (+ (* p10 first) (* p11 (- both second))))",
    ]
    yield "weights", case("NRA", d, p, all_of(formulas))
    specific = "(= add2 (* b (+ (* (- 1 a) r) v (* a s))))"
    yield "independent", case("NRA", d, p + ["(= p11 (* a b))"], specific)
    copies = ["(= bottom 1)", "(= first 1)", "(= second 1)", "(= both 1)"]
    yield "always", case("NRA", d, p + copies + ["(= p11 1)"], "(= full add2)")
    tied = p + copies + ["(= p00 (/ 1 2))", "(= p11 (/ 1 2))"]
    yield "tied", case("NRA", d, tied, "(and (= add2 0) (= duplicate (/ 1 4)))")
    yield "correlated", case("NRA", d, tied, specific)
    p += ["(= a (/ 4 5))", "(= b (/ 9 10))"]
    yield "range", case("NRA", d, p, "(and (>= p01 (/ 1 10)) (<= p01 (/ 1 5)))")
    for name, value, rest in (("minimum", 1, (1, 0, 8)), ("maximum", 2, (0, 1, 7))):
        q = p + copies + [f"(= p01 (/ {value} 10))"]
        claim = all_of(f"(= {k} (/ {v} 10))" for k, v in zip(["p00", "add2", "p10", "p11"],
                                                            [rest[0], value, *rest[1:]], strict=True))
        yield name, case("NRA", d, q, claim)
    yield "interior", case("NRA", d, p + copies + ["(= p11 (* a b))"],
                           "(and (= add2 (/ 9 50)) (= p00 (/ 1 50)) (= p10 (/ 4 50)) (= p11 (/ 36 50)))")
    yield "outside", case("NRA", d, p, "(not (= p01 (/ 1 4)))")


def observations():
    # Build the actual pool, target and joint counts for every query.
    bits = ("false", "true")
    for title in ("xor", "copy"):
        d, checks = [], []
        outcomes = list(product(bits, bits)) if title == "xor" else [(z, z) for z in bits]
        for j, (x, y) in enumerate(outcomes):
            d += [define(f"x{j}", "Bool", x), define(f"y{j}", "Bool", y),
                  define(f"t{j}", "Bool", f"(xor x{j} y{j})" if title == "xor" else f"y{j}")]
        for k in range(len(outcomes)):
            n = len(outcomes)
            for op in ("or", "and"):
                events = [f"({op} (= x{i} x{k}) (= y{i} y{k}))" for i in range(n)]
                targets = [f"(= t{i} t{k})" for i in range(n)]
                joints = [f"(and {a} {b})" for a, b in zip(events, targets, strict=True)]
                prefix = f"{op}{k}"
                for v, cond in zip("etj", [events, targets, joints], strict=True):
                    d.append(define(v + prefix, "Int", total(f"(ite {c} 1 0)" for c in cond)))
                h = 3 if title == "xor" and op == "or" else 1
                checks += [f"(= e{prefix} {h})", f"(= t{prefix} {n // 2})", f"(= j{prefix} 1)",
                           f"(= (* {h} {n} j{prefix}) (* 2 e{prefix} t{prefix}))"]
        yield title, case("NIA", d, [], all_of(checks))
        if title == "xor":
            yield "intersection", case("LIA", d, [], "(= eor0 eand0)")


def posterior():
    # Only the mask is visible at baseline. The new predictor also sees
    # the target exactly when the second bit is true.
    bits = ("false", "true")
    points = list(product(bits, repeat=3))
    d, tests, marginals = [], [], []
    for i, (y, u, v) in enumerate(points):
        d += [define(var + str(i), "Bool", val) for var, val in zip("yuv", (y, u, v), strict=True)]
        d.append(define(f"w{i}", "Bool", f"(xor u{i} y{i})"))
    for v in ("v", "w"):
        for l, r in (("y", "u"), ("y", v), ("u", v)):
            for a, b in product(bits, repeat=2):
                count = total(f"(ite (and (= {l}{i} {a}) (= {r}{i} {b})) 1 0)" for i in range(8))
                marginals.append(f"(= {count} 2)")
        for mode, factor in (("base", 256), ("extra", 16)):
            prefix = v + mode
            for i in range(8):
                for out in ("obs", "hit"):
                    matches = []
                    for j in range(8):
                        match = [f"(= u{i} u{j})", f"(= {v}{i} {v}{j})"]
                        if mode == "extra":
                            match.append(f"(=> {v}{i} (= y{i} y{j}))")
                        if out == "hit":
                            match.append(f"(= y{i} y{j})")
                        matches.append(f"(ite {all_of(match)} 1 0)")
                    symbol = prefix + out + str(i)
                    d.append(define(symbol, "Int", total(matches)))
                    tests.append(f"(> {symbol} 0)")
            for out in ("hit", "obs"):
                prod = expr("*", *(prefix + out + str(i) for i in range(8)))
                d.append(define(prefix + out, "Int", prod))
            tests.append(f"(= (* {factor if v == 'v' else 1} {prefix}hit) {prefix}obs)")
    yield "posterior", case("NIA", d, [], all_of(marginals + tests))
    # Equal pairwise marginals and equal mask tables do not imply equal posterior scores.
    yield "pairwise", case("NIA", d, marginals,
                           "(= (* vbasehit wbaseobs) (* wbasehit vbaseobs))")


def generate():
    for suite in (families, radius, pair, observations, posterior):
        yield from suite()


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir()
    for name, formula in generate():
        with (out / (name + ".smt2")).open("xb") as file:
            file.write(formula)
