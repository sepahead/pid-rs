"""Verify two well-formed finite inputs that the original chart misidentified."""
import hashlib
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

import argparse

parser = argparse.ArgumentParser(description="Check the actual chart generator on the selected word and two other canonical nine-row words.")
parser.add_argument("--contract", type=Path, required=True)
parser.add_argument("--selected", type=Path, required=True)
parser.add_argument("--generator", type=Path, required=True)
parser.add_argument("--work", type=Path, required=True)
parser.add_argument("--fixed", action="store_true")
options = parser.parse_args()
base = Path(__file__).resolve().parent
contract = options.contract.resolve()
generator = options.generator.resolve()
work = options.work.resolve()
check_fixed = options.fixed
work.mkdir(exist_ok=False)

def h(data):
    return hashlib.sha256(data).hexdigest()

def require(condition, why):
    if not condition:
        raise ValueError(why)

for filename, expected_digest in [
    ("original/wire.py", "de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608"),
    ("reference.py", "d5cba9a8686562669e64a13196e4613f26dc43cab39d4c275ba367c3270b2a3f"),
]:
    require(h((contract / filename).read_bytes()) == expected_digest, filename)
wire = runpy.run_path(str(contract / "original/wire.py"))
ref = runpy.run_path(str(contract / "reference.py"))
original = options.selected.read_bytes()
require(h(original) == "56078de1c0d8a693c2e109e4df342e2110f235e361078d513edba8a393144849", "selected numeric table")
source_digest = "a77d9173b4c1cfaca146592767b3c15f4829c6fe023e9eda297fb97fade0f0a3" if check_fixed else "58f93253926b3f6c1938d1bde7a36afc72b1778a81e04d3833441ac60367097e"
require(h(generator.read_bytes()) == source_digest, "specific actual renderer")
inputs = {"original": original}
for name, value in [
    ("new-missing-pattern-2", "794005131581315222610acf4d772783139ab2681984b6447af524b458cd3c5e"),
    ("missing-pattern-5", "526cebdda10a8bc20ba5eafbe3a137b836b6cc3f05c919b7b1d0bcb265cbb3a0"),
]:
    label = name.removeprefix("new-")
    raw = (base / (label + ".json")).read_bytes()
    require(h(raw) == value, label)
    inputs[name] = raw

def as_key(word, target):
    return tuple((symbol,) for symbol in (*word, target))

families = ref["FAMILIES"]
events = [{i for i in range(8) if any(i & branch == branch for branch in fam)} for fam in families]
records = {}
for name, data in inputs.items():
    case = work / name
    table = case / "finite/words/combined.json"
    table.parent.mkdir(parents=True)
    table.write_bytes(data)
    program = case / "figures/generate.py"
    program.parent.mkdir()
    shutil.copyfile(generator, program)
    rows = wire["decode"](data)
    require(wire["encode"](rows) == data, "canonical encode/decode " + name)
    vectors = [[ref["concrete"](rows,as_key("000",target),fam)[3] for target in ("1","2","3")] for fam in families]
    direct = [[ref["direct"](rows,as_key("000",target),fam)[3] for target in ("1","2","3")] for fam in families]
    require(vectors == direct, "two count evaluators " + name)
    bad = [[i,j] for i,a in enumerate(vectors) for j,b in enumerate(vectors) if all(x<=y for x,y in zip(a,b)) != (events[i] <= events[j])]
    displayed = [vectors[families.index((3,))], vectors[families.index((1,))]]
    require(displayed == [[2,1,1],[3,1,2]], "two displayed triples " + name)
    require(bool(bad) == (name!="original"), "true full 324 status " + name)
    flags = ["-O"] * sys.flags.optimize
    run = subprocess.run([sys.executable,*flags,"-I","-S","-B",str(program),"--output-dir",str(case/"image")],capture_output=True)
    files = {f.name:h(f.read_bytes()) for f in (case/"image").glob("*") if f.is_file()}
    if not check_fixed or name=="original":
        require(run.returncode==0 and set(files)=={"count-order-chains.svg","count-order-chains.pdf"}, "real generated outputs")
        require(b"These three targets recover all 324 ordered comparisons" in (case/"image/count-order-chains.svg").read_bytes(),"caption")
    else:
        require(run.returncode!=0 and not files, "changed canonical input must stop before assets")
    records[name] = {"input":h(data),"bytes":len(data),"two_triples":displayed,"wrong_ordered_pairs":bad,"disagreements":len(bad),"total_comparisons":324,"source":h(program.read_bytes()),"native_status":run.returncode,"generated":files,"diagnostic":run.stderr.decode().strip().splitlines()[-1:]}
require(records["original"]["generated"]["count-order-chains.svg"] == "ea7c18d6faad38c2d8c09e741da94b7bf0ea8c3b30d36bee92fe3b75c2281800","selected SVG")
print(json.dumps(records,indent=2,sort_keys=True))
