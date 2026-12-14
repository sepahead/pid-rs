"""Rebuild the scoped 4.34.1 count proof in an empty directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "decoded-real-log-import"
MEANS = HERE.parent / "sxpid3-decoded-real-means"
ODD = HERE.parent / "real-log-odd-tail"
GRID = HERE.parents[1] / "research/signed-log-certificate-enclosure"
sys.path[:0] = [str(HERE), str(OLD), str(ODD)]
from receipt import load, pinned, reference, validate
import probe
import judge

require = probe.require
sha = probe.digest


def hash_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def read_source(folder, name):
    return pinned(name, (folder / name).read_bytes())


def prepare(src):
    pins = load(read_source(OLD, "origins.json"))
    frozen = load(read_source(MEANS, "FROZEN.json"))
    require(sha(OLD / "origins.json") == frozen["origins_sha256"], "origin")
    probe.unpack_stock(OLD / "stock-sources.tar.gz", src, pins)
    for name in ("CoordinateModel", "CoordinateProof"):
        shutil.copyfile(MEANS / (name + ".lean"), src / (name + ".lean"))
    for folder, stem in [(GRID / "formal", "Finite"), (GRID / "grid", "Signed")]:
        shutil.copyfile(folder / "Model.lean", src / (stem + "Model.lean"))
        proof = (folder / "Proof.lean").read_text().replace("import Model", "import " + stem + "Model")
        (src / (stem + "Proof.lean")).write_text(proof)
    allowed = set((ODD / "allowed-identifiers.txt").read_text().split())
    body = judge.source_payload((HERE / "attempt-03.txt").read_text(), allowed)
    full = (ODD / "ProofPrefix.txt").read_bytes() + body + (ODD / "ProofSuffix.txt").read_bytes()
    (src / "OddProof.lean").write_bytes(full.replace(b"import Model", b"import OddModel"))
    for name in ("Model", "Check", "False"):
        code = (ODD / (name + ".lean")).read_text().replace("public import Proof", "public import OddProof").replace("public import Check", "public import OddCheck")
        (src / ("Odd" + name + ".lean")).write_text(code)
    for file in HERE.glob("*.lean"):
        shutil.copyfile(file, src / file.name)
    require(sha(HERE / "INPUTS.sha256") ==
            "2a8e7c01d706b7a90a9bd65b6c7af7c8842c6a4285737ad9e3598966ddf4b757", "review list")
    for line in (HERE / "INPUTS.sha256").read_text().splitlines():
        digest, name = line.split()
        require(sha(src / name) == digest, name)
    for name in ("OddCheck", "OddFalse", "Terms", "CandidateAudit", "Controls"):
        read_source(src, name + ".lean")
    require(len(list(src.glob("*.lean"))) == 57, "source roster")
    return pins, frozen


def library_paths(lib, pins):
    roots = probe.check_target_cache(lib, pins)
    inventory = {}
    require(sha(lib / "lake-manifest.json") == pins["manifest_sha256"], "manifest")
    for key, rev in {**pins["package_revisions"], "mathlib": pins["source_commit"]}.items():
        base = lib if key == "mathlib" else lib / ".lake/packages" / key
        actual = subprocess.check_output(["git", "-C", base, "rev-parse", "HEAD"], text=True).strip()
        require(actual == rev, "source " + key)
        root = roots[key]
        for file in root.rglob("*"):
            if file.is_file() and file.name.endswith((".olean", ".olean.private", ".olean.server", ".ir", ".ir.sig")):
                require(file.resolve() == file, "linked cache")
                inventory[key + "/" + file.relative_to(root).as_posix()] = [file.stat().st_size, sha(file)]
    encoded = json.dumps(inventory, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    require(len(inventory) == 10823 and hash_bytes(encoded.encode()) == judge.BASE_CACHE, "Deriv cache")
    return [str(path) for path in roots.values() if path.is_dir()]


def proof_record(raw, name, roster):
    row = load(raw)
    require(type(row) is dict and set(row) == {"name", "owner", "trust", "axioms", "closure", "frame"}
            and row["name"] == name and row["owner"] == roster[name]
            and type(row["trust"]) is int and row["trust"] == 1025
            and row["axioms"] == sorted(judge.AXIOMS), "term " + name)
    used, frame = row["closure"], row["frame"]
    require(type(used) is list and all(type(x) is str and x for x in used)
            and name in used and used == sorted(set(used)), "closure " + name)
    require(type(frame) is dict and set(frame) == {"nodes", "typeRoot", "proofRoot"}
            and type(frame["nodes"]) is list and all(type(n) is list and n for n in frame["nodes"])
            and all(type(frame[k]) is int and 0 <= frame[k] < len(frame["nodes"])
                    for k in ("typeRoot", "proofRoot")), "frame " + name)
    return dict(sha256=hash_bytes(raw), nodes=len(frame["nodes"]),
                dependencies=sorted((set(used) & set(roster)) - {name}))


def diagnostic(label, raw):
    # Both original Linux runs and the local replay gave the same complete messages.
    require(raw == read_source(HERE, label + ".expected.txt"), "diagnostic " + label)


def check_commands(records, modules, roster):
    labels = ["version", *modules, *roster, "OddFalse", "Rejected", "fresh"]
    require(len(labels) == 97 and list(records) == labels, "command roster")
    for label, (status, digest, _) in records.items():
        expected = 1 if label in ("OddFalse", "Rejected") else 0
        require(type(status) is int and status == expected, "exit status " + label)
        if label == "fresh":
            require(digest == hash_bytes(b""), "kernel output")


def run(binary, lib, out):
    out.mkdir(mode=0o700)
    src, obj = out / "source", out / "objects"
    src.mkdir()
    obj.mkdir()
    roster, expected_terms = reference()
    pins, frozen = prepare(src)
    bins = pins["linux_bins"] if platform.system() == "Linux" else frozen["darwin_bins"]
    for name, digest in bins.items():
        require(sha(binary / name) == digest, "binary " + name)
    env = dict(PATH=str(binary) + ":/usr/bin:/bin", LC_ALL="C", TZ="UTC", LEAN_NUM_THREADS="2",
               HOME=str(out), LEAN_PATH=os.pathsep.join([str(obj), *library_paths(lib, pins)]))
    records = {}
    terms = {}

    def command(label, args, expected=0, **extra):
        require(label not in records, "duplicate command")
        start = time.monotonic()
        result = subprocess.run(args, cwd=src, env={**env, **extra}, capture_output=True,
                                timeout=1800, stdin=subprocess.DEVNULL)
        (out / (label + ".stdout")).write_bytes(result.stdout)
        (out / (label + ".stderr")).write_bytes(result.stderr)
        records[label] = [result.returncode, hash_bytes(result.stdout), time.monotonic() - start]
        probe.save(out / "commands.json", records)
        require(result.returncode == expected and not result.stderr, label)
        return result.stdout

    lean = [binary / "lean", "-j", "2", "-DwarningAsError=true", "-R", src]
    require(command("version", [binary / "lean", "--githash"]).decode().strip() == pins["stock_commit"], "Lean")
    modules = """CoordinateModel CoordinateProof OddModel OddProof OddCheck FiniteModel FiniteProof
        SignedModel SignedProof Inner Peak Reduction Raw Intervals PowerGap Layers Word Additive
        Decoded EventBound Magnitude Width Padding Report Complete CandidateAudit Controls""".split()
    modules = pins["stock_compile_order"] + modules
    for name in modules:
        print(name, flush=True)
        dst = obj / (name + ".olean")
        raw = command(name, [*lean, "-o", dst, name + ".lean"])
        require(dst.is_file(), name)
        if name == "CandidateAudit":
            require(raw == read_source(HERE, "STATEMENTS.txt"), "statement or axiom drift")
        elif name == "OddCheck":
            judge.axioms(raw.decode(), judge.THEOREMS)
        elif name == "OddProof":
            judge.axioms(raw.decode(), ["sharp"])
        elif name != "EventAudit":
            require(not raw.strip(), "unexpected output " + name)
    for name in roster:
        raw = command(name, [*lean, "Terms.lean"], A2_DECLARATION=name)
        terms[name] = proof_record(raw, name, roster)
    diagnostic("OddFalse", command("OddFalse", [*lean, "OddFalse.lean"], 1))
    (src / "Rejected.lean").write_bytes(read_source(HERE, "Rejected.lean.txt"))
    diagnostic("Rejected", command("Rejected", [*lean, "Rejected.lean"], 1))
    print("Replay all imports of Controls", flush=True)
    require(not command("fresh", [binary / "leanchecker", "--fresh", "Controls"]).strip(), "fresh output")
    check_commands(records, modules, roster)
    validate(roster, terms)
    require(terms == expected_terms, "proof terms changed")
    probe.save(out / "terms.json", terms)
    read_source(out, "terms.json")
    print("passed", len(terms), "typed statements")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("bin", "library", "out"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    run(args.bin.resolve(), args.library.resolve(), args.out.resolve())
