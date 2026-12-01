"""Reproduce the actual two inputs, all named comparisons and the earlier finite outputs."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
import sys


HERE = Path(__file__).resolve().parent
FLAGS = ["-I", "-S", "-B"] + (["-O"] if sys.flags.optimize else [])


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def run(script, *args, failure=None):
    p = subprocess.run([sys.executable, *FLAGS, str(HERE/script), *map(str,args)],
                       cwd=HERE, capture_output=True, timeout=30)
    if failure is None:
        need(p.returncode == 0 and not p.stderr, f"positive run failed: {script}")
    else:
        need(p.returncode == 1 and failure in p.stderr.decode(), f"wrong control outcome: {script}")
    return p.stdout


def refused(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise ValueError("expected an explicit rejection")


def false_outputs(word, report, oracle):
    cases = {}
    flipped = deepcopy(report)
    flipped["matrix"] = ["".join(col) for col in zip(*flipped["matrix"])]
    cases["reversed direction"] = flipped
    missing = deepcopy(report)
    missing["false_acceptances"].pop()
    cases["omitted failed direction"] = missing
    repeat = deepcopy(report)
    repeat["false_acceptances"][0] = repeat["false_acceptances"][1]
    cases["same number, substituted failed direction"] = repeat
    singleton = deepcopy(report)
    singleton["profiles"]["1"]["counts"] = [9, 7]
    cases["wrong singleton counts"] = singleton
    no_signed = deepcopy(report)
    no_signed["profiles"]["123"]["signed_factors"] = ["1", "1"]
    cases["erased signed factors"] = no_signed
    invalid_source = deepcopy(report)
    invalid_source["false_acceptances"][0]["source_counterexamples"] = ["000"]
    cases["false source witness"] = invalid_source
    unequal = deepcopy(report)
    unequal["profiles"]["2/13"]["conditional_target"] = ["1/2","1/2"]
    cases["invented conditional equality"] = unequal
    forty_one = deepcopy(report)
    forty_one["tally"]["accepted_false"] = 41
    cases["wrong aggregate 41"] = forty_one
    for altered in cases.values():
        refused(oracle, word, altered)
    return sorted(cases)


def main():
    word = (HERE/"parity-counts.json").read_bytes()
    reference = (HERE/"expected.json").read_bytes()
    need(run("check.py") == reference, "first printed record")
    record = json.loads(reference)
    checks = json.loads(run("check.py","--self-test"))
    oracle = runpy.run_path(str(HERE/"audit.py"))["judge"]
    oracle(word, record)
    number_wrong = false_outputs(word, record, oracle)
    child = (HERE/"three-target-counts.json").read_bytes()
    need(run("refinement.py") == (HERE/"three-target-expected.json").read_bytes(),
         "three-target observations and entire matrix")
    refine = runpy.run_path(str(HERE/"refinement.py"))["check"]
    # Both variants are valid canonical count words under the original reader.
    codec = runpy.run_path(str(HERE/"check.py"))["original_codec"]()
    entries = list(codec.decode(child))
    entries[0] = (entries[0][0], entries[0][1] - 1)
    entries[3] = (entries[3][0], entries[3][1] + 1)
    refused(refine, codec.encode(tuple(entries)), record)
    original = codec.decode(child)
    rotated = tuple(sorted(((*key[:3], ({"0":"1","1":"0","2":"2"}[key[3][0]],)), count)
                           for key, count in original))
    refused(refine, codec.encode(rotated), record)
    sub = deepcopy(record)
    sub["matrix"][0] = sub["matrix"][0].replace("F","-",1)
    refused(refine, child, sub)
    inputs = HERE/"history"/"target"
    old = run("history/target/count_tables.py")
    for name in ("ordinary.json","optimized.json"):
        need(old == (inputs/name).read_bytes(), "complete earlier target study")
    run("history/target/judge.py",inputs/"ordinary.json")
    for name, reason in (("missing-factorized-table","six separate experiments"),
                         ("sign-erasure","noisy XOR controls"),
                         ("single-target-generalization","one-target neutral condition")):
        run("history/target/judge.py",inputs/"controls"/(name+".json"), failure=reason)
    altered_old = json.loads((inputs/"controls"/"altered-41.json").read_bytes())
    old_copy = json.loads(old)
    old_copy["noisy_xor"]["incomparabilities_lost"] = 41
    need(altered_old == old_copy, "only the earlier aggregate is changed")
    run("history/target/judge.py", inputs/"controls"/"altered-41.json")
    old_five = run("history/five-tables/check_agreement_patterns.py")
    for name in ("AGREEMENT-ORDINARY.json","AGREEMENT-OPTIMIZED.json"):
        need(old_five == (HERE/"history"/"five-tables"/name).read_bytes(), "complete five-table return")
    print(json.dumps({"two_target_result_sha256":sha256(reference).hexdigest(),
                      "three_target_result_sha256":sha256((HERE/"three-target-expected.json").read_bytes()).hexdigest(),
                      "tally_each":record["tally"],"input_refusals":checks["input_refusals"],
                      "two_target_result_refusals":number_wrong,"three_target_refusals":3,
                      "earlier_target_complete":sha256(old).hexdigest(),
                      "earlier_five_complete":sha256(old_five).hexdigest(),
                      "earlier_original_control_refusals":3,
                      "earlier_judge_accepted_deliberately_altered_41":True},
                     indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
