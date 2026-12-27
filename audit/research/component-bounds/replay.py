"""Verify the stored component proofs. Add --execute for real Lean and kernel calls."""
import argparse
import gzip
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

HOME = Path(__file__).resolve().parent
PRIOR = HOME.parent / "statement-proofs"
PIN = "78b6d2c34e155dbd477642b865154a90f169d0b32a6f05038b726ab1363c5e83"
COUNTS = {
    "BoxOrder": (21, 16),
    "BoxIntegral": (10, 7),
    "BoxBounds": (12, 12),
    "BoxSupport": (24, 18),
    "Relabel": (7, 5),
    "Permutation": (12, 8),
    "XorAtoms": (14, 10),
    "Switch": (15, 8),
    "SwitchRate": (9, 9),
    "Envelope": (7, 7),
    "Moment": (9, 6),
    "TaylorPair": (8, 6),
    "TaylorPolynomial": (8, 6),
    "TaylorShift": (6, 4),
    "TaylorBounds": (7, 7),
    "TaylorAtom": (5, 5),
    "Differences": (9, 8),
    "Quadratic": (9, 4),
    "WidthDomain": (7, 5),
    "RationalPair": (12, 9),
    "Quadrature": (8, 5),
    "OddPrimitive": (10, 9),
    "OddShift": (2, 2),
    "OddBounds": (3, 3),
    "MomentApplication": (6, 3),
    "MixtureApplication": (5, 4),
    "SmallWidth": (12, 7),
    "PositiveDifference": (5, 4),
    "StrictPrimitive": (5, 5),
    "Mixture": (4, 4),
    "Nested": (3, 3),
    "LogSeries": (9, 5),
    "RangeReduction": (9, 5),
    "LogGuarantee": (9, 8),
}
MODULES = (*COUNTS, "BoxChecks")
DEPENDENCIES = ("FaultTolerantInformation", "OrderSum", "SourceOrder", "FaultScore", "Components")
CASES = (
    "posterior rename renamedMean components vanishing localDirection mean zeroMean "
    "meanDirection parity parityMean inverse integral maxima single rectangle "
    "second envelope switch order moments moment tighter scaledVariance "
    "basic weights lower power odd exactOne exactTwo exactThree "
    "signed endpoints zero tail relative exactWidth short positiveMean "
    "emptyAxis absent zeroScale"
).split()
SUCCESS = "227 named theorems, 43 applications and 43 refusals, fresh component kernel replay"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(x):
    return sha256(x).hexdigest()


def read():
    manifest = (HOME / "Proof.sha256").read_bytes()
    require(digest(manifest) == PIN, "component manifest")
    files = {}
    for line in manifest.decode().splitlines():
        checksum, name = line.split("  ")
        p = HOME / name
        require(name not in files and p.is_file() and not p.is_symlink(), "path")
        files[name] = p.read_bytes()
        require(digest(files[name]) == checksum, "changed " + name)
    require(len(files) == 62, "file count")
    require({p.stem for p in HOME.glob("*.lean")} == set(MODULES), "module roster")
    return files


def roster(modules, index):
    items = {}
    for module, raw in modules.items():
        src = raw.decode()
        require(not re.search(
            r"\b(sorry|axiom|admit|unsafe|partial|native_decide|run_cmd|macro|extern)\b", src,
        ), "trust route")
        require(re.findall(r"^set_option.*", src, re.M) == ["set_option autoImplicit false"], "options")
        if module == "BoxChecks":
            require(src.count("\nexample ") == len(CASES), "application count")
            continue
        require(re.findall(r"^namespace (\w+)$", src, re.M) == ["PidOrder"], "namespace")
        kinds = []
        for kind, name in re.findall(r"^(theorem|def|structure|abbrev) (\w+)", src, re.M):
            key = "PidOrder." + name
            require(key not in items, "duplicate name")
            kinds.append(kind)
            items[key] = [module, kind]
        require((len(kinds), kinds.count("theorem")) == COUNTS[module], "kind count")
    require(list(items.items()) == list(index.items()) and len(index) == 301, "source declarations")


def applications(raw, edits, changed, report):
    require([key for key, _, _ in edits] == CASES, "mutation roster")
    src = raw.decode()
    bounds = []
    for key, old, new in edits:
        marker = "-- " + key + "\nexample "
        require(src.count(marker) == 1 and old != new and "\n" not in old + new, "bad marker")
        start = src.index(marker)
        end = (src + "\n\n").index("\n\n", start)
        require(src[start:end].count(old) == 1, "mutation input")
        bounds.append((src.count("\n", 0, start) + 2, src.count("\n", 0, end) + 1))
        src = src[:start] + src[start:end].replace(old, new) + src[end:]
    require(src.encode() == changed, "altered source")
    text = report.decode()
    lines = re.findall(r"^BoxWrong\.lean:(\d+):\d+: error: (.+)$", text, re.M)
    require(
        len(lines) == len(CASES) == text.count("error:") == text.count("but is expected to have type")
        == text.count("has type\n") and "warning:" not in text, "diagnostics",
    )
    for (lo, hi), (line, why) in zip(bounds, lines, strict=True):
        require(lo <= int(line) <= hi, "failure site")
        require(why == "Type mismatch", "failure reason")


def terms(block):
    data = gzip.decompress(block)
    require(len(data) == 56_498_890 and digest(data) ==
            "97c52e83b94a213c0806232852f011d703ccde04cc6c2d225da5db72085741a0",
            "raw proof record")
    return data


def inspect(files, core, ext):
    packet, base, extra = ext["inspect"](ext["read"](), core)
    prior = json.loads(packet["baseline/index.json"])
    modules = {m: files[m + ".lean"] for m in MODULES}
    index = json.loads(files["baseline/index.json"])
    require((prior.keys() | extra.keys()).isdisjoint(index), "repeated declaration")
    roster(modules, index)
    axioms = core["axioms"]
    observe = core["types_and_terms"]
    refuse = core["refuse"]
    a = files["baseline/Observe.txt"]
    t = files["baseline/Types.txt"]
    p = terms(files["baseline/Terms.txt.gz"])
    axioms(a, index)
    observe(t, p, index)
    apps = modules["BoxChecks"]
    edits = json.loads(files["development/changes.json"])
    bad = files["development/BoxWrong.lean.txt"]
    msg = files["development/BoxWrong.txt"]
    applications(apps, edits, bad, msg)
    refuse(lambda: roster(modules, {}), "source declarations")
    refuse(lambda: roster({**modules, "BoxChecks": apps + b"\nexample : True := trivial\n"}, index),
           "application count")
    refuse(lambda: roster({**modules, "BoxChecks": apps + b"\nset_option pp.proofs false\n"}, index), "options")
    refuse(lambda: roster({**modules, "BoxChecks": apps + b"\naxiom cheat : False\n"}, index), "trust route")
    refuse(lambda: axioms(a.replace(b"choice", b"choice2", 1), index), "unexpected axiom")
    refuse(lambda: axioms(a.split(b"\n", 1)[1], index), "missing declarations")
    refuse(lambda: observe(t.replace(b"@PidOrder.covered", b"@PidOrder.empty", 1), p, index), "signature order")
    refuse(lambda: observe(t, p + b"sorryAx", index), "elision or shortcut")
    refuse(lambda: observe(t, p + "⋯".encode(), index), "elision or shortcut")
    refuse(lambda: terms(gzip.compress(b"not a proof")), "raw proof record")
    refuse(lambda: applications(apps, edits[:-1], bad, msg), "mutation roster")
    refuse(lambda: applications(apps, edits, apps, msg), "altered source")
    refuse(lambda: applications(apps, edits, bad, b""), "diagnostics")
    refuse(lambda: applications(apps, edits, bad, msg.replace(b":20:", b":1:", 1)), "failure site")
    refuse(lambda: applications(apps, edits, bad, msg.replace(b"Type mismatch", b"Other", 1)), "failure reason")
    refuse(lambda: applications(apps, edits, bad, msg + b"warning: incomplete"), "diagnostics")
    print("301 names, 227 theorem entries, 43 changed types and 16 component reader refusals")
    return packet, {**base, **modules}, index



def query(verb, names):
    code = "import Permutation\nimport XorAtoms\nimport LogGuarantee\n\n"
    if verb == "#print ":
        code += "set_option pp.proofs true\nset_option pp.deepTerms true\nset_option pp.maxSteps 3000000\n"
    return (code + "".join(verb + n + "\n" for n in names)).encode()


def execute(files, core, packet, sources, index, binary, mathlib, dest):
    meta = json.loads(packet[core["HELPER"] + "observations.json"])
    env = {
        "HOME": str(dest), "TMPDIR": str(dest),
        "PATH": str(binary) + os.pathsep + os.defpath, "LANG": "C", "LC_ALL": "C",
    }
    helpers = runpy.run_path(str(core["HOME"] / core["HELPER"] / "replay.py"))
    roots, version = helpers["roots_and_versions"](binary, mathlib, meta, env)
    search = [str(dest)] + [str(v) for k, v in roots.items() if k != "lean"]
    print(version)
    for tool in ("lean", "leanchecker"):
        print(tool, helpers["identity"](binary / tool))
    order = []
    products = {}

    def objects():
        return {p.relative_to(dest): digest(p.read_bytes()) for p in dest.rglob("*.olean")}

    def step(tag, cmd, work, expected=b"", status=0):
        proc = subprocess.run(
            cmd, env={**env, "LEAN_PATH": os.pathsep.join(search)}, cwd=work,
            capture_output=True, stdin=subprocess.DEVNULL, timeout=1200 if "--fresh" in cmd else 300,
        )
        require(
            proc.returncode == status and proc.stdout == expected and not proc.stderr,
            (tag, proc.returncode, len(proc.stdout), digest(proc.stdout), proc.stdout[:300], proc.stderr[:240]),
        )
        order.append(tag)
        print(tag, status, len(expected), digest(proc.stdout), flush=True)

    def launch(name, src, expected=b"", status=0, emit=True, work=dest):
        path = work / (name + ".lean")
        obj = work / (name + ".olean")
        with path.open("xb") as file:
            file.write(src)
        cmd = [binary / "lean", "-j1", "-DwarningAsError=true"]
        require(not obj.exists(), "stale output")
        if emit:
            cmd.extend(["-o", obj.name])
        tag = name
        step(tag, cmd + [path.name], work, expected, status)
        require(path.read_bytes() == src, "source changed")
        if emit and status == 0:
            require(obj.is_file() and obj.stat().st_size > 0, "missing object")
            products[obj.relative_to(dest)] = digest(obj.read_bytes())
        require(products == objects(), "object set changed")

    for name in (*DEPENDENCIES, *MODULES):
        launch(name, sources[name])
    for name, verb in core["QUERIES"].items():
        expected = terms(files["baseline/Terms.txt.gz"]) if name == "Terms" else files["baseline/" + name + ".txt"]
        launch(name, query(verb, index), expected, emit=False)
    launch("BoxWrong", files["development/BoxWrong.lean.txt"], files["development/BoxWrong.txt"], 1, False)
    step("replay", [binary / "leanchecker", "-v", "--fresh", "BoxChecks"], dest,
         b"replaying BoxChecks with --fresh\n")
    require(order == [
        *DEPENDENCIES, *MODULES, *core["QUERIES"], "BoxWrong", "replay",
    ] and len(order) == 45, "launch order")
    require(products == objects() and len(products) == 40, "object change")
    require(core["read"]() == packet and read() == files, "packet changed")
    print(SUCCESS)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--execute", nargs=2, type=Path, metavar=("LEAN_BIN", "MATHLIB"))
    args = cli.parse_args()
    inputs = read()
    base = runpy.run_path(str(PRIOR / "replay.py"))
    records, modules, names = inspect(inputs, base, runpy.run_path(str(PRIOR / "extensions" / "replay.py")))
    if args.execute:
        with tempfile.TemporaryDirectory() as work:
            execute(inputs, base, records, modules, names,
                    *(p.resolve(strict=True) for p in args.execute), Path(work).resolve())
    else:
        print("Stored records only. No compiler or kernel run.")
