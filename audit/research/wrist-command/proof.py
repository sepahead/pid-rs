"""Read the sealed proof sources or recheck them. Run with -IBS or -OIBS."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PINS = {
    "practice.json": "df8a010309294008bdbdc1627f9417ab2fe6c301dcbb38f2e65bab13c54aa164",
    "PolicyModel.lean": "ff44aee83ab81f7a1ba6c0687521ef8d98a5cbcd9741f1816a7b7c753af8afc4",
    "PolicyProof.lean": "59e2cb9a07bfcf76de9cdf5597662b2109b90cf905a5996c8c15c6e54f595d77",
    "PolicyChecks.lean": "60a937ae0569099965df5d31d2e03cc7e39f07a74d4132d9d70705100854f9b0",
    "policy-controls.json": "692032fa99d82627d6b0f8625aa8ca8e6b9152fc11018b0576aaa140109af713",
    "PolicyAxioms.txt": "194315ba34cfaa0ac6a534df161d3b3b2b9f5f2e88b55d7ae2c1e8c5ed54cd33",
    "PolicyRejected.txt": "81e92b11ace998d076c861b6937330845ec9cc0c4ba0b941ba418b6834b78843",
    "PolicyTerms.txt": "145f704df7af86043f3cd2111344581875c0132236f124331b13b4996391b869",
    "packet.json": "ace0a8979257e9ef56fb73267b06208888b9fcae1c7f2eacd8d12bae20cf8cda",
    "ProjectionModel.lean": "4c1d9a54f38dce7eebe63d78e7f2e96230af085cb1f3484f947c9eaa2c95ce34",
    "ProjectionProof.lean": "a7c3abe653cf4f57763aa01a08dba3543e34f2b8a184880fbddc90ac9750c53d",
    "ProjectionChecks.lean": "b790e147c5c1675bc7a46892460587921dbc6a77310071a0c08df873a79a29bf",
    "controls.json": "bf0f14cda5132c9765c3c5888745e25881a8773e079430b5e29f821fcf28a167",
    "Axioms.txt": "db3a145066f51dc2a95ac5296b3df7f2a2d05874659d459de520112c141a1eee",
    "Rejected.txt": "27415798e1e27ee4c68b6dcd28ede48a5f00574aca86fae86cdf84ba022ef3e6",
    "Terms.txt": "c29d39e79e14847b3376da9af8c77c7566cc4444533636277d88e94d2e1d8cba",
    "constraints.py": "401bf22f00adce19c0e667c57fd4b0507e1404d32d0c1bbdf5a69ba038201566",
}
FORMULA = "71c0e952db4928b2440bffd9a374836af826522a39ad15ab216b0fcd8815ea0f"
DECISIONS = "866081a6452f694ac6924586ba8c1a7c3e4e925aefa9a9d0b3c86966b8a8a117"
NAMES = ("survivors", "recharge", "noSix", "ordered", "possiblePairs", "twoTests",
         "ranking", "thirtyOne", "needThirtyOne", "lowBits", "fiftyTwo", "needFiftyTwo", "outside")
LEAN = r"Lean \(version 4\.33\.0, [^,\n]+, commit d8b18978322de05a8f3dba51ef03cf5461676c17, Release\)\n"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def need(value, why):
    if not value:
        raise ValueError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(root):
    inputs = {}
    for name, expected in PINS.items():
        path = root / name
        need(path.is_file() and path.resolve(strict=True) == path, "missing or linked " + name)
        data = path.read_bytes()
        need(digest(data) == expected, "changed " + name)
        inputs[name] = data
    return inputs


def axioms(data):
    seen = []
    for line in data.decode().splitlines():
        match = re.fullmatch(r"'ExportCheck\.(\w+)' depends on axioms: \[([^\]]+)\]", line)
        need(match, "axiom line")
        words = match[2].split(", ")
        need(set(words) <= ALLOWED and len(set(words)) == len(words), "unexpected axiom")
        seen.append(match[1])
    need(tuple(seen) == NAMES, "axiom roster")


def rejection(output):
    rows = output.decode().splitlines()
    need(len(rows) == 33, "diagnostic total")
    for i, first in enumerate(rows[::3]):
        need(re.fullmatch(r"Negative\.lean:" + str(3+i) + r":\d+: error: Tactic "
                          r"`decide` proved that the proposition", first)
             and rows[3*i+2] == "is false", "wrong rejection")


def problems(root):
    # Call this only on the byte-checked local generator.
    text, expected = runpy.run_path(str(root / "constraints.py"))["render"]()
    need(text.count("(check-sat)") == len(expected.splitlines()) == 17, "solver roster")
    need(digest(text.encode()) == FORMULA and digest(expected.encode()) == DECISIONS, "solver input")
    return text.encode(), expected.encode()


def refuse(why, operation):
    try:
        operation()
    except ValueError as exc:
        need(str(exc) == why, f"expected {why}, got {exc}")
        return
    raise ValueError("accepted " + why)


def read():
    data = inventory(HERE)
    names = [r.decode() for r in re.findall(rb"^theorem (\w+) ", data["ProjectionProof.lean"], re.M)]
    need(tuple(names) == NAMES, "proof roster")
    types = data["ProjectionChecks.lean"].decode()
    need(types.count("\nexample ") == len(NAMES) and
         tuple(re.findall(r"^#print axioms ExportCheck\.(\w+)$", types, re.M)) == NAMES, "type roster")
    terms = data["Terms.txt"].decode()
    need(tuple(re.findall(r"^theorem ExportCheck\.(\w+) ", terms, re.M)) == NAMES, "term roster")
    need(not re.search(r"sorryAx|⋯|native_decide", terms), "unreviewed term")
    axioms(data["Axioms.txt"])
    rejection(data["Rejected.txt"])
    pairs = json.loads(data["controls.json"])
    need(len(pairs) == 11 and all(len(row) == 2 and row[0] != row[1] for row in pairs), "controls")
    policy_inventory(data)
    return data, pairs, problems(HERE)


def hostile(data):
    a, b = data["Axioms.txt"], data["Rejected.txt"]
    refuse("unexpected axiom", lambda: axioms(a.replace(b"propext", b"sorryAx", 1)))
    refuse("axiom roster", lambda: axioms(a+a))
    refuse("axiom roster", lambda: axioms(b""))
    refuse("wrong rejection", lambda: rejection(b.replace(b"is false", b"wrong import", 1)))
    refuse("diagnostic total", lambda: rejection(b.split(b"Negative.lean:13:")[0]))
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        for name, content in data.items():
            (root / name).write_bytes(content)
        need(inventory(root) == data, "unchanged copy")
        for name, content in data.items():
            (root / name).write_bytes(content+b" ")
            refuse("changed " + name, lambda: inventory(root))
            (root / name).write_bytes(content)
        need(inventory(root) == data, "restored copy")


POLICY = ("unchanged", "accepted", "erasure", "jointError")


def policies(data, execute, folder, flags):
    for name in ("PolicyModel", "PolicyProof", "PolicyChecks"):
        target = folder / (name + ".olean")
        need(not target.exists(), "existing policy module")
        execute(name, [*flags, "-o", target.name, name+".lean"],
                want=data["PolicyAxioms.txt"] if name == "PolicyChecks" else b"")
        need(target.stat().st_size > 0, "missing policy module")
    query = "import PolicyProof\n" + "".join(f"#print ExportCheck.{n}\n" for n in POLICY)
    (folder / "OtherShow.lean").write_text(query, encoding="utf-8")
    execute("policy-terms", [*flags, "OtherShow.lean"], want=data["PolicyTerms.txt"])
    pairs = json.loads(data["policy-controls.json"])
    for i, stem in enumerate(("OtherPositive", "OtherNegative")):
        lines = ["import PolicyProof", "open ExportCheck"]
        lines.extend(f"example : {p[i]} := by decide" for p in pairs)
        path = folder / (stem + ".lean")
        path.write_text("\n".join(lines)+"\n", encoding="utf-8")
        if i:
            execute(stem, [*flags, path.name], 1, data["PolicyRejected.txt"])
        else:
            execute(stem, [*flags, "-o", stem+".olean", path.name])


def policy_inventory(data):
    names = tuple(re.findall(r"^theorem (\w+) ", data["PolicyProof.lean"].decode(), re.M))
    need(names == POLICY, "policy declarations")
    types = data["PolicyChecks.lean"].decode()
    need(types.count("\nexample ") == 4 and
         tuple(re.findall(r"^#print axioms ExportCheck\.(\w+)$", types, re.M)) == POLICY, "policy types")
    names = re.findall(r"^theorem ExportCheck\.(\w+) ", data["PolicyTerms.txt"].decode(), re.M)
    need(tuple(names) == POLICY, "policy terms")
    for name, line, allowed in zip(POLICY, data["PolicyAxioms.txt"].decode().splitlines(),
                                   (False, True, True, False), strict=True):
        expected = "depends on axioms: [propext]" if allowed else "does not depend on any axioms"
        need(line == f"'ExportCheck.{name}' {expected}", "policy assumptions")
    errors = data["PolicyRejected.txt"].decode()
    lines = re.findall(r"^OtherNegative\.lean:(\d+):\d+: error: Tactic "
                       r"`decide` proved that the proposition$", errors, re.M)
    need(lines == ["3", "4", "5", "6"] and errors.count("is false\n") == errors.count("error:") == 4
         and len(json.loads(data["policy-controls.json"])) == 4, "policy rejection")


def replay(folder, args, inputs):
    data, pairs, (query, expected) = inputs
    for name, value in data.items():
        (folder / name).write_bytes(value)
    need(inventory(folder) == data, "copy")
    lean = args.bin.resolve(strict=True)
    env = {"HOME": str(folder), "PATH": str(lean) + os.pathsep + os.defpath, "LEAN_PATH": str(folder),
           "LANG": "C", "LEAN_NUM_THREADS": "2"}
    commands = set()

    def execute(tag, cmd, status=0, want=b""):
        need(tag not in commands, "duplicate " + tag)
        result = subprocess.run(cmd, cwd=folder, env=env, capture_output=True, timeout=600)
        if (result.returncode != status or result.stderr or
                (want is not None and result.stdout != want)):
            raise ValueError(f"{tag}, exit {result.returncode}, stdout {result.stdout[:600]!r}, "
                             f"stderr {result.stderr[:400]!r}")
        commands.add(tag)
        print(tag, result.returncode, digest(result.stdout), flush=True)
        return result.stdout

    version = execute("lean-version", [lean/"lean", "--version"], want=None)
    need(re.fullmatch(LEAN, version.decode()), "Lean version")
    flags = [lean/"lean", "--trust=0", "-DwarningAsError=true"]
    for name in ("ProjectionModel", "ProjectionProof", "ProjectionChecks"):
        target = folder / (name + ".olean")
        need(not target.exists(), "existing module")
        output = execute(name, [*flags, "-o", target.name, name+".lean"],
                         want=data["Axioms.txt"] if name == "ProjectionChecks" else b"")
        need(target.stat().st_size > 0, "missing module")
    axioms(output)
    queries = "import ProjectionProof\n" + "".join(f"#print ExportCheck.{n}\n" for n in NAMES)
    (folder / "Show.lean").write_text(queries, encoding="utf-8")
    execute("terms", [*flags, "Show.lean"], want=data["Terms.txt"])
    for i, name in enumerate(("Positive", "Negative")):
        file = folder / (name + ".lean")
        lines = ["import ProjectionProof", "open ExportCheck"]
        for pair in pairs:
            proof = "unfold limited; decide" if "limited" in pair[i] else "decide"
            lines.append(f"example : {pair[i]} := by {proof}")
        file.write_text("\n".join(lines)+"\n", encoding="utf-8")
        if i:
            rejection(execute(name, [*flags, file.name], 1, data["Rejected.txt"]))
        else:
            execute(name, [*flags, "-o", name+".olean", file.name])
    policies(data, execute, folder, flags)
    # Replay the closure with both the type consumers and the independent positive examples.
    (folder / "AllChecks.lean").write_bytes((
        b"import ProjectionChecks\nimport Positive\nimport PolicyChecks\nimport OtherPositive\n"
    ))
    execute("joint", [*flags, "-o", "AllChecks.olean", "AllChecks.lean"])
    execute("fresh", [lean/"leanchecker", "--fresh", "--verbose", "AllChecks"],
            want=b"replaying AllChecks with --fresh\n")
    (folder / "Projection.smt2").write_bytes(query)
    z3, cv = args.z3.resolve(strict=True), args.cvc5.resolve(strict=True)
    execute("z3-version", [z3, "--version"], want=b"Z3 version 4.16.0 - 64 bit\n")
    cvtext = execute("cvc5-version", [cv, "--version"], want=None)
    need(cvtext.splitlines()[0] == b"cvc5 1.4.2 [git 282d5e0 on branch HEAD]", "cvc5 version")
    for name, cmd in (("z3", [z3, "-T:60", "-smt2"]),
                      ("cvc5", [cv, "--tlimit=60000", "--lang=smt2", "--incremental"])):
        execute(name, [*cmd, "Projection.smt2"], want=expected)
        # Deliberate formula change. With the left endpoint included, six spikes fit.
        changed = query.replace(b"(<= 1 t0)", b"(<= 0 t0)", 1)
        need(query.count(b"(<= 1 t0)") == 1 and changed != query, "interval control")
        (folder / "BothEnds.smt2").write_bytes(changed)
        rows = expected.splitlines(keepends=True)
        need(rows[2] == b"unsat\n", "control orientation")
        rows[2] = b"sat\n"
        execute(name+"-endpoint", [*cmd, "BothEnds.smt2"], want=b"".join(rows))
    need(len(commands) == 21, "command roster")
    need(inventory(folder) == inventory(HERE) == data, "changed during replay")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    modes = p.add_mutually_exclusive_group(required=True)
    modes.add_argument("--read-only", action="store_true")
    modes.add_argument("--bin", type=Path, help="bin directory of the stock Lean distribution")
    p.add_argument("--z3", type=Path)
    p.add_argument("--cvc5", type=Path)
    a = p.parse_args()
    inputs = read()
    hostile(inputs[0])
    if a.read_only:
        need(not a.z3 and not a.cvc5, "use --bin to run tools")
        print("Read-only source and hostile checks. No proof or solver executed.")
    else:
        need(a.z3 and a.cvc5, "both solvers required")
        with tempfile.TemporaryDirectory() as tmpdir:
            replay(Path(tmpdir).resolve(), a, inputs)
        print("17 named types and terms, 15 pairs, fresh replay, 17 queries and endpoint control per solver.")
