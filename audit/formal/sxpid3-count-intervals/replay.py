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
sys.path[:0] = [str(OLD), str(ODD)]
import probe
import judge

require = probe.require
sha = probe.digest


def hash_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def unique(entries):
    data = dict(entries)
    require(len(data) == len(entries), "duplicate field")
    return data


def load(raw):
    return json.loads(raw, object_pairs_hook=unique, parse_constant=lambda x: sys.exit(x))


def prepare(src):
    pins = load((OLD / "origins.json").read_bytes())
    frozen = load((MEANS / "FROZEN.json").read_bytes())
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


def run(binary, lib, out):
    out.mkdir(mode=0o700)
    src, obj = out / "source", out / "objects"
    src.mkdir()
    obj.mkdir()
    pins, frozen = prepare(src)
    bins = pins["linux_bins"] if platform.system() == "Linux" else frozen["darwin_bins"]
    for name, digest in bins.items():
        require(sha(binary / name) == digest, "binary " + name)
    env = dict(PATH=str(binary) + ":/usr/bin:/bin", LC_ALL="C", TZ="UTC", LEAN_NUM_THREADS="2",
               HOME=str(out), LEAN_PATH=os.pathsep.join([str(obj), *library_paths(lib, pins)]))
    records = {}
    terms = {}

    def command(label, args, expected=0, **extra):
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
    roster = load((HERE / "statements.json").read_bytes())
    require(len(roster) == 41, "theorem inventory")
    modules = """CoordinateModel CoordinateProof OddModel OddProof OddCheck FiniteModel FiniteProof
        SignedModel SignedProof Inner Peak Reduction Raw Intervals PowerGap Layers Word Additive
        Decoded EventBound Magnitude Width Padding Report Complete CandidateAudit Controls""".split()
    for name in pins["stock_compile_order"] + modules:
        print(name, flush=True)
        dst = obj / (name + ".olean")
        raw = command(name, [*lean, "-o", dst, name + ".lean"])
        require(dst.is_file(), name)
        if name == "CandidateAudit":
            require(raw == (HERE / "STATEMENTS.txt").read_bytes(), "statement or axiom drift")
        elif name == "OddCheck":
            judge.axioms(raw.decode(), judge.THEOREMS)
        elif name == "OddProof":
            judge.axioms(raw.decode(), ["sharp"])
        elif name != "EventAudit":
            require(not raw.strip(), "unexpected output " + name)
    for name, owner in roster.items():
        raw = command(name, [*lean, "Terms.lean"], A2_DECLARATION=name)
        row = load(raw)
        node = row["frame"]
        require(row["name"] == name and row["owner"] == owner and row["trust"] == 1025
                and row["axioms"] == sorted(judge.AXIOMS) and name in row["closure"]
                and all(type(node[k]) is int and 0 <= node[k] < len(node["nodes"])
                        for k in ("typeRoot", "proofRoot")), "term " + name)
        terms[name] = dict(sha256=hash_bytes(raw), nodes=len(node["nodes"]),
                           dependencies=sorted((set(row["closure"]) & set(roster)) - {name}))
    bad = command("OddFalse", [*lean, "OddFalse.lean"], 1).decode()
    require(bad.count("error:") == 1 and "error: Type mismatch" in bad and "tooSmallAtHalf" in bad
            and "¬" in bad.split("but is expected to have type", 1)[-1], "reversed tail")
    # Reject the opposite conclusion for each of four distinct report defects.
    # An import failure or a timeout is not evidence that the proposition is false.
    shutil.copyfile(HERE / "Rejected.lean.txt", src / "Rejected.lean")
    rejected = command("Rejected", [*lean, "Rejected.lean"], 1).decode()
    parts = rejected.split("Rejected.lean:")
    require(len(parts) == 5 and not parts[0] and rejected.count("error:") == 4, "negative controls")
    for line, part in zip((6, 9, 12, 15), parts[1:], strict=True):
        require(part.startswith(f"{line}:2: error: Type mismatch\n  rejection\nhas type\n")
                and " = false\nbut is expected to have type\n" in part
                and part.rstrip().endswith(" = true"), f"false report at line {line}")
    print("Replay all imports of Controls", flush=True)
    require(not command("fresh", [binary / "leanchecker", "--fresh", "Controls"]).strip(), "fresh output")
    require(terms == load((HERE / "terms.json").read_bytes()), "proof terms changed")
    probe.save(out / "terms.json", terms)
    print("passed", len(terms), "typed statements")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("bin", "library", "out"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    run(args.bin.resolve(), args.library.resolve(), args.out.resolve())
