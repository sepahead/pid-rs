"""Read exact source and proof evidence, or rerun the original fixed stock field."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import tempfile
import sys

HERE = Path(__file__).resolve().parent
FIELD = "91eec3f7289a50c17afe8edde04e99059e319d57595641717a89abbeeb74b789"
SUBJECT = "fcc80939a3d8520ffb94310a694f989f694525cdf0d2dfe7de158f449475a7ff"
PROOF = "bcc3b854d3a5d7592720d1af12f539c219d949841bc8b2bcaa75f87607d351f8"
SCIENTIFIC = "3a951820ac4c02bb66d2c56da548a0aea4052f8a0bf22ebd44bfd8c7d5ba951f"

def require(condition, expectation):
    if not condition:
        raise ValueError(expectation)

def digest_bytes(raw):
    return hashlib.sha256(raw).hexdigest()

def read(path):
    def new_object(pairs):
        obj = {}
        for name, value in pairs:
            require(name not in obj, "duplicate data field")
            obj[name] = value
        return obj
    return json.loads(path.read_bytes(), object_pairs_hook=new_object)

def scientific(result):
    independent = {key: value for key, value in result.items() if key != "commands"}
    independent["commands"] = [
        {key: value for key, value in command.items() if key not in ("argv", "high_water")}
        for command in result["commands"]
    ]
    return independent

def distributed_file(contract, name):
    raw = contract / name
    if name.startswith("original/specification/") and name.endswith(".md"):
        return raw.with_name(raw.name + ".source")
    return raw

def materialize_contract(destination):
    original = HERE / "contract"
    manifest = original / "FROZEN.json"
    (destination / "FROZEN.json").write_bytes(manifest.read_bytes())
    for name, expected in read(manifest).items():
        data = distributed_file(original, name).read_bytes()
        require(digest_bytes(data) == expected, "restored protected source " + name)
        output = destination / name
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(data)

def identities():
    contract = HERE / "contract"
    manifest = contract / "FROZEN.json"
    require(digest_bytes(manifest.read_bytes()) == FIELD, "original scientific field")
    for name, expected in read(manifest).items():
        file = distributed_file(contract, name)
        require(file.is_file() and digest_bytes(file.read_bytes()) == expected, "fixed input " + name)
    report = HERE / "observed/scientific.json"
    require(digest_bytes(report.read_bytes()) == SCIENTIFIC, "known original scientific return")
    result = read(report)
    subject = HERE / "selected.json"
    require(result["passed"] is True and result["field"] == FIELD and result["candidate"] == SUBJECT and
            digest_bytes(subject.read_bytes()) == result["candidate"], "original scientific result and proof payload")
    materialize = runpy.run_path(str(contract / "interface.py"))["build"]
    source = materialize((contract / "EventProof.template").read_text(), read(subject))
    require(source.encode() == (HERE / "EventProof.lean").read_bytes(), "exact native proof source")
    require(digest_bytes(source.encode()) == PROOF == result["source"]["EventProof.lean"], "compiled mathematical text")
    with gzip.open(HERE / "observed/complete-types-and-proofs.jsonl.gz", "rb") as stream:
        records = list(stream)
    expected = result["terms"]
    require(len(records) == len(expected) == 21, "21 complete declarations")
    found = set()
    for raw in records:
        row = json.loads(raw)
        name = row["name"]
        require(name not in found and name in expected, "single named proof")
        found.add(name)
        meta = expected[name]
        frame = row["frame"]
        require(row["owner"] == "EventProof" and row["trust"] == 1025 and
                digest_bytes(raw) == meta["line"] and len(raw) == meta["bytes"], "original term " + name)
        require(len(frame["nodes"]) == meta["graph_nodes"] and frame["typeRoot"] == meta["type_root"] and
                frame["proofRoot"] == meta["body_root"] and row["axioms"] == result["axioms"][name],
                "stored roots and axioms " + name)
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean-root", type=Path, help="exact pinned Lean 4.34.1 Apple Silicon installation")
    parser.add_argument("--output", type=Path, help="new directory for the full fresh native run")
    parser.add_argument("--self-test", action="store_true", help="run the original finite reference and adverse checks")
    args = parser.parse_args()
    require(bool(args.lean_root) == bool(args.output), "--lean-root and --output are required together")
    original = identities()
    common = [sys.executable, *(["-O"] if sys.flags.optimize else []), "-I", "-S", "-B"]
    if args.self_test:
        expected = (HERE / "contract/REFERENCE.json").read_bytes()
        actual = subprocess.run([*common, str(HERE / "contract/reference.py")], capture_output=True, check=True)
        require(actual.stdout == expected and not actual.stderr, "exact finite comparison and adverse products")
    if args.output:
        root = args.output.resolve()
        require(not root.exists(), "native output path already exists")
        with tempfile.TemporaryDirectory(prefix="categorical-event-source-") as scratch:
            contract = Path(scratch)
            materialize_contract(contract)
            subprocess.run([*common, str(contract / "judge.py"), FIELD, str(HERE / "selected.json"),
                            str(root), str(args.lean_root.resolve())], check=True)
        require(scientific(read(root / "RESULT.json")) == original, "fresh native science and all source comparisons")
    print("PASS 21 stored declaration identities" +
          ("; 520 distinct complete words, 37206 counts and 28188 products" if args.self_test else "") +
          ("; fresh original stock field and six native refusals" if args.output else ""))

if __name__ == "__main__":
    main()
