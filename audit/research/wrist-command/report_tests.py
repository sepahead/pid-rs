"""Audit ambiguity for every in-range report. No use of the study's fault generator."""
from collections import Counter
from decimal import Decimal, localcontext
import json
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from boundary import Partial, audit
from decision import (Decoder, GROUPS, SURVIVE, encoders, inject, intersects, points,
                      records, rust_check, score, unique)


def expect(ok, name):
    if not ok:
        raise ValueError(name)


def fail(reason, function, *args):
    try:
        function(*args)
    except ValueError as ex:
        expect(str(ex) == reason, (reason, str(ex)))
    else:
        raise ValueError("missed " + reason)


def buffer(rows):
    temp = []
    for row in rows:
        temp[:] = row
        yield temp


def controls():
    small = [(0, 0, 0, 50), (1, 0, 0, 49)]
    with_label = [(*r, 0) for r in small]
    challenge = (1, 0, 0, 50)
    expected = score(with_label, SURVIVE)
    for way in (list, tuple, iter, reversed, set, buffer):
        four = Partial(way(small))
        five = Decoder(way(with_label), 1)
        expect(four.options(challenge) == {49, 50} and four.choose(challenge) is None,
               "lost answer without label")
        expect(five.candidates((*challenge, 0)) == {49, 50}, "lost answer with label")
        fail("ambiguous", five.recover, (*challenge, 0))
        for row in small:
            expect(four.choose(row) == five.recover((*row, 0)) == row[3], "clean result")
        expect(not unique(way(with_label), iter([(0,), (1,)])), "empty second index")
        expect(not intersects(way(with_label), iter(GROUPS)), "pair of faults")
        expect(score(way(with_label), iter(SURVIVE)) == expected, "score")
        expect(sum(x["tried"] for x in inject(way(with_label), 1).values()) == 1568, "assignments")
        fail("empty design", Partial, way([]))
        fail("empty design", Decoder, way([]), 1)
        fail("empty design", unique, way([]), SURVIVE)
    # Duplicates preserve possible answers, but not empirical weights.
    expect(Partial(iter(small*2)).choose(challenge) is None, "repeated")
    repeated = [*with_label, with_label[0]]
    expect(score(iter(repeated), SURVIVE) == score(repeated, SURVIVE) != expected, "lost weight")
    expect(not unique(with_label, [()]) and unique(with_label[:1], [()]), "empty intersection")
    fail("no groups", unique, with_label, iter([]))
    fail("no groups", intersects, with_label, iter([]))
    fail("no groups", score, with_label, iter([]))
    fail("group", unique, with_label, [(False,)])
    fail("group", intersects, with_label, [(5,)])
    for number in (True, 1.0, -1, 0):
        fail("symbols", Decoder, with_label, number)
    for row in ((1, 0, 0, 50), (1, 0, 1, 49), (51, 1, 1, 9), (50, 11, 11, 100)):
        fail("model", Partial, iter([row]))
        fail("model", Decoder, iter([(*row, 0)]), 1)
    fail("model", Decoder, [(1, 0, 0, 49, 1)], 1)
    fail("label", Decoder, [*with_label, (0, 0, 0, 50, 1)], 2)
    fail("row", Partial, [small[0][:3]])
    fail("row", Decoder, [small[0]], 1)
    fail("unattainable", four.choose, (0, 1, 0, 1))
    fail("unattainable", five.recover, (0, 1, 0, 1, 0))
    fail("field", four.choose, challenge[:3])
    fail("field", five.candidates, challenge)
    changed = 0
    for i, size in enumerate((51, 11, 11, 101, 1)):
        for bad in (False, None, -1, 0.0, size):
            row = list(with_label[0])
            row[i] = bad
            fail("field", five.candidates, tuple(row))
            fail("field", five.recover, tuple(row))
            if i < 4:
                fail("field", four.choose, tuple(row[:4]))
            reason = "model" if type(bad) is int and bad >= 0 else "row"
            fail(reason, Decoder, iter([tuple(row)]), 1)
            if i < 4:
                fail(reason, Partial, iter([row[:4]]))
            changed += 1
    expect(changed == 25, "missing bad field")
    units = {"both": four}
    names = ("both",)
    fail("decoder roster", audit, small, "all", units, 1568, ("both", "second"))
    fail("empty audit", audit, small, "all", {}, 1568, names)
    fail("empty audit", audit, small, "all", units, 0, names)
    fail("duplicate policy", audit, small, "all", {"agreement": four}, 1568, ("agreement",))
    fail("wrong support", audit, small[:1], "all", units, 784, names)
    fail("missing clean pair", audit, small, "all", {"one": Partial(small[:1])}, 1568, ("one",))
    expect(audit(iter(small), "all", units, 1568, names) ==
           audit(small, "all", units, 1568, names), "audit reuse")


def specific_cases():
    pair = list(records([(0, 0), (0, 1)], lambda q: 0))
    expect(not intersects(pair, iter(GROUPS)), "inner iteration")
    x = list(records([(0, 0), (32, 0)], lambda q: q % 32))
    stable = score(x, ((3,), (0, 1)))
    expect(score(x, ((3,), iter((0, 1)))) == stable and Decimal(stable["loss"]) == 0,
           "lost group fields")
    limited = points("limited", [])
    rows = list(records(limited, lambda q: q % 32))
    for seq in (iter(rows), records(limited, lambda q: q % 32), filter(lambda _: True, rows)):
        low = Decoder(seq, 32)
        report = (32, 0, 0, 50, 18)
        expect(low.candidates(report) == {18, 50}, "five bits")
        fail("ambiguous", low.recover, report)
    small = Partial((r[:4] for r in rows))
    large = Partial((r[:4] for r in records(points("broad", []), lambda q: 0)))
    expect(small.choose((32, 0, 0, 50)) is None, "lost partial explanation")
    fail("unattainable", small.choose, (1, 6, 0, 100))
    fail("unattainable", small.choose, (0, 1, 0, 1))
    expect(large.choose((1, 6, 0, 100)) == 100, "broad agreement")
    fail("model", inject, [(0, 0, 0, 50, 1)], 1)
    pair = list(records([(0, 0), (1, 0)], lambda q: 0))
    original = Decoder.recover
    seen = []

    def damaged(self, r):
        if r == (0, 0, 0, 50, 30) or r == (1, 0, 0, 50, 0):
            seen.append(r)
            return 49
        return original(self, r)

    ranked = list(records(limited, encoders("limited")["rank31"][1]))
    try:
        Decoder.recover = damaged
        fail("wrong recovery", inject, ranked, 31)
        fail("missed ambiguous", inject, pair, 1)
    finally:
        Decoder.recover = original
    expect(seen == [(0, 0, 0, 50, 30), (1, 0, 0, 50, 0)] and
           Decoder(ranked, 31).recover(seen[0]) == 50, "inactive recovery test")
    fail("ambiguous", Decoder(pair, 1).recover, seen[1])


def numeric_controls():
    reference = json.loads((HERE / "results.json").read_bytes())
    text = (HERE / "Rust.txt").read_text(encoding="ascii")
    fail("Rust comparison roster", rust_check, "", {k: {"codes": {}} for k in reference})
    first, rest = text.split("\n", 1)
    fields = first.split()
    expect(fields[:3] == ["561", "absent", "false"], "Rust input")
    baseline = Decimal(reference["broad"]["codes"]["absent"]["two_clean_reports"]["informative"])
    for delta in ("0", "1e-10", "-1e-10", "1.00001e-10", "-1.00001e-10"):
        with localcontext() as ctx:
            ctx.prec = 60
            fields[4] = str(baseline + Decimal(delta))
        trial = " ".join(fields) + "\n" + rest
        for precision in (4, 28, 60):
            with localcontext() as ctx:
                ctx.prec = precision
                if "1.00001" in delta:
                    fail("Rust log comparison", rust_check, trial, reference)
                else:
                    rust_check(trial, reference)


def exhaustive(narrow):
    # Derive the support without using either construction in the study.
    us = (list(range(51)) if not narrow else
          [u for u in range(51) if u % 10 < 6])
    rows = [(u, v, v, min(100, 50-u+10*v)) for u in us for v in range(6 if narrow else 11)]
    # For every replacement, mark the original request in a 101-bit integer.
    marks = {}

    def add(r, flag):
        marks[r] = marks.get(r, 0) | flag

    for u, v, w, q in rows:
        bit = 1 << q
        for a, b in product(range(51), range(11)):
            add((a, b, w, q), bit)
        for b, c in product(range(11), repeat=2):
            add((u, b, c, q), bit)
        for d in range(101):
            add((u, v, w, d), bit)
        add((u, v, w, q), bit)
    # Exercise both original defects with single-pass inputs.
    four = Partial(iter(rows))
    five = Decoder(((*r, 0) for r in rows), 1)
    counts = Counter()
    for r in product(range(51), range(11), range(11), range(101)):
        answer = marks.get(r, 0)
        n = answer.bit_count()
        counts[n] += 1
        four_options = four.options(r)
        five_options = five.candidates((*r, 0))
        expect(four_options == five_options and sum(1 << x for x in four_options) == answer,
               ("options", r))
        if n == 0:
            fail("unattainable", four.choose, r)
            fail("unattainable", five.recover, (*r, 0))
        elif n == 1:
            expect(four.choose(r) == five.recover((*r, 0)) == answer.bit_length()-1, ("unique", r))
        else:
            expect(n == 2 and four.choose(r) is None, ("refuse", r))
            fail("ambiguous", five.recover, (*r, 0))
    expect(sum(counts.values()) == 623271 and set(counts) == {0, 1, 2}, "reports")
    expected = (186, 131796, 6000) if narrow else (561, 294821, 23255)
    expect((len(rows), len(marks), counts[2]) == expected, "coverage")
    return " ".join(map(str, (len(rows), counts[0], counts[1], counts[2])))


if __name__ == "__main__":
    expect(sha256((HERE/"iterator-plan.md").read_bytes()).hexdigest() ==
           "b0e1c7e2ab977b6b21369ebc7c1c9caf041b0033e0d5cbab80b5d74cee0ab825", "plan")
    for name, digest in [
        ("numeric-plan.md", "ee4a36e0755411e69e3eedc3fecdbceae6ff9ff1d11788677a9477faa76a2471"),
        ("return-plan.md", "eb5afed84597ef66f904c2e5731316ea5fe448065e3f5d2bb3a1bce4de378239"),
    ]:
        expect(sha256((HERE/name).read_bytes()).hexdigest() == digest, "supplement")
    controls()
    specific_cases()
    numeric_controls()
    for limited in (True, False):
        print(exhaustive(limited))
