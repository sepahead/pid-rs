"""Read the finite results. --execute starts Lean and a fresh kernel replay."""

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
PIN = "78dfa4085b5ee8860029e4ee9adecdf0853de8248b04f768ead46a57a51c93bd"
OLD = "../fault-tolerant-shared-exclusions/lean/FaultTolerantInformation.lean"
HELPER = "../three-source-alphabet-counts/"
COUNTS = {
    "FaultTolerantInformation": (21, 12),
    "OrderSum": (14, 10),
    "SourceOrder": (38, 22),
    "FaultScore": (21, 12),
    "Decision": (43, 27),
    "Availability": (28, 15),
}
MODULES = (*COUNTS, "Applications")
QUERIES = {"Observe": "#print axioms ", "Types": "#check @", "Terms": "#print "}
ALLOWED = frozenset({"propext", "Classical.choice", "Quot.sound"})
EXAMPLES = (
    "A4 A5 A6 A7 J1 J2 J4 J3-local J3-score J3-full J3-cost A1 G3 G3-minimum "
    "G4 G9 J5 J5-atoms J5-independent"
).split()
SUCCESS = "98 named theorems, 19 applications and 19 refusals, extra axiom rejected, fresh kernel replay"


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return sha256(data).hexdigest()


def read():
    blob = (HOME / "Proof.sha256").read_bytes()
    need(digest(blob) == PIN, "manifest identity")
    files = {}
    for row in blob.decode().splitlines():
        key, name = row.split("  ")
        p = HOME / name
        need(name not in files and p.is_file() and not p.is_symlink(), "path")
        files[name] = p.read_bytes()
        need(digest(files[name]) == key, "identity " + name)
    need(len(files) == 22, "files")
    need({p.stem for p in HOME.glob("*.lean")} == set(MODULES[1:]), "module roster")
    return files


def prepare(files):
    source = files[OLD]
    old = b"import Mathlib.Data.Real.Basic\n"
    new = b"import Mathlib.Basic.Real.Basic\n"
    need(source.count(old) == 1 and new not in source, "old import")
    updated = source.replace(old, new)
    need(
        digest(updated) == "f5d902bb0b7d19c1853498b15b9c390e83eceff7017b5cf3698f7b84e51ddde5",
        "adapted import",
    )
    return {MODULES[0]: updated, **{m: files[m + ".lean"] for m in MODULES[1:]}}


def names_check(sources, index):
    need(len(index) == 165, "name count")
    items = {}
    for module, raw in sources.items():
        src = raw.decode()
        need(
            not re.search(
                r"\b(sorry|axiom|admit|unsafe|partial|native_decide|run_cmd|macro|extern)\b",
                src,
            ),
            "trust route",
        )
        need(
            all(s == "set_option autoImplicit false" for s in src.splitlines() if s.startswith("set_option")),
            "local option",
        )
        if module == "Applications":
            need(src.count("\nexample ") == 19, "example count")
            continue
        ns, = re.findall(r"^namespace (\w+)$", src, re.M)
        matches = re.findall(r"^(?:noncomputable )?(theorem|abbrev|structure|def) (\w+)", src, re.M)
        for k, n in matches:
            name = ns + "." + n
            need(name not in items, "duplicate name")
            items[name] = [module, k]
    for inst in ("PidOrder.instPartialOrderNode", "PidOrder.instFintypeNode"):
        items[inst] = ["SourceOrder", "instance"]
    need(list(items.items()) == list(index.items()), "source declarations")
    for module, expected in COUNTS.items():
        kinds = [k for owner, k in index.values() if owner == module]
        need((len(kinds), kinds.count("theorem")) == expected, "kind count")


def axioms(data, names):
    rows = data.decode().replace(",\n ", ", ").splitlines()
    need(len(rows) == len(names) > 0, "missing declarations")
    for row, name in zip(rows, names, strict=True):
        prefix = "'" + name + "' "
        need(row.startswith(prefix), "axiom order")
        payload = row[len(prefix):]
        if payload == "does not depend on any axioms":
            continue
        found = re.fullmatch(r"depends on axioms: \[([^\]]+)\]", payload)
        need(found, "axiom syntax")
        terms = found[1].split(", ")
        need(len(terms) == len(set(terms)) and set(terms) <= ALLOWED, "unexpected axiom")


def types_and_terms(types, terms, index):
    for raw in (types, terms):
        need(
            not any(x in raw.decode() for x in ("⋯", "...", "sorry", "unsafeCast", "ofReduceBool")),
            "elision or shortcut",
        )
    need(re.findall(r"^@?([\w.]+) :", types.decode(), re.M) == list(index), "signature order")
    shown = list(re.finditer(
        r"^(?:@\[\w+\] )?(theorem|def|structure) (\w+\.\w+)\b", terms.decode(), re.M,
    ))
    need([item[2] for item in shown] == list(index), "term order")
    body = terms.decode()
    for i, match in enumerate(shown):
        kind = index[match[2]][1]
        expect = "def" if kind in {"instance", "abbrev"} else kind
        need(match[1] == expect, "term kind")
        end = shown[i+1].start() if i + 1 < len(shown) else len(body)
        shown_body = body[match.end():end]
        if expect == "structure":
            need("fields:\n" in shown_body and "constructor:\n" in shown_body, "structure")
        else:
            need(" :=\n" in shown_body and shown_body.split(" :=\n", 1)[1].strip(), "body")


def changed_cases(applications, changes, changed, report):
    need([key for key, _, _ in changes] == EXAMPLES, "mutation roster")
    src = applications.decode()
    locations = []
    for key, original, altered in changes:
        marker = "-- " + key + "\nexample "
        need(src.count(marker) == 1 and original != altered, "marker")
        start = src.index(marker)
        end = src.index("\n\n", start)
        need(src[start:end].count(original) == 1, "mutation input")
        src = src[:start] + src[start:end].replace(original, altered) + src[end:]
        locations.append((src.count("\n", 0, start) + 2, src.count("\n", 0, end) + 1))
    need(src.encode() == changed, "altered source")
    rows = report.decode()
    messages = re.findall(r"^Changed\.lean:(\d+):\d+: error: (.+)$", rows, re.M)
    need(
        len(messages) == 19 == rows.count("error:") == rows.count("but is expected to have type")
        and rows.count("has type\n") == 19 and "warning:" not in rows,
        "failure count",
    )
    for (low, high), (line, why) in zip(locations, messages, strict=True):
        need(low <= int(line) <= high, "failure site")
        need(why in {"Type mismatch", "Application type mismatch: The argument"}, "failure reason")


def query(verb, names):
    code = "import FaultScore\nimport Availability\n"
    if verb == "#print ":
        code += "set_option pp.proofs true\n"
    return (code + "\n" + "".join(verb + n + "\n" for n in names)).encode()


def refuse(test, message):
    try:
        test()
    except ValueError as ex:
        need(str(ex) == message, ("wrong rejection", str(ex), message))
        return
    raise ValueError("missed " + message)


def inspect(files):
    sources = prepare(files)
    index = json.loads(files["baseline/index.json"])
    names_check(sources, index)
    a, t, p = [files["baseline/" + m + ".txt"] for m in QUERIES]
    axioms(a, index)
    types_and_terms(t, p, index)
    apps = sources["Applications"]
    changes = json.loads(files["development/changes.json"])
    altered = files["development/Changed.lean.txt"]
    log = files["development/Changed.txt"]
    changed_cases(apps, changes, altered, log)
    bad = files["development/Extra.txt"]
    refuse(lambda: axioms(bad, ["altered"]), "unexpected axiom")
    refuse(lambda: axioms(a.replace(b"choice", b"choice2", 1), index), "unexpected axiom")
    refuse(lambda: axioms(a, list(reversed(index))), "axiom order")
    refuse(lambda: axioms(b"", ()), "missing declarations")
    refuse(lambda: axioms(a.split(b"\n", 1)[1], index), "missing declarations")
    refuse(lambda: types_and_terms(t, files["development/prior-display.txt"], index), "elision or shortcut")
    refuse(lambda: types_and_terms(t, p + b"sorryAx", index), "elision or shortcut")
    refuse(lambda: types_and_terms(t.split(b"\n", 1)[1], p, index), "signature order")
    refuse(lambda: types_and_terms(t, p.split(b"\n", 1)[1], index), "term order")
    refuse(lambda: names_check({**sources, "OrderSum": b"axiom added : False\n"}, index), "trust route")
    refuse(lambda: names_check({**sources, "OrderSum": b"set_option linter.all false\n"}, index), "local option")
    refuse(lambda: names_check({**sources, "OrderSum": b"namespace PidOrder\n"}, index), "source declarations")
    refuse(lambda: names_check(sources, {}), "name count")
    refuse(lambda: changed_cases(apps, changes[:-1], altered, log), "mutation roster")
    refuse(lambda: changed_cases(apps, changes, apps, log), "altered source")
    refuse(lambda: changed_cases(apps, changes, altered, b""), "failure count")
    refuse(lambda: changed_cases(apps, changes, altered, log.replace(b":16:", b":1:", 1)), "failure site")
    refuse(lambda: changed_cases(apps, changes, altered, log.replace(b"Type mismatch", b"Launch error", 1)), "failure reason")
    print("165 names, 98 theorem entries, 19 changed types and 18 reader refusals")
    return sources, index


def execute(files, sources, index, binary, mathlib, dest):
    meta = json.loads(files[HELPER + "observations.json"])
    need(
        meta["toolchain"]["revision"] == "5045d0056413266e57c625dcd7c365b10e377c52"
        and meta["mathlib"]["revision"] == "d13f23b723b8a846827a245b89c10fc7d3f11612",
        "toolchain revisions",
    )
    env = {
        "HOME": str(dest), "TMPDIR": str(dest),
        "PATH": str(binary) + os.pathsep + os.defpath, "LANG": "C", "LC_ALL": "C",
    }
    # Import the already pinned helper from the finite alphabet check.
    helpers = runpy.run_path(str(HOME / HELPER / "replay.py"))
    roots, version = helpers["roots_and_versions"](binary, mathlib, meta, env)
    env["LEAN_PATH"] = os.pathsep.join([str(dest)] + [str(v) for k, v in roots.items() if k != "lean"])
    print(version)
    for tool in ("lean", "leanchecker"):
        print(tool, helpers["identity"](binary / tool))
    order = []
    products = {}

    def step(tag, cmd, expected=b"", status=0):
        proc = subprocess.run(
            cmd, env=env, cwd=dest, capture_output=True, stdin=subprocess.DEVNULL,
            timeout=1200 if "--fresh" in cmd else 300,
        )
        need(
            proc.returncode == status and proc.stdout == expected and not proc.stderr,
            (tag, proc.returncode, len(proc.stdout), digest(proc.stdout), proc.stdout[:300], proc.stderr[:240]),
        )
        order.append(tag)
        print(tag, status, len(expected), digest(proc.stdout), flush=True)

    def objects():
        return {p.name: digest(p.read_bytes()) for p in dest.glob("*.olean")}

    def compile_one(tag, source, expected=b"", status=0, emit=True):
        src = dest / (tag + ".lean")
        obj = dest / (tag + ".olean")
        with src.open("xb") as file:
            file.write(source)
        cmd = [binary / "lean", "-j1", "-DwarningAsError=true"]
        need(not obj.exists(), "stale output")
        if emit:
            cmd.extend(["-o", obj.name])
        step(tag, cmd + [src.name], expected, status)
        need(src.read_bytes() == source, "source changed")
        if emit:
            need(obj.is_file() and obj.stat().st_size > 0, "missing object")
            products[obj.name] = digest(obj.read_bytes())
        need(products == objects(), "object set changed")

    for name in MODULES:
        compile_one(name, sources[name])
    for name, verb in QUERIES.items():
        compile_one(
            name, query(verb, index), files["baseline/" + name + ".txt"], emit=False,
        )
    for name, status in (("Changed", 1), ("Extra", 0)):
        compile_one(
            name, files["development/" + name + ".lean.txt"],
            files["development/" + name + ".txt"], status, emit=False,
        )
    step(
        "replay", [binary / "leanchecker", "-v", "--fresh", "Applications"],
        b"replaying Applications with --fresh\n",
    )
    need(order == [*MODULES, *QUERIES, "Changed", "Extra", "replay"], "launch order")
    need(products == objects() and len(products) == 7, "object change")
    need(read() == files, "packet changed")
    print(SUCCESS)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--execute", nargs=2, type=Path, metavar=("LEAN_BIN", "MATHLIB"))
    args = cli.parse_args()
    packet = read()
    modules, names = inspect(packet)
    if args.execute:
        with tempfile.TemporaryDirectory() as work:
            execute(packet, modules, names, *(p.resolve(strict=True) for p in args.execute), Path(work).resolve())
    else:
        print("Stored records only. No compiler or kernel run.")
