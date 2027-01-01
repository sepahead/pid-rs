"""Recount all binary tables of one to three rows for two and three inputs.

The explicit position groups below choose rows without using integer masks.
The comparison reads the study program in the same interpreter. Both routes
operate on the same law. This test makes no sampling or simulation claim.
"""

import runpy
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb, prod
from pathlib import Path


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


# A, B and C denote the first, second and third input. A string of
# letters requires all its positions. A tuple of strings permits any.
TWO = {
    (1,): ("A",),
    (2,): ("B",),
    (3,): ("AB",),
    (1, 2): ("A", "B"),
}
THREE = {
    **TWO,
    (4,): ("C",),
    (5,): ("AC",),
    (6,): ("BC",),
    (7,): ("ABC",),
    (1, 4): ("A", "C"),
    (1, 6): ("A", "BC"),
    (2, 4): ("B", "C"),
    (2, 5): ("B", "AC"),
    (3, 4): ("AB", "C"),
    (3, 5): ("AB", "AC"),
    (3, 6): ("AB", "BC"),
    (5, 6): ("AC", "BC"),
    (1, 2, 4): ("A", "B", "C"),
    (3, 5, 6): ("AB", "AC", "BC"),
}


def valid_inputs(n, premise, conclusion):
    require(type(n) is int and n in (2, 3), "source count")
    for groups in (premise, conclusion):
        require(
            type(groups) is tuple
            and 1 <= len(groups) <= n
            and all(type(g) is str and 1 <= len(g) <= n for g in groups)
            and groups in (TWO if n == 2 else THREE).values(),
            "allowed groups",
        )


def explain(n, premise, conclusion):
    """Does every agreement pattern matching the premise also match the conclusion?"""
    valid_inputs(n, premise, conclusion)
    choices = []
    for group in premise:
        for candidate in conclusion:
            if set(candidate) <= set(group):
                choices.append(candidate)
                break
        else:
            # Just these inputs agree. The premise holds and the conclusion fails.
            return "miss", group
    return "covers", tuple(choices)


def validate(n, premise, conclusion, record):
    """Read the reason directly. A valid answer need not be the first one found."""
    valid_inputs(n, premise, conclusion)
    require(type(record) is tuple and len(record) == 2 and type(record[0]) is str, "record")
    verdict, evidence = record
    if verdict == "covers":
        require(type(evidence) is tuple and len(evidence) == len(premise), "choice count")
        for group, choice in zip(premise, evidence, strict=True):
            require(type(choice) is str and choice in conclusion, "choice membership")
            require(all(c in group for c in choice), "choice inclusion")
    else:
        require(verdict == "miss", "unknown verdict")
        require(
            type(evidence) is str
            and len(evidence) <= n
            and evidence == "".join(c for c in "ABC"[:n] if c in evidence),
            "pattern",
        )

        def accepts(groups):
            return any(all(c in evidence for c in group) for group in groups)

        require(accepts(premise) and not accepts(conclusion), "counterexample")


def valid_keys(mapping):
    return type(mapping) is dict and all(
        type(row) is tuple and all(type(k) is int for k in row) for row in mapping
    )


def check_rules(reported, truth):
    require(valid_keys(reported), "rule labels")
    require(
        all(
            type(entries) is frozenset
            and all(type(s) is frozenset and all(type(pos) is int for pos in s) for s in entries)
            for entries in reported.values()
        ),
        "pattern labels",
    )
    require(truth == reported, "agreement table")


def check_products(proposed, families):
    require(valid_keys(proposed), "product labels")
    require(families.keys() == proposed.keys(), "missing or extra family")
    for triple in proposed.values():
        require(
            type(triple) is tuple
            and len(triple) == 3
            and all(type(x) is Fraction and x > 0 for x in triple),
            "product triple",
        )
        p, q, net = triple
        require(p >= 1 and q >= 1 and p == q * net, "signed product")


def reasons(n, families):
    # The published list fixes one choice per ordered question.
    rows = {}
    for p, q in product(families.values(), repeat=2):
        require((p, q) not in rows, "repeated question")
        rows[p, q] = explain(n, p, q)
    return rows


def audit_reasons(n, families, truth, rows, before):
    # Test the entire choice space as well as the one saved choice.
    observed = Counter()
    parts = {}
    seen = set()
    letters = "ABC"[:n]
    for key, premise in families.items():
        parts[key] = []
        for other, conclusion in families.items():
            pair = (premise, conclusion)
            require(pair in rows and pair not in seen, "missing or repeated question")
            seen.add(pair)
            proof = rows[pair]
            validate(n, *pair, proof)
            implied = all(any(set(y) <= set(x) for y in conclusion) for x in premise)
            tested = before(other, key)
            require(type(tested) is bool, "implication type")
            require(
                (proof[0] == "covers") == implied == (truth[key] <= truth[other]) == tested,
                "implication",
            )
            observed[proof[0]] += 1
            if implied:
                parts[key].append(other)

            def challenge(record, expected, diagnostic):
                try:
                    validate(n, premise, conclusion, record)
                except ValueError as exc:
                    if expected or exc.args != (diagnostic,):
                        raise
                else:
                    require(expected, "incorrect reason accepted")
                observed[record[0], expected] += 1

            for choices in product(conclusion, repeat=len(premise)):
                # Evaluate the chosen singleton conjunction on each minimal pattern.
                ok = all(
                    not (set(choice) - set(group))
                    for group, choice in zip(premise, choices, strict=True)
                )
                challenge(("covers", choices), ok, "choice inclusion")
            for flags in product((False, True), repeat=n):
                pattern = frozenset(i for i, flag in enumerate(flags) if flag)
                witness = "".join(letters[i] for i in sorted(pattern))
                challenge(("miss", witness), pattern in truth[key] - truth[other], "counterexample")
    require(seen == rows.keys() == set(product(families.values(), repeat=2)), "question roster")
    results = tuple(
        observed[x]
        for x in (
            "covers",
            "miss",
            ("covers", True),
            ("covers", False),
            ("miss", True),
            ("miss", False),
        )
    )
    require(
        results == ((9, 7, 10, 12, 8, 56) if n == 2 else (129, 195, 176, 856, 390, 2202)),
        "reason counts",
    )
    return parts, results


def reason_file():
    lines = ["inputs\tpremise\tconclusion\tanswer\treason"]
    for n, families in ((2, TWO), (3, THREE)):
        for (p, q), (kind, why) in reasons(n, families).items():
            validate(n, p, q, (kind, why))
            detail = ",".join(why) if kind == "covers" else why
            lines.append("\t".join((str(n), ",".join(p), ",".join(q), kind, detail)))
    return ("\n".join(lines) + "\n").encode("ascii")


def pattern_table(n, families):
    require(type(n) is int and n in (2, 3), "source count")
    require(valid_keys(families), "family type")
    require(len(families) == (4 if n == 2 else 18), "family count")
    result = {}
    letters = "ABC"[:n]
    for key, groups in families.items():
        valid_inputs(n, groups, groups)
        labels = tuple(sum({"A": 1, "B": 2, "C": 4}[letter] for letter in g) for g in groups)
        require(key == labels, "position order")
        accepted = set()
        for flags in product((False, True), repeat=n):
            present = {letter for letter, flag in zip(letters, flags, strict=True) if flag}
            if any(set(g) <= present for g in groups):
                accepted.add(frozenset(letters.index(letter) for letter in present))
        result[key] = frozenset(accepted)
    return result


def direct(rows, groups):
    # Repeated rows have different indices. A union uses each index once.
    total = len(rows)
    p = q = Fraction(1)
    for query in rows:
        hit = set()
        for group in groups:
            selection = set(range(total))
            for letter in group:
                i = "ABC".index(letter)
                selection &= {j for j, row in enumerate(rows) if row[i] == query[i]}
            hit |= selection
        target = {j for j, row in enumerate(rows) if row[-1] == query[-1]}
        require(target & hit, "observed row disappeared")
        p *= Fraction(total, len(hit))
        q *= Fraction(len(target), len(target & hit))
    return p, q, p / q


def verify(study, n, families):
    truth = pattern_table(n, families)
    check_rules(study["reference_rules"](n), truth)
    parts, results = audit_reasons(n, families, truth, reasons(n, families), study["before"])
    alphabet = list(product((0, 1), repeat=n + 1))
    seen = set()
    sizes = []
    comparisons = 0
    for size in (1, 2, 3):
        before = len(seen)
        for rows in combinations_with_replacement(alphabet, size):
            table = Counter(rows)
            key = tuple(table[cell] for cell in alphabet)
            require(key not in seen and sum(key) == size, "count vector")
            seen.add(key)
            proposed = study["decompose"](table)
            check_products(proposed, families)
            for label, groups in families.items():
                answer = direct(rows, groups)
                rebuilt = tuple(prod(proposed[j][i] for j in parts[label]) for i in range(3))
                require(answer == rebuilt, (key, label, "reconstructed product"))
                comparisons += 3
        sizes.append(len(seen) - before)
        require(sizes[-1] == comb(len(alphabet) + size - 1, size), "incomplete enumeration")
    print(n, "inputs, holds and fails, then valid and invalid choices and patterns", results)
    print(n, "inputs,", sizes, "tables by size,", comparisons, "products")
    return len(seen), comparisons


def swaps(study):
    for second_varies in (True, False):
        counts = {(0, 0, 0): 1, (1, int(second_varies), 1): 1}
        atoms = study["decompose"](counts)
        require(study["direct_checks"](counts, atoms) == 12, "unchanged swap case")
        changed = atoms.copy()
        changed[1,], changed[2,] = atoms[2,], atoms[1,]
        require((changed == atoms) == second_varies, "wrong swap effect")
        if second_varies:
            require(study["direct_checks"](counts, changed) == 12, "inactive swap")
        else:
            try:
                study["direct_checks"](counts, changed)
            except ValueError as exc:
                if exc.args != ("cumulative product",):
                    raise
            else:
                raise RuntimeError("missed active swap")
    print("Both swap outcomes confirmed")


def controls(study):
    def reject(expected, fn, *args):
        try:
            fn(*args)
        except ValueError as exc:
            if exc.args != (expected,):
                raise
            return
        raise RuntimeError(("missed control", expected))

    premise = ("AB",)
    conclusion = ("A", "B")
    validate(2, premise, conclusion, ("covers", ("B",)))
    validate(2, conclusion, premise, ("miss", "B"))
    # One group may cover several premise groups.
    validate(3, ("AB", "AC"), ("A",), ("covers", ("A", "A")))
    for why, bad in (
        ("record", ["covers", ("A",)]),
        ("record", ("covers",)),
        ("unknown verdict", ("other", ())),
        ("choice count", ("covers", ())),
        ("choice count", ("covers", ("A", "B"))),
        ("choice membership", ("covers", ("AB",))),
        ("counterexample", ("miss", "")),
        ("counterexample", ("miss", "AB")),
        ("pattern", ("miss", "AC")),
        ("pattern", ("miss", "BA")),
        ("pattern", ("miss", "BB")),
    ):
        reject(why, validate, 2, premise, conclusion, bad)
    reject("source count", explain, 2.0, premise, conclusion)
    reject("source count", explain, 4, premise, conclusion)
    for bad in ((), ("",), ("A", "A"), ("A", "AB"), ("C",)):
        reject("allowed groups", explain, 2, bad, conclusion)
        reject("allowed groups", explain, 2, premise, bad)

    def wrong_key(d):
        altered = d.copy()
        altered[True,] = altered.pop((1,))
        return altered

    reject("family type", pattern_table, 2, wrong_key(TWO))
    reject("position order", pattern_table, 2, {**TWO, (1,): ("B",)})
    truth = pattern_table(2, TWO)
    reject("rule labels", check_rules, wrong_key(truth), truth)
    reject("pattern labels", check_rules, {**truth, (1,): frozenset({frozenset({False})})}, truth)
    receipt = reasons(2, TWO)
    reject(
        "implication type",
        audit_reasons,
        2,
        TWO,
        truth,
        receipt,
        lambda a, b: int(study["before"](a, b)),
    )
    bad = receipt.copy()
    bad.popitem()
    reject("missing or repeated question", audit_reasons, 2, TWO, truth, bad, study["before"])
    reject(
        "question roster",
        audit_reasons,
        2,
        TWO,
        truth,
        {**receipt, ("extra", "key"): None},
        study["before"],
    )
    final = study["decompose"](Counter({(1, 1, 1): 3}))
    check_products(final, TWO)
    reject("product labels", check_products, wrong_key(final), TWO)
    for bad in (final[1,] + (99,), (True,) * 3, (1,) * 3):
        reject("product triple", check_products, {**final, (1,): bad}, TWO)
    # Reach the last case through the normal reader. Check that the reader
    # really calls the comparison for all 16 ordered pairs and all 164 tables.
    for edit, message in (
        ("key", "product labels"),
        ("extra", "product triple"),
        ("boolean", "product triple"),
    ):
        invoked = Counter()
        cases = []
        last = []

        def monitored(a, b):
            invoked[a, b] += 1
            return study["before"](a, b)

        def changed(table):
            answer = study["decompose"](table)
            key = tuple(sorted(table.items()))
            cases.append(key)
            if table == Counter({(1, 1, 1): 3}):
                last.append(key)
                if edit == "key":
                    return wrong_key(answer)
                if edit == "extra":
                    answer[1,] += (99,)
                else:
                    answer[1,] = (True, True, True)
            return answer

        reject(message, verify, {**study, "before": monitored, "decompose": changed}, 2, TWO)
        require(invoked == Counter(product(TWO, repeat=2)), "ordered calls")
        require(len(set(cases)) == len(cases) == 164 and last == [cases[-1]], "last call")
    print("Alternative reasons, malformed inputs and three changes to the last table checked")


def main():
    study = runpy.run_path(str(Path(__file__).with_name("attribution.py")))
    if sys.argv[1:] == ["--reasons"]:
        sys.stdout.buffer.write(reason_file())
        return
    require(len(sys.argv) == 1, "arguments")
    controls(study)
    require(verify(study, 2, TWO) == (164, 1968), "two inputs")
    require(verify(study, 3, THREE) == (968, 52272), "three inputs")
    swaps(study)
    require(
        Path(__file__).with_name("match-implications.tsv").read_bytes() == reason_file(),
        "saved reasons",
    )


if __name__ == "__main__":
    main()
