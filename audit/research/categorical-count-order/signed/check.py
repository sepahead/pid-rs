"""Compare two positive signed pointwise profiles on exact categorical count files."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def exact_profile(rows, source, targets):
    totals = Counter()
    for key, weight in rows:
        totals[key[3]] += weight
    require(len(set(targets)) == len(targets) and set(targets) == set(totals), "complete positive target support")
    require(all(any(k == (*source, t) and w > 0 for k, w in rows) for t in targets), "occupied common-source queries")
    total = sum(totals.values())
    output = []
    for axes in ((0, 1, 2), (0,)):
        source_total = 0
        cells = Counter()
        for key, weight in rows:
            if all(key[i] == source[i] for i in axes):
                source_total += weight
                cells[key[3]] += weight
        q = tuple(Fraction(cells[t], source_total) for t in targets)
        signed = tuple(qj / Fraction(totals[t], total) for t, qj in zip(targets, q, strict=True))
        require(all(x > 0 for x in q) and sum(q) == 1, "positive conditional target distribution")
        output.append({"source_count":source_total,"joint_counts":[cells[t] for t in targets],
                       "conditional":[str(x) for x in q],"signed_factors":[str(x) for x in signed]})
    return output


def study(wire, self_test):
    key = lambda x: tuple((v,) for v in x)
    source = key("000")
    targets = tuple((v,) for v in "ab")
    cases = {}
    for text, readings in (("crossing",("000a","000b","010a")),("equal",("000a","000b","010a","010b"))):
        rows = tuple(sorted((key(x),1) for x in readings))
        raw = wire["encode"](rows)
        require(wire["decode"](raw) == rows, "canonical count file")
        f,g = exact_profile(rows, source, targets)
        factors = tuple(Fraction(x) / Fraction(y) for x,y in zip(f["signed_factors"],g["signed_factors"],strict=True))
        expected = (Fraction(3,4),Fraction(3,2)) if text == "crossing" else (Fraction(1),Fraction(1))
        require(factors == expected,"expected signed differences")
        cases[text]={"rows":list(readings),"weight_per_row":1,"whole_file_bytes":len(raw),"whole_file_sha256":sha256(raw).hexdigest(),
                     "all_three":f,"first_only":g,"ratios":[str(x) for x in factors]}
    refused = {}
    if self_test:
        for label, src, ts, want in (("missing-positive-target",source,targets[:1],"complete positive target support"),
                                    ("repeated-target",source,targets+(targets[1],),"complete positive target support"),
                                    ("unoccupied-query",key("001"),targets,"occupied common-source queries")):
            try:
                exact_profile(rows,src,ts)
            except ValueError as exc:
                require(str(exc)==want,"wrong refusal")
                refused[label]=str(exc)
            else:
                raise ValueError("invalid positive-profile test passed")
    return {"inputs":cases,"controls":refused}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wire",type=Path,default=HERE.parent/"finite/contract/source/wire.py")
    parser.add_argument("--self-test",action="store_true")
    opt=parser.parse_args()
    raw=opt.wire.read_bytes()
    require(sha256(raw).hexdigest()=="de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608","original wire source")
    print(json.dumps(study(runpy.run_path(str(opt.wire)),opt.self_test),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
