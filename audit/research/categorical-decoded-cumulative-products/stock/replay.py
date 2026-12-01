"""Verify retained Lean evidence or run the original stock checker on a fresh destination."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import sys
import tarfile
import tempfile
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
CONTRACT = HERE / "contract"
ORIGINAL_FIELD = "3d521f68f8e9f46c665325c830389448cb5dfec71acb3246e9aaf022d80d43e0"
PUBLIC_FIELD = "bd55aaccde29deb7c6676e72af26fa0a188f8af1e391c8ea06fbe17055668f16"
STREAMS = "f7c304d3a1e69a28d584ee698c2f94b4a6855510cef0e12513d2e5638765a19d"
RESULTS = {
    "qualification": "69eaead620513195cfbd9d5cac42c0cee3f19333ae0eab11364b833ff699f8f9",
    "failed": "7f7b22f17f8aa406bb3f02c73cd3744f2494c187956af84b5a33e8c7cc9dddfc",
    "selected": "2bd70eaa2c14715c42dfc6142519c06da9bc6c1d19f8760c38c4aae5bbc85fa5",
}
COMMAND_COUNTS = {"qualification": 13, "failed": 7, "selected": 37}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def unique(items):
    result = {}
    for key, value in items:
        require(key not in result, "duplicate JSON key: " + key)
        result[key] = value
    return result

def parse(raw):
    return json.loads(raw, object_pairs_hook=unique)

def report(case):
    raw = (HERE / "observed" / (case + ".json")).read_bytes()
    require(sha(raw) == RESULTS[case], "original " + case + " result identity")
    data = parse(raw)
    require(data["field"] == ORIGINAL_FIELD and data["pass"] is (case != "failed"), "original verdict")
    require(len(data["commands"]) == COMMAND_COUNTS[case], "native command invocations")
    if case != "qualification":
        candidate = (HERE / "inputs" / (case + ".json")).read_bytes()
        require(sha(candidate) == data["candidate"], "candidate identity")
        generated = runpy.run_path(str(CONTRACT / "interface.py"))["build"](
            (CONTRACT / "A1Proof.template").read_text(), parse(candidate))
        src = HERE / ("A1Proof.lean" if case == "selected" else "history/first-A1Proof.lean.source")
        require(generated.encode() == src.read_bytes() and sha(src.read_bytes()) == data["proof_sha"],
                "generated source and compiled source agree")
    return data

def stream_evidence():
    source = HERE / "observed/native-streams.tar.gz"
    require(sha(source.read_bytes()) == STREAMS, "original archive identity")
    expected = {}
    reports = {}
    for name in RESULTS:
        current = report(name)
        reports[name] = current
        for step in current["commands"]:
            for suffix in ("stdout", "stderr"):
                key = name + "/" + step["label"] + "." + suffix
                require(key not in expected, "duplicate original stream")
                expected[key] = step[suffix]
    count = 0
    names = set()
    with tarfile.open(source, "r:gz") as archive:
        for member in archive:
            require(member.isfile() and member.name in expected and member.name not in names,
                    "original archive entry")
            names.add(member.name)
            raw = archive.extractfile(member).read()
            require(sha(raw) == expected[member.name], member.name)
            if member.name.startswith("selected/term-") and member.name.endswith(".stdout"):
                term = parse(raw)
                key = "A1." + member.name.removeprefix("selected/term-").removesuffix(".stdout")
                expected_term = reports["selected"]["terms"][key]
                frame = term["frame"]
                require(term["name"] == key and term["owner"] == "A1Proof" and term["trust"] == 1025,
                        "named proof source")
                require(term["axioms"] == reports["selected"]["axioms"][key], "transitive axioms")
                require(len(raw) == expected_term["bytes"] and sha(raw) == expected_term["sha256"],
                        "full recorded type and proof")
                require(len(frame["nodes"]) == expected_term["nodes"]
                        and frame["typeRoot"] == expected_term["typeRoot"]
                        and frame["proofRoot"] == expected_term["proofRoot"], "type and proof roots")
                require(key in term["closure"] and len(term["closure"]) == expected_term["dependencies"],
                        "transitive dependency names")
                count += 1
    require(names == expected.keys() and len(names) == 114 and count == 19, "complete native stream roster")
    return reports

def check_field():
    manifest = (CONTRACT / "FROZEN.json").read_bytes()
    require(sha(manifest) == PUBLIC_FIELD, "published field identity")
    for name, digest in parse(manifest).items():
        f = CONTRACT / name
        require(f.is_file() and not f.is_symlink() and sha(f.read_bytes()) == digest, name)
    old = parse(manifest)
    old["TASK.md"] = "4d08763bb46d0c2765586fad0577eb26205cd9eca29a269562c2f0ecf48fc9aa"
    precanonical = (json.dumps(old, sort_keys=True, indent=2) + "\n").encode()
    require(sha(precanonical) == ORIGINAL_FIELD, "scope text is the only changed bound input")

def compare(directory, case, binding, expected):
    raw = (directory / "RESULT.json").read_bytes()
    data = parse(raw)
    require(data["field"] == binding, "field identity in new native output")
    data["field"] = ORIGINAL_FIELD
    canonical = (json.dumps(data, sort_keys=True, indent=2) + "\n").encode()
    require(sha(canonical) == RESULTS[case], "complete result differs from the original native field")
    for step in expected["commands"]:
        for suffix in ("stdout", "stderr"):
            name = step["label"] + "." + suffix
            require(sha((directory / name).read_bytes()) == step[suffix], "new native stream " + name)
    for name, digest in expected["objects"].items():
        require(sha((directory / "objects" / name).read_bytes()) == digest, "new compiled module " + name)
    require({p.name for p in (directory / "objects").glob("*.olean")} == set(expected["objects"]),
            "new compiled module roster")
    if case != "qualification":
        require(sha((directory / "src/A1Proof.lean").read_bytes()) == expected["proof_sha"],
                "new full compiled source")

def check_mutations():
    """Corrupt one actual delivered byte or file at a time, then exercise this entry point."""
    edits = (
        ("inputs/selected.json", "candidate identity"),
        ("A1Proof.lean", "generated source and compiled source agree"),
        ("contract/A1Model.lean", "A1Model.lean"),
        ("observed/selected.json", "original selected result identity"),
        ("observed/native-streams.tar.gz", "original archive identity"),
    )
    with tempfile.TemporaryDirectory(prefix="a1-delivery-check-") as scratch:
        copied = Path(scratch) / "stock"
        shutil.copytree(HERE, copied)
        flags = ["-I", "-S", "-B", *(["-O"] if sys.flags.optimize else [])]
        for name, reason in edits:
            file = copied / name
            base = file.read_bytes()
            altered = bytearray(base)
            altered[-1] ^= 1
            file.write_bytes(altered)
            run = subprocess.run([sys.executable, *flags, str(copied / "replay.py")],
                                 capture_output=True, timeout=15, check=False)
            require(run.returncode != 0 and not run.stdout and
                    run.stderr.decode().rstrip().endswith("ValueError: " + reason),
                    "wrong transport refusal for " + name)
            file.write_bytes(base)
    return len(edits)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="check five altered package inputs")
    parser.add_argument("--case", choices=tuple(RESULTS), default="selected")
    parser.add_argument("--lean-root", type=Path, help="pinned full Apple Silicon 4.34.1 installation")
    parser.add_argument("--prior-objects", type=Path, help="objects from the complete decoded-event stock run")
    parser.add_argument("--output", type=Path, help="new output directory for the public source replay")
    parser.add_argument("--compare", type=Path, help="read back the new output from the selected case")
    parser.add_argument("--original-field", action="store_true", help="compare against the original field identity")
    args = parser.parse_args()
    check_field()
    observed = stream_evidence()
    params = (args.lean_root, args.prior_objects, args.output)
    require(all(params) or not any(params), "use the three native path options together")
    require(not args.original_field or args.compare, "--original-field applies to --compare")
    if args.self_test:
        require(not any(params) and not args.compare, "run package control separately")
        count = check_mutations()
        print(f"PASS {count} altered public package inputs rejected by their actual checker")
    elif args.compare:
        require(not any(params), "use separate invocations to execute and to read back a native result")
        compare(args.compare.resolve(), args.case, ORIGINAL_FIELD if args.original_field else PUBLIC_FIELD,
                observed[args.case])
        print("PASS native input, compiled objects, and every original selected-case stream")
    elif args.output:
        output = args.output.resolve()
        require(not output.exists() and output.parent.is_dir(), "choose a new output in an existing directory")
        subject = observed[args.case]["candidate"]
        target = "none" if args.case == "qualification" else str(HERE / "inputs" / (args.case + ".json"))
        command = [sys.executable, "-I", "-S", "-B", *(["-O"] if sys.flags.optimize else []),
                   str(CONTRACT / "judge.py"), PUBLIC_FIELD, subject, target, str(output),
                   str(args.lean_root.resolve()), str(args.prior_objects.resolve())]
        os.execv(sys.executable, command)
    else:
        print("PASS 19 complete theorem terms, 114 original command streams, 24 positive checks, "
              "7 intended false assertions, and the rejected first submission")

if __name__ == "__main__":
    main()
