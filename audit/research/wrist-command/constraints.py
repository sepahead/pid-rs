"""Translate the projection and voltage envelope directly to integer constraints.

Each query asks for a counterexample or a specified witness. The solver result
is a second calculation. It supplies no independently checked proof object.
"""
from __future__ import annotations


def declaration(name, low, high):
    return (f"(declare-const {name} Int)\n"
            f"(assert (and (<= {low} {name}) (<= {name} {high})))")


def case(limited, formula, size, *, pair=None, missing=False, linked=False):
    # Use a common observation, two possible hidden groups and two clean states.
    # This translation does not use the two-test simplification or the decoder.
    data = [declaration("r" + field, 0, maximum)
            for field, maximum in zip("uvwqc", (50, 10, 10, 100, size-1), strict=True)]
    if pair is not None and len(pair) != 6:
        raise ValueError("specify both inputs and groups")
    for k in (1, 2):
        u, v, q, c, g = (f"{x}{k}" for x in "uvqcg")
        data.extend((declaration(u, 0, 50), declaration(v, 0, 5 if limited else 10),
                     declaration(g, 0, 4 if linked else 3)))
        if limited:
            data.append(f"(assert (<= (mod {u} 10) 5))")
        if pair is not None:
            for name, value in zip((u, v, g), pair[3*k-3:3*k], strict=True):
                data.append(f"(assert (= {name} {value}))")
        uncapped = f"(+ (- 50 {u}) (* 10 {v}))"
        data.append(f"(define-fun {q} () Int (ite (> {uncapped} 100) 100 {uncapped}))")
        data.append(f"(define-fun {c} () Int {formula.replace('@', q)})")
        labels = (u, v, v, q, c)
        groups = ("uv", "vw", "q", "c") + (("qc",) if linked else ())
        for i, group in enumerate(groups):
            kept = [f"(= r{name} {value})" for name, value in zip("uvwqc", labels, strict=True)
                    if name not in group and not (missing and name == "w")]
            data.append(f"(assert (=> (= {g} {i}) (and {' '.join(kept)})))")
    data.append("(assert (distinct q1 q2))")
    return "\n".join(data)


def charging(n):
    # Quantify intermediate upper bounds. 1000 * ceil(x/1000) <= x + 999
    # for integer x. The claimed spike would have to reach 15,000 microvolts.
    lines = ["(define-fun m0 () Int 0)"]
    for k in range(1, n+1):
        lines.append(f"(declare-const m{k} Int)")
        lines.append(f"(assert (<= (* 1000 m{k}) (+ (* 991 m{k-1}) 841999)))")
    lines.append(f"(assert (>= m{n} 15000))")
    return "\n".join(lines)


def spacing(right_closed):
    return "\n".join([
        *(declaration(f"t{k}", 1 if right_closed else 0, 200) for k in range(6)),
        *(f"(assert (>= (- t{k} t{k-1}) 40))" for k in range(1, 6)),
    ])


def problems():
    rank = "(- @ (* 4 (div (+ @ 9) 10)))"
    short = f"(mod {rank} 31)"
    cap = "(ite (= @ 100) 51 (mod @ 51))"
    yield "nineteen", "unsat", charging(19)
    yield "twenty", "sat", charging(20)
    yield "exclude-left", "unsat", spacing(True)
    yield "include-both", "sat", spacing(False)
    yield "broad-reserved", "unsat", case(False, cap, 52)
    yield "broad-raw-six", "sat", case(False, "(mod @ 64)", 64, pair=(14, 0, 2, 14, 7, 1))
    yield "broad-modulo", "sat", case(False, "(mod @ 51)", 51, pair=(1, 0, 2, 1, 6, 1))
    yield "limited-raw-six", "unsat", case(True, "(mod @ 64)", 64)
    yield "limited-raw-five", "sat", case(True, "(mod @ 32)", 32, pair=(0, 0, 0, 32, 0, 2))
    yield "limited-ranked", "unsat", case(True, short, 31)
    yield "limited-ranked-low-five", "unsat", case(True, f"(mod {rank} 32)", 32)
    yield "outside-limited", "sat", case(False, short, 31, pair=(1, 0, 2, 1, 6, 1))
    yield "missing-west", "sat", case(True, short, 31, missing=True)
    yield "missing-west-full", "unsat", case(True, rank, 61, missing=True)
    yield "joint-error", "sat", case(True, "@", 101, linked=True)
    yield "uncoded", "sat", case(True, "0", 1)
    yield "lost-endpoint", "sat", case(True, f"(mod {rank} 30)", 30, pair=(0, 0, 0, 50, 0, 2))


def render():
    lines = ["(set-logic QF_LIA)"]
    expected = []
    for name, result, problem in problems():
        lines.extend([f"; {name}", "(push 1)", problem, "(check-sat)", "(pop 1)"])
        expected.append(result)
    return "\n".join([*lines, "(exit)", ""]), "\n".join([*expected, ""])


if __name__ == "__main__":
    print(render()[0], end="")
