"""Replay the numeric law, all original label assignments, and the retained incorrect answers."""
from fractions import Fraction
from hashlib import sha256
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys

STUDY = Path(__file__).resolve().parent

def need(test, message):
    if not test:
        raise ValueError(message)

def run(script, *args):
    mode = ["-O"] if sys.flags.optimize else []
    command = [sys.executable, "-I", "-S", "-B", *mode, str(STUDY / script), *map(str,args)]
    return subprocess.run(command, capture_output=True, timeout=20)

def check_sampling(values):
    coefficients = values["by_changed_label_count"]
    # The three full-match rows must form a permutation. The remaining
    # six patterns must form a labelled matching in their six-cycle.
    anchor = (1,0,3,2)
    patterns = (1,0,0,2,6,0,3)
    products = [0]*10
    for i,c in enumerate(anchor):
        for j,d in enumerate(patterns):
            products[i+j] += c*d
    need(coefficients == products and sum(products)==72, "weighted successful assignments")
    for e,reported in values["fixed_row_probabilities"].items():
        e=Fraction(e)
        a,b=1-2*e/3,e/3
        closed=(a**3+3*a*b*b+2*b**3)*(a**6+2*a**3*b**3+6*a*a*b**4+3*b**6)
        need(Fraction(reported)==closed, "separate permutation formula")
    need(values["label_assignments"]==19683 and values["pass_assignments"]==72, "assignment space")
    for percentage, row in values["independent_sample"]["first_percent"].items():
        k=row["draws"]
        for n, label in [(k-1,"before"),(k,"at")]:
            p_all=sum((-1)**i * comb(9,i) * Fraction(9-i,9)**n for i in range(10))
            need(p_all == Fraction(row[label]), "exact independent draw probability")
        need(Fraction(row["before"]) < Fraction(int(percentage),100) <= Fraction(row["at"]), "first draw count")

def main():
    original=STUDY/"nine-rows.json"
    with TemporaryDirectory(prefix="pid-rs-target-labels-") as temp:
        result=Path(temp)/"profiles.json"
        proc=run("profiles.py",original,result)
        need(proc.returncode==0 and result.read_bytes()==(STUDY/"profiles.json").read_bytes(),"computed pair thresholds")
        proc=run("check.py",original,result)
        need(proc.returncode==0 and proc.stdout==(STUDY/"exact-check.json").read_bytes(),"independent joint-law check")
        proc=run("sampling.py","--input",original)
        need(proc.returncode==0 and proc.stdout==(STUDY/"sampling.json").read_bytes(),"original independent rows")
        check_sampling(json.loads(proc.stdout))
        slope = run("independent-readings/check-decrease.py")
        need(slope.returncode == 0, "fixed-record success derivative")
        inverse = run("inverse.py")
        need(inverse.returncode == 0 and inverse.stdout == (STUDY/"inverse.json").read_bytes(), "finite inverse bound")
        cases={"delay-equality":"false inclusion","early-loss":"false inclusion","missing-rule":"bound actual order","reverse-order":"bound actual order","wrong-margin":"uniform minimum affine claim","wrong-example":"original rule names"}
        for name, reason in cases.items():
            proc=run("check.py",original,STUDY/"adverse"/(name+".json"))
            need(proc.returncode!=0 and reason.encode() in proc.stderr,name)
        proc=run("check.py",STUDY/"adverse/different-row.json",result)
        need(proc.returncode!=0 and b"source identity" in proc.stderr,"wrong literal rows")
    print("Verified 324 directed comparisons, 19,683 label assignments, independent sample coverage and seven refusals.")

if __name__ == "__main__":
    main()
