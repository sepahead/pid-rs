"""Two supplementary Lean 4.34.1 checks. No change to the historical Lean project."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ALPHA = runpy.run_path(str(HERE.parent / "three-source-alphabet-counts/replay.py"))
FINITE = runpy.run_path(str(ROOT / "scripts/check-lean-finite-convergence.py"))
STUDY = "PidFiniteConvergence"
MODULES = ("Deterministic", "Dependence", "SxEventBridge", "FractionalCover",
           "LocalContinuity", "SupportChangeContinuity", "TwoSourceCountEventBridge",
           "TwoSourceMobiusAtomBridge")
NAMES = ("swap", "strict_first", "strict_second", "sharp")
PERMITTED = ("propext", "Classical.choice", "Quot.sound")
PIN = "30a9537723a66920aa9e7730c758c0bb3f0764d022dd57826d7cf2f452bd2428"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_inputs():
    raw = (HERE / "sources.json").read_bytes()
    need(digest(raw) == PIN, "source manifest")
    paths = json.loads(raw, object_pairs_hook=ALPHA["unique"])
    need(len(paths) == 21, "file count")
    result = {}
    for rel, expected in paths.items():
        path = ROOT / rel
        need(path.resolve(strict=True) == path and path.is_file(), rel)
        data = path.read_bytes()
        need(digest(data) == expected, "source or output " + rel)
        need(path.name not in result, "duplicate basename")
        result[path.name] = data
    return result


def axioms(data, namespace, names):
    rows = {}
    for line in data.decode().replace(",\n ", ", ").splitlines():
        match = re.fullmatch("'" + namespace + r"\.(\S+)' (?:depends on axioms: \[([^\]]+)\]|"
                             r"does not depend on any axioms)", line)
        need(match and match[1] not in rows, "axiom line")
        values = tuple(match[2].split(", ")) if match[2] else ()
        need(len(values) == len(set(values)) and set(values) <= set(PERMITTED), "axiom")
        rows[match[1]] = values
    need(tuple(rows) == tuple(names) and rows, "declaration order")
    return Counter(rows.values())


def recorded(inputs):
    _, count, names = FINITE["check_sources"]()
    need(len(names) == len(set(names)) == 246 and count == 339, "source roster")
    expected = Counter({PERMITTED: 231, ("propext",): 7, (): 8})
    need(axioms(inputs["FiniteAxioms.txt"], STUDY, names) == expected, "axiom roster")
    terms = inputs["Terms.txt"].decode()
    need(tuple(re.findall(r"^theorem SymmetricResponse\.(\S+) :", terms, re.M)) == NAMES,
         "term roster")
    need("sorryAx" not in terms and "sorry" not in terms, "placeholder")
    return names


def run(inputs, names, binary, mathlib, dest):
    meta, _, _, _ = ALPHA["original"]()
    env = {"PATH": str(binary) + os.pathsep + os.defpath, "LC_ALL": "C", "LANG": "C",
           "HOME": str(dest), "TMPDIR": str(dest)}
    roots, version = ALPHA["roots_and_versions"](binary, mathlib, meta, env)
    need(meta["toolchain"]["revision"] == "5045d0056413266e57c625dcd7c365b10e377c52"
         and meta["mathlib"]["revision"] == "d13f23b723b8a846827a245b89c10fc7d3f11612",
         "stock revisions")
    print(version, flush=True)
    env["LEAN_PATH"] = os.pathsep.join([str(dest)] + [str(v) for k, v in roots.items() if k != "lean"])
    for tool in ("lean", "leanchecker"):
        print(tool, ALPHA["identity"](binary / tool), flush=True)
    steps = []

    def invoke(label, cmd, code=0, expected=b""):
        proc = subprocess.run(cmd, cwd=dest, env=env, stdin=subprocess.DEVNULL,
                              capture_output=True, timeout=1500 if "--fresh" in cmd else 300)
        if proc.returncode != code or proc.stderr or (expected is not None and proc.stdout != expected):
            raise ValueError((label, proc.returncode, proc.stderr[:800], proc.stdout[:900]))
        steps.append(label)
        print(label, code, len(proc.stdout), digest(proc.stdout), flush=True)
        return proc.stdout

    def compile_lean(name, text, *, output=False, **criteria):
        with (dest / (name + ".lean")).open("xb") as source:
            source.write(text)
        command = [binary / "lean", "-j1", "-DwarningAsError=true"]
        obj = dest / (name + ".olean")
        if output:
            need(not obj.exists(), "stale output")
            command += ["-o", name + ".olean"]
        data = invoke(name, command + [name + ".lean"], **criteria)
        if output:
            need(obj.is_file() and obj.stat().st_size > 0, "missing object")
        return data

    def fresh(name):
        invoke("fresh " + name, [binary / "leanchecker", "-v", "--fresh", name],
               expected=f"replaying {name} with --fresh\n".encode())

    (dest / STUDY).mkdir()
    for module in MODULES:
        compile_lean(STUDY + "/" + module, inputs[module + ".lean"], output=True)
    for suffix in ("", "SemanticContract", "SxPid2AtomSemanticContract"):
        name = STUDY + suffix
        compile_lean(name, inputs[name + ".lean"], output=True)
    queries = "import PidFiniteConvergence\n" + "".join(
        f"#print axioms PidFiniteConvergence.{n}\n" for n in names)
    data = compile_lean("ReadAll", queries.encode(), expected=inputs["FiniteAxioms.txt"])
    print("Finite declarations", len(names), axioms(data, STUDY, names))
    old = "∀ᶠ n in atTop, 0 < u n := by".encode()
    changed = "∀ᶠ n in atTop, u n < 0 := by".encode()
    source = inputs["Deterministic.lean"]
    need(source.count(old) == 1, "wrong sign target")
    compile_lean("Wrong", source.replace(old, changed), code=1, expected=inputs["Wrong.out"])
    forged = (b"import PidFiniteConvergence\nnamespace PidFiniteConvergence\n"
              b"axiom impossible : False\ntheorem wrong : False := impossible\n#print axioms wrong\n")
    result = compile_lean("Forged", forged,
                          expected=b"'PidFiniteConvergence.wrong' depends on axioms: [impossible]\n")
    try:
        axioms(result, STUDY, ("wrong",))
    except ValueError as exc:
        need(str(exc) == "axiom", "incorrect rejection")
    else:
        raise ValueError("accepted extra axiom")
    fresh(STUDY)

    for name in ("SymmetricModel", "SymmetricProof"):
        compile_lean(name, inputs[name + ".lean"], output=True)
    data = compile_lean("SymmetricChecks", inputs["SymmetricChecks.lean"], output=True, expected=None)
    need(axioms(data, "SymmetricResponse", NAMES) == Counter({PERMITTED: 4}), "comparison axioms")
    queries = "import SymmetricProof\n" + "".join(f"#print SymmetricResponse.{n}\n" for n in NAMES)
    compile_lean("Show", queries.encode(), expected=inputs["Terms.txt"])
    for name in ("FalseDirection", "FalseCorner"):
        compile_lean(name, inputs[name + ".lean.txt"], code=1, expected=inputs[name + ".out"])
    fresh("SymmetricChecks")
    need(len(steps) == len(set(steps)) == 22, "execution roster")
    need(read_inputs() == inputs, "changed inputs")
    print("Two fresh replays, 246 finite-alphabet theorems, four analytic declarations and four rejections")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean-bin", type=Path)
    parser.add_argument("--mathlib", type=Path)
    parser.add_argument("--read-only", action="store_true")
    args = parser.parse_args()
    inputs = read_inputs()
    names = recorded(inputs)
    if args.read_only:
        need(args.lean_bin is None and args.mathlib is None, "unexpected tool argument")
        print("Read the source names and recorded responses only. No Lean execution.")
        return
    if not (args.lean_bin and args.mathlib):
        parser.error("supply --lean-bin and --mathlib or request --read-only")
    with tempfile.TemporaryDirectory(prefix="pid-proof-replay-") as folder:
        run(inputs, names, args.lean_bin.resolve(strict=True), args.mathlib.resolve(strict=True),
            Path(folder).resolve())


if __name__ == "__main__":
    main()
