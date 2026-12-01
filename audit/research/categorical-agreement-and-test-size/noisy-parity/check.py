"""Evaluate a positive noisy-parity count table using named source branches and rational arithmetic."""

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from types import SimpleNamespace


HERE = Path(__file__).resolve().parent
WIRE_DIGEST = "de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608"


def require(test, message):
    if not test:
        raise ValueError(message)


def original_codec():
    path = HERE / "history" / "wire.py"
    data = path.read_bytes()
    require(sha256(data).hexdigest() == WIRE_DIGEST, "unexpected original count-table reader")
    namespace = {"__name__": "original_wire", "__file__": str(path)}
    exec(compile(data, str(path), "exec"), namespace)
    return SimpleNamespace(decode=namespace["decode"], encode=namespace["encode"])


def rule_name(rule):
    return "/".join("".join(str(i) for i in sorted(group)) for group in rule)


def rules_from_branches():
    groups = [frozenset(s) for size in (1, 2, 3) for s in combinations((1, 2, 3), size)]
    return {rule_name(rule): rule for count in range(1, len(groups) + 1)
            for rule in combinations(groups, count)
            if all(not (a <= b or b <= a) for a, b in combinations(rule, 2))}


def branch_implies(left, right):
    # Each minimal pattern sufficient for the left rule must contain a right branch.
    return all(any(b <= a for b in right) for a in left)


def accepted(rule, source):
    return any(all(source[i - 1] == "0" for i in group) for group in rule)


def read_experiment(codec, data):
    keys = codec.decode(data)
    require(codec.encode(keys) == data, "original round trip")
    cells = {}
    for key, count in keys:
        require(all(state in (("0",), ("1",)) for state in key), "one-bit labels")
        s = "".join(state[0] for state in key[:3])
        t = key[3][0]
        expected = "0" if s[0] == s[1] else "1"
        require(count == (3 if t == expected else 1), "three parity observations and one opposite")
        cells[s, t] = count
    require(len(cells) == 16, "all sixteen positive cells")
    return cells


def calculate(cells):
    source_counts = Counter()
    target_counts = Counter()
    for (s, t), c in cells.items():
        source_counts[s] += c
        target_counts[t] += c
    total = sum(source_counts.values())
    rules = rules_from_branches()
    names = sorted(rules)
    profiles = {}
    for name in names:
        counts = [sum(c for (s, bucket), c in cells.items() if bucket == t and accepted(rules[name], s))
                  for t in ("0", "1")]
        event_count = sum(counts)
        profiles[name] = {
            "counts": counts, "event_count": event_count,
            "conditional_target": [str(Fraction(v, event_count)) for v in counts],
            "signed_factors": [str(Fraction(total*v, event_count*target_counts[t]))
                               for t, v in zip(("0", "1"), counts)],
        }
    matrix = []
    false_acceptances = []
    false_refusals = []
    codes = {(True, True): "T", (True, False): "!", (False, True): "F", (False, False): "-"}
    frequencies = Counter()
    for left in names:
        line = []
        for right in names:
            logical = branch_implies(rules[left], rules[right])
            count_test = all(l <= r for l, r in zip(profiles[left]["counts"], profiles[right]["counts"]))
            code = codes[logical, count_test]
            frequencies[code] += 1
            line.append(code)
            if count_test and not logical:
                witnesses = sorted(s for s in source_counts
                                   if accepted(rules[left], s) and not accepted(rules[right], s))
                require(bool(witnesses), "a failed implication needs an actual distinguishing source")
                false_acceptances.append({"left": left, "right": right, "source_counterexamples": witnesses})
            if logical and not count_test:
                false_refusals.append({"left": left, "right": right})
        matrix.append("".join(line))
    return {"query":"000", "observations":total, "occupied_keys":len(cells),
            "source_counts":dict(source_counts), "target_counts":dict(target_counts),
            "name_order":names, "profiles":profiles, "matrix":matrix,
            "false_acceptances":false_acceptances, "false_refusals":false_refusals,
            "tally":{"accepted_true":frequencies["T"],"accepted_false":frequencies["F"],
                     "refused_true":frequencies["!"],"refused_false":frequencies["-"]}}


def self_test(codec, word):
    rows = codec.decode(word)
    first, *remaining = rows
    source, count = first
    variants = {
        "empty": b"",
        "leading zero": word.replace(b'"count":"3"', b'"count":"03"', 1),
        "second final newline": word + b"\n",
        "extra member": word.replace(b'"sources":3', b'"other":0,"sources":3'),
        "misordered rows": word.replace(b'"target_state":["0"]', b'"target_state":["9"]', 1),
        "repeated member": word.replace(b'"count":"3"', b'"count":"3","count":"3"', 1),
        "legal different weight": codec.encode(((source, count + 1), *remaining)),
        "legal unit weights": codec.encode(tuple((key, 1) for key, _ in rows)),
        "legal missing last key": codec.encode(rows[:-1]),
        "legal nonbinary label": codec.encode((*rows[:-1], ((*(rows[-1][0][:3]), ("2",)), rows[-1][1]))),
    }
    for name, variant in variants.items():
        try:
            read_experiment(codec, variant)
        except ValueError:
            continue
        raise ValueError(f"negative input was admitted: {name}")
    return sorted(variants)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("word", type=Path, nargs="?", default=HERE/"parity-counts.json")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    codec = original_codec()
    word = args.word.read_bytes()
    result = calculate(read_experiment(codec, word))
    if args.self_test:
        result = {"input_refusals":self_test(codec, word), "tally":result["tally"]}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
