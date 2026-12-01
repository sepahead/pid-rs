"""Check when the two categorical event ratios exist at a key with zero count."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
WIRE = "de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608"

def require(test, why):
    if not test:
        raise ValueError(why)

def key(*values):
    return tuple((str(value),) for value in values)

def occurrence_sets(rows, query, branches):
    observations = [k for k, weight in rows for _ in range(weight)]
    columns = [{i for i, row in enumerate(observations) if row[j] == query[j]} for j in range(4)]
    events = [set.intersection(*(columns[j] for j in branch)) for branch in branches]
    matches = set.union(*events)
    return len(observations), len(matches), len(columns[3]), len(matches & columns[3])

def counted_rows(rows, query, branches):
    result = [0, 0, 0, 0]
    for k, count in rows:
        source = any(all(k[j] == query[j] for j in branch) for branch in branches)
        target = k[3] == query[3]
        for j, keep in enumerate((True, source, target, source and target)):
            if keep:
                result[j] += count
    return tuple(result)

def positive_ratio(numerator, denominator):
    return Fraction(numerator, denominator) if numerator > 0 and denominator > 0 else None

def main():
    src = HERE / "stock/contract/original/wire.py"
    require(sha256(src.read_bytes()).hexdigest() == WIRE, "original wire identity")
    wire = runpy.run_path(str(src))
    table = ((key(0, 0, 0, 0), 2), (key(0, 0, 0, 1), 5), (key(0, 1, 0, 0), 7))
    raw = wire["encode"](table)
    rows = wire["decode"](raw)
    require(rows == table and wire["encode"](rows) == raw, "same complete input and counts")
    cases = [
        ("occupied-reference", key(0, 0, 0, 0), ((0, 1),), (14, 7, 9, 2), 2),
        ("absent-key-both-sources", key(0, 0, 1, 0), ((0, 1),), (14, 7, 9, 2), 0),
        ("absent-key-either-source", key(0, 0, 1, 0), ((0,), (1,)), (14, 14, 9, 9), 0),
        ("absent-target", key(0, 0, 1, "absent"), ((0,), (1,)), (14, 14, 0, 0), 0),
        ("disjoint-positive-marginals", key(0, 1, 0, 1), ((1,),), (14, 7, 5, 0), 0),
        ("absent-required-source", key(9, 0, 0, 0), ((0,),), (14, 0, 9, 0), 0),
    ]
    selected = {}
    for name, query, branches, expected, expected_weight in cases:
        actual = occurrence_sets(rows, query, branches)
        require(actual == expected == counted_rows(rows, query, branches), "event-set or weighted count " + name)
        n, u, t, v = actual
        weight = dict(rows).get(query, 0)
        require(weight == expected_weight and n > 0 and 0 <= v <= min(u, t) <= max(u, t) <= n, "support")
        plus, minus = positive_ratio(n, u), positive_ratio(t, v)
        both_exist = plus is not None and minus is not None
        require(both_exist == (v > 0), "arithmetic domain")
        signed = plus / minus if both_exist else None
        if name == "absent-key-both-sources":
            require((plus, minus, signed, weight) == (2, Fraction(9, 2), Fraction(4, 9), 0), "missing positive intersection")
        if name == "disjoint-positive-marginals":
            require(u > 0 and t > 0 and minus is None, "positive marginals do not suffice")
        out = lambda value: str(value) if value is not None else None
        selected[name] = {
            "query": [item[0] for item in query],
            "branches_one_based": [[j + 1 for j in branch] for branch in branches],
            "N_U_T_V": list(actual), "full_key_count": weight,
            "informative_ratio": out(plus), "misinformative_ratio": out(minus),
            "signed_ratio": out(signed), "enters_empirical_product": weight > 0,
        }
    print(json.dumps({"original_wire_sha256": WIRE, "complete_input_bytes": len(raw),
                      "complete_input_sha256": sha256(raw).hexdigest(), "cases": selected},
                     indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
