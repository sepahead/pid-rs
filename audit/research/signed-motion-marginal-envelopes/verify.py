"""Check the retained science and its adverse examples. Use --recompute for the full census."""
import argparse
from collections import Counter
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import importlib.util
from itertools import product
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("motion_count_method", ROOT / "counts.py")
counts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(counts)


def insist(condition, detail):
    if not condition:
        raise ValueError(detail)


def validate(result, details, matrix, dates, gap):
    insist(result["matrix"] == matrix and result["dates"] == dates, "measured cells or dates")
    insist(result["largest_gap_seconds"] == gap and result["denominator"] == 10**12, "time or scale")
    insist(result["raw_zip"] == counts.ZIP_HASH and result["raw_csv"] == counts.CSV_HASH, "raw source")
    n = sum(map(sum, matrix))
    constant = result["cases"]["uci_constant"]
    copy = result["cases"]["uci_target"]
    insist(result["exhaustive"] == {"marginals":494, "completions":5630}, "bounded census")
    insist(constant["L"] == constant["I"] == constant["D"] == constant["lost"], "attained UCI minimum")
    insist(copy["lost"] == [0, 0] and copy["D"][0] > copy["lower"][1] > constant["D"][1],
           "target-copy stricter change")
    expect = {"shared":2, "unique_first":3, "unique_second":3, "synergy":5, "outside":5}
    for name, case in result["cases"].items():
        detail = details["cases"][name]
        insist(case["group_sizes"] == expect, "18 disjoint positions")
        if name.startswith("uci_"):
            insist(detail["N"] == n and sum(row[-1] for row in detail["counts_X_A_B_T"]) == n,
                   "UCI multiplicities")
        for group, members in detail["group_members"].items():
            insist(len(members) == expect[group], "wrong group membership size")
        insist(set(detail["group_members"]["shared"]) == {"A+B", "X+A+B"}, "two shared rule names")
        table = detail["old_new_then_old_minus_new"]
        indexed = {key for members in detail["group_members"].values() for key in members}
        insist(len(indexed) == 18 and indexed == set(table), "full distinct node list")
        for before, after, delta in table.values():
            insist(before[0]-after[1] <= delta[1] and delta[0] <= before[1]-after[0],
                   "old-minus-new orientation")
        for group, window in case["atoms"].items():
            members = detail["group_members"][group]
            left = sum(table[key][2][0] for key in members)
            right = sum(table[key][2][1] for key in members)
            insist(window[0] <= right and left <= window[1], "marginal group-sum enclosure")
    ca = details["cases"]["uci_constant"]["old_new_then_old_minus_new"]
    cp = details["cases"]["uci_target"]["old_new_then_old_minus_new"]
    insist(ca["X+A+B"][2] == [0,0] and cp["A+B"][2][1] < 0, "either fixed shared member can miss")
    parity, base = (result["cases"][key] for key in ("independent_parity", "independent_constant"))
    insist(parity["I"] == base["L"] == base["D"] == [0,0] and parity["lost"][0] > 0,
           "independent marginal with a different completion")
    exclusive, copied = (result["cases"][key] for key in ("xor_constant", "copy_constant"))
    insist(exclusive["I"] == copied["I"] and exclusive["H"] == copied["H"] and
           exclusive["L"][0] > copied["L"][1], "equal H and I, different minimum")


def controls(a, b, data):
    passed = []
    cases = (
        ("swapped donor cells", lambda r,d: r["matrix"][0].reverse()),
        ("maximum time gap removed", lambda r,d: r.update(largest_gap_seconds=0)),
        ("wrong units", lambda r,d: r.update(denominator=10**9)),
        ("invented number of marginals", lambda r,d: r["exhaustive"].update(marginals=495)),
        ("total movement equals zero target-copy loss", lambda r,d: r["cases"]["uci_target"].update(D=[0,0])),
        ("mutually independent marginal implies zero conditional gain", lambda r,d:
         r["cases"]["independent_parity"].update(lost=[0,0])),
        ("equal joint information implies equal minimum", lambda r,d:
         r["cases"]["xor_constant"].update(L=r["cases"]["copy_constant"]["L"])),
        ("all shared branches treated as a joint branch", lambda r,d:
         d["cases"]["uci_constant"]["group_members"].update(shared=["AB", "XAB"])),
        ("maximum across 108 means substituted for signed sum", lambda r,d:
         r["cases"]["uci_constant"].update(D=r["cases"]["uci_constant"]["H"])),
        ("all occupied joint keys counted once", lambda r,d:
         d["cases"]["uci_constant"].update(N=len(d["cases"]["uci_constant"]["counts_X_A_B_T"]))),
        ("wrong retained-copy change direction", lambda r,d:
         d["cases"]["uci_target"]["old_new_then_old_minus_new"]["A+B"].__setitem__(2,[39258526047,39258526048])),
    )
    for reason, change in cases:
        first, detailed = deepcopy(a), deepcopy(b)
        change(first, detailed)
        try:
            validate(first, detailed, *data)
        except ValueError:
            passed.append(reason)
        else:
            raise ValueError("Changed report was accepted: " + reason)
    law = Counter((a,b,a^b) for a,b in product((0,1), repeat=2))
    events, _ = counts.signed_products(counts.frozen(law))
    insist(events[(1,2)] == Fraction(2,3)**4 and events[(3,)] == 16, "false conjunction alternative")
    insist(counts.branch_group((2,5)) == "unique_first", "deleting constant indices changed restriction")
    return passed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=ROOT / "data/uci864-original.zip")
    parser.add_argument("--recompute", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    originals = json.loads((ROOT / "ORIGINAL-RETURN.json").read_bytes())
    for name, identity in originals["scientific_and_details"].items():
        insist(sha256((ROOT / name).read_bytes()).hexdigest() == identity, "changed selected material " + name)
    result, detail = [json.loads((ROOT / n).read_bytes()) for n in ("RESULT.json","DETAILS.json")]
    info = counts.donor(args.archive)[:3]
    validate(result, detail, *info)
    negatives = controls(result, detail, info) if args.self_test else []
    if args.recompute:
        first, second = counts.compute(args.archive)
        insist((result, detail) == (first, second), "full reexecution differs")
    print(json.dumps({"source_and_counts": True, "full_census_recomputed": args.recompute,
                      "record_alterations_rejected": negatives}, sort_keys=True))
