"""Read the original proof evidence, reconstruct its prerequisites, or rerun the stock judge."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tarfile

ROOT = Path(__file__).resolve().parent
CONTRACT = ROOT / "contract"
FIELD = "aa1e5566730518ccb8412b917f623d86b92dd84cb97ef5659d4ce02231b8760d"
ACCEPTED = "acc42cd2f66a26a8fbc1df4944bd0c9e904d97cb311840b94ee2ecb4279b56db"
QUALIFIED = "66fa317e71f20cec7ad6b03c0f5f67c7745c42e2635411fc15505abd4ae099e1"
SOURCE = "e786e1c0ccd201d9c3f7deed29a85b63328036819180f639baca6bf8bb583f78"
STREAMS = "17f30e2e4545434e6d17c7a4c270227f2c4758d8620aaabe290d5eef72abe60f"
AXIOMS = {"propext", "Quot.sound", "Classical.choice"}
MODULES = (
    "Model", "Proof", "StateModel", "StateProof", "WholeModel", "Fixtures", "WholeProof",
    "EventModel", "EventFixtures", "EventProof", "EventChecks", "EventAudit", "ExpressionDag",
    "RegistryData", "OrderModel", "OrderProof", "A1Model", "A1Fixtures", "A1Proof",
    "A2Rows", "A2Model", "A2Fixtures", "A2Proof", "CountProof",
)


def require(condition, description):
    if not condition:
        raise ValueError(description)


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read_json(path):
    return json.loads(Path(path).read_bytes())


def verified_returns():
    require(digest(CONTRACT / "FROZEN.json") == FIELD, "field identity")
    for name, value in read_json(CONTRACT / "FROZEN.json").items():
        require(digest(CONTRACT / name) == value, "protected source " + name)
    original = ROOT / "observed"
    require(digest(original / "ordinary.json") == digest(original / "optimized.json") == ACCEPTED,
            "both original results")
    require(digest(original / "qualification.json") == QUALIFIED, "candidate-free qualification")
    record = read_json(original / "ordinary.json")
    require(record["pass"] is True and record["field"] == FIELD, "accepted field")
    require(digest(ROOT / "selected.json") == record["candidate"], "scored candidate")
    source = runpy.run_path(str(CONTRACT / "interface.py"))["build"](
        (CONTRACT / "JoinProof.template").read_text(), read_json(ROOT / "selected.json"))
    require(source.encode() == (ROOT / "JoinProof.lean").read_bytes()
            and digest(ROOT / "JoinProof.lean") == record["proof_sha"] == SOURCE, "compiled proof")
    expected = {}
    for role in ("qualification", "ordinary"):
        report = read_json(original / (role + ".json"))
        for call in report["commands"]:
            for suffix in ("stdout", "stderr"):
                expected[role + "/" + call["label"] + "." + suffix] = call[suffix]
    archive = original / "native-streams.tar.gz"
    require(digest(archive) == STREAMS and len(expected) == 52, "original stream coverage")
    seen = set()
    terms = {}
    with tarfile.open(archive, "r:gz") as packed:
        for member in packed:
            require(member.isfile() and member.name in expected and member.name not in seen,
                    "unexpected member " + member.name)
            data = packed.extractfile(member).read()
            require(hashlib.sha256(data).hexdigest() == expected[member.name], member.name)
            seen.add(member.name)
            if member.name.startswith("ordinary/term-") and member.name.endswith(".stdout"):
                terms[member.name[14:-7]] = json.loads(data)
    require(seen == expected.keys() and len(terms) == len(record["terms"]) == 7, "all returns")
    for suffix, observed in terms.items():
        name = "A2.Decoded." + suffix
        term = record["terms"][name]
        frame = observed["frame"]
        require(observed["name"] == name and observed["owner"] == "JoinProof"
                and observed["trust"] == 1025 and name in observed["closure"], name)
        require(set(observed["axioms"]) == set(record["axioms"][name]) == AXIOMS, "axioms " + name)
        require(len(frame["nodes"]) == term["nodes"] and frame["typeRoot"] == term["typeRoot"]
                and frame["proofRoot"] == term["proofRoot"], "complete expressions " + name)
    return record


def prepare(output, tool):
    bound = read_json(CONTRACT / "PRIOR-OBJECTS.json")
    sources = read_json(ROOT / "prerequisite" / "SOURCES.json")
    require(set(bound) == {module + ".olean" for module in MODULES}
            and set(sources) == {module + ".lean" for module in MODULES}, "24 original modules")
    out_sources = output / "src"
    objects = output / "objects"
    output.mkdir()
    out_sources.mkdir()
    objects.mkdir()
    env = {"HOME": str(output), "PATH": str(tool / "bin") + ":/usr/bin:/bin",
           "LEAN_PATH": str(objects), "LC_ALL": "C", "TZ": "UTC", "LEAN_NUM_THREADS": "1"}
    for module in MODULES:
        original = ROOT / "prerequisite" / (module + ".lean")
        require(digest(original) == sources[original.name], "source " + original.name)
        shutil.copyfile(original, out_sources / original.name)
        compiled = objects / (module + ".olean")
        compile_command = [str(tool / "bin/lean"), "-j", "1", "-M", "690", "-DwarningAsError=true",
                           "-R", str(out_sources), "-o", str(compiled), original.name]
        fresh_command = [str(tool / "bin/leanchecker"), "--fresh", module]
        for label, command in (("compile", compile_command), ("fresh", fresh_command)):
            with (output / (label + "-" + module + ".stdout")).open("wb") as stdout, \
                 (output / (label + "-" + module + ".stderr")).open("wb") as stderr:
                call = subprocess.run(command, cwd=out_sources, env=env, stdout=stdout,
                                      stderr=stderr, timeout=200)
            require(call.returncode == 0, label + " " + module)
        require(digest(compiled) == bound[compiled.name], "original object " + module)
    print("Recovered and freshly rechecked all 24 original compiled modules.")


def compare(output, expected):
    require(digest(output / "RESULT.json") == ACCEPTED, "exact complete native return")
    for outcome in expected["commands"]:
        for suffix in ("stdout", "stderr"):
            require(digest(output / (outcome["label"] + "." + suffix)) == outcome[suffix],
                    outcome["label"] + " " + suffix)
    objects = output / "objects"
    require({p.name for p in objects.glob("*.olean")} == expected["objects"].keys(), "object roster")
    for name, value in expected["objects"].items():
        require(digest(objects / name) == value, "object " + name)
    require(digest(output / "src/JoinProof.lean") == SOURCE, "compiled proof bytes")
    print("Matched all 19 native outcomes, 38 output streams, four compiled modules and seven proof records.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("read", "prepare", "native", "compare"))
    parser.add_argument("--toolchain", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--objects", type=Path)
    args = parser.parse_args()
    expected = verified_returns()
    if args.operation == "read":
        print("Seven joined statements, 1,596 recorded expression nodes and all original native streams.")
        return
    require(args.output is not None, "supply --output")
    output = args.output.resolve()
    if args.operation == "compare":
        compare(output, expected)
        return
    require(args.toolchain is not None, "supply --toolchain")
    tool = args.toolchain.resolve()
    if args.operation == "prepare":
        prepare(output, tool)
        return
    require(args.objects is not None, "supply --objects with the 24 original objects")
    command = [sys.executable, "-I", "-S", "-B"]
    if sys.flags.optimize:
        command.append("-O")
    command.extend([str(CONTRACT / "judge.py"), FIELD, expected["candidate"], str(ROOT / "selected.json"),
                    str(output), str(tool), str(args.objects.resolve())])
    os.execv(sys.executable, command)


if __name__ == "__main__":
    main()
