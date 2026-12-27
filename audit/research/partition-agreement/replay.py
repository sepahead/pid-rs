"""Verify the stored proof packet. --execute runs stock Lean in a new directory."""

import argparse
from hashlib import sha256
import os
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

HOME = Path(__file__).resolve().parent
PIN = "ee5ce0fd43ee9a1772efb2a657938e25e033ecc0b2e94b78ad6d70e2db432702"
MODULES = (
    "PartitionModel",
    "PartitionCell",
    "PartitionLine",
    "PartitionMatching",
    "PartitionProof",
    "PartitionLimit",
    "PartitionChecks",
)
NAMES = (
    "log_four_pos",
    "credit_nonneg",
    "credit_swap",
    "smaller",
    "larger",
    "small_share",
    "sum_logs",
    "line",
    "filled",
    "keep_eq",
    "matching",
    "weighted",
    "bound",
    "limit",
    "unnormalised",
)
NS = "PartitionAgreement."
ALLOWED = " [propext, Classical.choice, Quot.sound]"
QUERY = (
    "import PartitionLimit\n" + "".join(f"#print {NS}{n}\n" for n in NAMES)
).encode()


def need(cond, message):
    if not cond:
        raise ValueError(message)


def digest(blob):
    return sha256(blob).hexdigest()


def read():
    inventory = (HOME / "Proof.sha256").read_bytes()
    need(digest(inventory) == PIN, "proof manifest")
    seen = {}
    for entry in inventory.decode().splitlines():
        key, path = entry.split("  ")
        p = HOME / path
        need(not p.is_symlink() and p.is_file() and p.name not in seen, "file roster")
        data = p.read_bytes()
        need(digest(data) == key, "source identity " + p.name)
        seen[p.name] = data
    need(
        len(seen) == 17 and {p.stem for p in HOME.glob("*.lean")} == set(MODULES),
        "module roster",
    )
    return seen


def axioms(data, names):
    lines = data.decode().splitlines()
    need(len(lines) == len(names) > 0, "missing declarations")
    for line, name in zip(lines, names, strict=True):
        expected = "'" + NS + name + "' depends on axioms:"
        need(line.startswith(expected), "wrong declaration")
        need(line[len(expected) :] == ALLOWED, "unexpected axiom")


def term_check(data):
    names = re.findall(r"^theorem PartitionAgreement\.(\S+) :", data.decode(), re.M)
    need(tuple(names) == NAMES, "terms")
    need(
        not any(x in data for x in (b"sorry", b"unsafeCast", b"ofReduceBool")),
        "proof shortcut",
    )


def recorded(data):
    axioms(data["Axioms.txt"], NAMES)
    term_check(data["Terms.txt"])
    names = []
    for m in MODULES:
        text = data[m + ".lean"].decode()
        names.extend(re.findall(r"^theorem (\S+)", text, re.M))
        need(
            not re.search(
                r"\b(sorry|axiom|admit|unsafe|partial|native_decide|run_cmd)\b", text
            ),
            "forbidden source",
        )
    need(tuple(names) == NAMES, "proof statements")
    need(
        b"log 5 *" in data["Larger.out"]
        and b"Type mismatch" in data["Larger.out"]
        and b"Type mismatch" in data["Omitted.out"]
        and b"= 1 " in data["Omitted.out"],
        "negative diagnostics",
    )


def reject(test, reason):
    try:
        test()
    except ValueError as ex:
        need(str(ex) == reason, "different diagnostic")
        return
    raise ValueError("missed " + reason)


def controls(data):
    log = data["Axioms.txt"]
    reject(
        lambda: axioms(log.replace(b"choice", b"trustMe", 1), NAMES), "unexpected axiom"
    )
    reject(lambda: axioms(log.split(b"\n", 1)[1], NAMES), "missing declarations")
    reject(lambda: axioms(b"", ()), "missing declarations")
    reject(lambda: axioms(log, tuple(reversed(NAMES))), "wrong declaration")
    reject(lambda: term_check(data["Terms.txt"] + b"sorryAx"), "proof shortcut")
    reject(
        lambda: term_check(
            data["Terms.txt"].split(b"theorem PartitionAgreement.bound")[0]
        ),
        "terms",
    )
    reject(lambda: axioms(data["Axiom.out"], ("unsound",)), "unexpected axiom")
    print("7 reader refusals")


def execute(data, binary, mathlib, dest):
    helper = runpy.run_path(
        str(HOME.parent / "three-source-alphabet-counts" / "replay.py")
    )
    meta = helper["decode"](data["observations.json"])
    env = {
        "HOME": str(dest),
        "TMPDIR": str(dest),
        "PATH": str(binary) + os.pathsep + os.defpath,
        "LANG": "C",
        "LC_ALL": "C",
    }
    roots, version = helper["roots_and_versions"](binary, mathlib, meta, env)
    need(
        meta["toolchain"]["revision"] == "5045d0056413266e57c625dcd7c365b10e377c52"
        and meta["mathlib"]["revision"] == "d13f23b723b8a846827a245b89c10fc7d3f11612",
        "stock revisions",
    )
    env["LEAN_PATH"] = os.pathsep.join(
        [str(dest)] + [str(r) for k, r in roots.items() if k != "lean"]
    )
    print(version)
    for tool in ("lean", "leanchecker"):
        print(tool, helper["identity"](binary / tool))
    roster = []

    def step(tag, cmd, expected, code=0):
        proc = subprocess.run(
            cmd,
            cwd=dest,
            env=env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=1200 if "--fresh" in cmd else 300,
        )
        need(
            proc.returncode == code and not proc.stderr and proc.stdout == expected,
            (tag, proc.returncode, proc.stdout[:480], proc.stderr[:320]),
        )
        roster.append(tag)
        print(tag, code, len(expected), digest(proc.stdout), flush=True)
        return proc.stdout

    def compile_one(name, source, expected=b"", rc=0, obj=False):
        with (dest / (name + ".lean")).open("xb") as file:
            file.write(source)
        cmd = [binary / "lean", "-j1", "-DwarningAsError=true"]
        output = dest / (name + ".olean")
        need(not output.exists(), "existing object")
        if obj:
            cmd.extend(["-o", output.name])
        reply = step(name, cmd + [name + ".lean"], expected, rc)
        need(
            (output.is_file() and output.stat().st_size > 0)
            if obj
            else not output.exists(),
            "object emission",
        )
        return reply

    for module in MODULES:
        response = data["Axioms.txt"] if module == "PartitionChecks" else b""
        out = compile_one(module, data[module + ".lean"], response, obj=True)
    axioms(out, NAMES)
    objects = {p.name: digest(p.read_bytes()) for p in dest.glob("*.olean")}
    need(len(objects) == len(MODULES), "products")
    term_check(compile_one("Show", QUERY, data["Terms.txt"]))
    for label in ("Larger", "Omitted"):
        compile_one(label, data[label + ".lean.txt"], data[label + ".out"], 1)
    report = compile_one("Axiom", data["Axiom.lean.txt"], data["Axiom.out"])
    reject(lambda: axioms(report, ("unsound",)), "unexpected axiom")
    step(
        "replay",
        [binary / "leanchecker", "-v", "--fresh", "PartitionChecks"],
        b"replaying PartitionChecks with --fresh\n",
    )
    need(
        roster == [*MODULES, "Show", "Larger", "Omitted", "Axiom", "replay"], "launches"
    )
    need(
        objects == {p.name: digest(p.read_bytes()) for p in dest.glob("*.olean")},
        "products changed",
    )
    print(
        "15 named theorems, two rejected substitutions, extra axiom rejected, fresh kernel replay"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--execute", nargs=2, type=Path, metavar=("LEAN_BIN", "MATHLIB")
    )
    args = parser.parse_args()
    packet = read()
    recorded(packet)
    controls(packet)
    if args.execute:
        with tempfile.TemporaryDirectory() as work:
            execute(
                packet,
                *(p.resolve(strict=True) for p in args.execute),
                Path(work).resolve(),
            )
    else:
        print("Stored packet only. No Lean execution.")
