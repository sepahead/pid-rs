"""Verify the stored extension. Add --execute for real Lean and kernel calls."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

HOME = Path(__file__).resolve().parent
PIN = "d0c24217e277c89e3a680e129b383c7a6abb1418c659e805090041a73b45aa2a"
COUNTS = {
    "Components": (20, 14), "TargetChain": (21, 16),
    "AvailabilityOrder": (26, 14), "PairOrder": (18, 14), "MaskChecks": (17, 10),
}
MODULES = (*COUNTS, "Checks")
CASES = (
    "difference cost reconstruction sources conditional chain subset total "
    "increment removal pool pair separate copies support reveal unused"
).split()
SUCCESS = "68 further named theorems, 17 applications and 17 refusals, both event changes rejected, fresh kernel replay"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(x):
    return sha256(x).hexdigest()


def read():
    manifest = (HOME / "Proof.sha256").read_bytes()
    require(digest(manifest) == PIN, "extension manifest")
    files = {}
    for line in manifest.decode().splitlines():
        checksum, name = line.split("  ")
        p = HOME / name
        require(name not in files and p.is_file() and not p.is_symlink(), "path")
        files[name] = p.read_bytes()
        require(digest(files[name]) == checksum, "changed " + name)
    require(len(files) == 19, "file count")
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
        if module == "Checks":
            require(src.count("\nexample ") == len(CASES), "application count")
            continue
        require(re.findall(r"^namespace (\w+)$", src, re.M) == ["PidOrder"], "namespace")
        kinds = []
        for kind, name in re.findall(r"^(theorem|def) (\w+)", src, re.M):
            key = "PidOrder." + name
            require(key not in items, "duplicate name")
            kinds.append(kind)
            items[key] = [module, kind]
        require((len(kinds), kinds.count("theorem")) == COUNTS[module], "kind count")
    require(list(items.items()) == list(index.items()) and len(index) == 102, "source declarations")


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
    lines = re.findall(r"^ExtWrong\.lean:(\d+):\d+: error: (.+)$", text, re.M)
    require(
        len(lines) == len(CASES) == text.count("error:") == text.count("but is expected to have type")
        == text.count("has type\n") and "warning:" not in text, "diagnostics",
    )
    for (lo, hi), (line, why) in zip(bounds, lines, strict=True):
        require(lo <= int(line) <= hi, "failure site")
        require(why == "Type mismatch", "failure reason")


def intersection(raw, changed, report):
    src = raw.decode()
    for old, new in [
        ("X j = X k ∨ Z j = Z k", "X j = X k ∧ Z j = Z k"),
        ("Or.inl rfl", "⟨rfl, rfl⟩"),
    ]:
        require(src.count(old) == 2, "predicate count")
        src = src.replace(old, new)
    require(src.encode() == changed, "both edits")
    diagnostics = report.decode()
    positions = re.findall(r"^PairOrder\.lean:(\d+):2: error: unsolved goals$", diagnostics, re.M)
    require(positions == ["67", "68"] and diagnostics.count("error:") == 2, "pool diagnostics")
    plain = "X false a = X false k ∨ X true a = X true k"
    joint = "(" + plain + ") ∧ T a = T k"
    goals = re.findall(r"^⊢ (.+)\n    (.+)$", diagnostics, re.M)
    require(len(goals) == 2, "goal count")
    for event, (left, right) in zip((plain, joint), goals, strict=True):
        require(left == f"(∑ a, if {event} then P.p a else 0) =", "union sum")
        require(right == f"∑ a, if {event.replace('∨', '∧')} then P.p a else 0", "intersection sum")


def inspect(files, core):
    packet = core["read"]()
    base, prior = core["inspect"](packet)
    modules = {m: files[m + ".lean"] for m in MODULES}
    index = json.loads(files["baseline/index.json"])
    require(prior.keys().isdisjoint(index), "repeated declaration")
    roster(modules, index)
    axioms = core["axioms"]
    observe = core["types_and_terms"]
    refuse = core["refuse"]
    a, t, p = [files["baseline/" + m + ".txt"] for m in core["QUERIES"]]
    axioms(a, index)
    observe(t, p, index)
    apps = modules["Checks"]
    edits = json.loads(files["development/changes.json"])
    bad = files["development/ExtWrong.lean.txt"]
    msg = files["development/ExtWrong.txt"]
    raw = base["Availability"]
    altered = files["development/Intersection.lean.txt"]
    pools = files["development/PairOrder.txt"]
    applications(apps, edits, bad, msg)
    intersection(raw, altered, pools)
    refuse(lambda: roster(modules, {}), "source declarations")
    refuse(lambda: roster({**modules, "Checks": apps + b"\nexample : True := trivial\n"}, index), "application count")
    refuse(lambda: roster({**modules, "Checks": apps + b"\nset_option pp.proofs false\n"}, index), "options")
    refuse(lambda: roster({**modules, "Checks": apps + b"\naxiom cheat : False\n"}, index), "trust route")
    refuse(lambda: axioms(a.replace(b"choice", b"choice2", 1), index), "unexpected axiom")
    refuse(lambda: observe(t, files["development/prior-display.txt"], index), "elision or shortcut")
    refuse(lambda: observe(t, p + b"sorryAx", index), "elision or shortcut")
    refuse(lambda: applications(apps, edits[:-1], bad, msg), "mutation roster")
    refuse(lambda: applications(apps, edits, apps, msg), "altered source")
    refuse(lambda: applications(apps, edits, bad, b""), "diagnostics")
    refuse(lambda: applications(apps, edits, bad, msg.replace(b":16:", b":1:", 1)), "failure site")
    refuse(lambda: applications(apps, edits, bad, msg.replace(b"Type mismatch", b"Other", 1)), "failure reason")
    refuse(lambda: intersection(raw, raw, pools), "both edits")
    refuse(lambda: intersection(raw, altered, pools.replace(b":67:", b":52:")), "pool diagnostics")
    refuse(lambda: intersection(raw, altered, pools.replace("∨".encode(), "∧".encode())), "union sum")
    refuse(lambda: intersection(raw, altered, pools.replace("∧".encode(), "∨".encode(), 1)), "intersection sum")
    print("102 further names, 68 theorem entries, 17 changed types, 2 changed events and 16 reader refusals")
    return packet, {**base, **modules}, index


def query(verb, names):
    code = "import MaskChecks\n\n"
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
    negative = dest / "intersection"
    negative.mkdir()

    def objects():
        return {p.relative_to(dest): digest(p.read_bytes()) for p in dest.rglob("*.olean")}

    def step(tag, cmd, work, expected=b"", status=0):
        local = [str(work)] if work == negative else []
        proc = subprocess.run(
            cmd, env={**env, "LEAN_PATH": os.pathsep.join(local + search)}, cwd=work,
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
        tag = ("intersection/" if work == negative else "") + name
        step(tag, cmd + [path.name], work, expected, status)
        require(path.read_bytes() == src, "source changed")
        if emit and status == 0:
            require(obj.is_file() and obj.stat().st_size > 0, "missing object")
            products[obj.relative_to(dest)] = digest(obj.read_bytes())
        require(products == objects(), "object set changed")

    for name in (*core["COUNTS"], *MODULES):
        launch(name, sources[name])
    for name, verb in core["QUERIES"].items():
        launch(name, query(verb, index), files["baseline/" + name + ".txt"], emit=False)
    launch("ExtWrong", files["development/ExtWrong.lean.txt"], files["development/ExtWrong.txt"], 1, False)
    launch("Availability", files["development/Intersection.lean.txt"], work=negative)
    launch("AvailabilityOrder", sources["AvailabilityOrder"], work=negative)
    launch("PairOrder", sources["PairOrder"], files["development/PairOrder.txt"], 1, work=negative)
    step("replay", [binary / "leanchecker", "-v", "--fresh", "Checks"], dest,
         b"replaying Checks with --fresh\n")
    require(order == [
        *core["COUNTS"], *MODULES, *core["QUERIES"], "ExtWrong", "intersection/Availability",
        "intersection/AvailabilityOrder", "intersection/PairOrder", "replay",
    ], "launch order")
    require(products == objects() and len(products) == 14, "object change")
    require(core["read"]() == packet and read() == files, "packet changed")
    print(SUCCESS)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--execute", nargs=2, type=Path, metavar=("LEAN_BIN", "MATHLIB"))
    args = cli.parse_args()
    inputs = read()
    base = runpy.run_path(str(HOME.parent / "replay.py"))
    records, modules, names = inspect(inputs, base)
    if args.execute:
        with tempfile.TemporaryDirectory() as work:
            execute(inputs, base, records, modules, names,
                    *(p.resolve(strict=True) for p in args.execute), Path(work).resolve())
    else:
        print("Stored records only. No compiler or kernel run.")
