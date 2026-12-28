"""Fresh boundary replay. The retained inputs alone give no execution credit."""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
MODULES = ("ProjectionModel", "ProjectionProof", "PolicyModel", "PolicyProof",
           "BoundaryModel", "BoundaryProof", "BoundaryChecks")
CLAIMS = ("answerSet", "partialRecovery", "differentCopies", "twoInputUpper",
          "twoInputLower", "moreThanCommand", "attainableEnvelope")
PINS = {
    "boundaries.json": "6dc688cbb4a0fdb70cec3b9fff98b8e943179f020ec95aa5dc769deb88dabcfc",
    "ProjectionModel.lean": "4c1d9a54f38dce7eebe63d78e7f2e96230af085cb1f3484f947c9eaa2c95ce34",
    "ProjectionProof.lean": "a7c3abe653cf4f57763aa01a08dba3543e34f2b8a184880fbddc90ac9750c53d",
    "PolicyModel.lean": "ff44aee83ab81f7a1ba6c0687521ef8d98a5cbcd9741f1816a7b7c753af8afc4",
    "PolicyProof.lean": "59e2cb9a07bfcf76de9cdf5597662b2109b90cf905a5996c8c15c6e54f595d77",
    "BoundaryChecks.lean": "750a8d6976c908a2fa7b5477dbda922c0a2019b4f2e82bc22866bed354205982",
    "BoundaryModel.lean": "c998b986ededa43490afc4da08ebf25b1dcbd5f014a821e4fb41bc7901a8f599",
    "BoundaryProof.lean": "286ca75f978cc80298107d3311795e01ce1367740d532794da4b095480e50c95",
    "BoundaryAxioms.txt": "f99a7f2cb96ad7780949412b061f22da8de750a3209cbde5f0f18d90a56c4832",
    "BoundaryRejected.txt": "1f3b2057a2f2b635ce7929856016d510dab6b000275ebac61a2abf9838f50bc5",
    "BoundaryTerms.txt": "69234d1440c888292d99b3244968fa09877f9ef31372bb985dffaa184a5ec792",
    "boundary-controls.json": "6ef697acbf8b98586624321b4faf7f3aeb7d7a30fd0839df92bdc85044c3cfb0",
    "limits.smt2": "9e65eaf9ed51a16aa3c7038a86b71a356717e28685f55323e014a65236ee9193",
}
ANSWERS = b"unsat\nsat\nsat\nunsat\nsat\nunsat\nsat\n"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(folder):
    data = {}
    for key, pin in PINS.items():
        name = folder / key
        require(name.is_file() and name.resolve(strict=True) == name, "input " + key)
        data[key] = name.read_bytes()
        require(sha256(data[key]).hexdigest() == pin, "digest " + key)
    return data


def axioms(data):
    rows = data.decode().splitlines()
    require(len(rows) == len(CLAIMS), "axiom count")
    for row, name in zip(rows, CLAIMS, strict=True):
        m = re.fullmatch(r"'ExportCheck\.(\w+)' depends on axioms: \[([^]]+)\]", row)
        require(m and m[1] == name, "declaration")
        deps = m[2].split(", ")
        require(set(deps) <= {"propext", "Classical.choice", "Quot.sound"} and
                len(set(deps)) == len(deps), "dependency")


def rejected(out):
    rows = out.decode().splitlines()
    require(len(rows) == 21, "diagnostic count")
    for k in range(7):
        first, example, reason = rows[3*k:3*k+3]
        require(re.fullmatch(rf"Bad\.lean:{k+3}:\d+: error: Tactic "
                             r"`decide` proved that the proposition", first) and
                example.strip() and reason == "is false", "rejection")


def negative(why, call):
    try:
        call()
    except ValueError as exc:
        require(str(exc) == why, "wrong error")
    else:
        raise ValueError("accepted " + why)


def check(folder):
    data = read(ROOT)
    for name, value in data.items():
        p = folder / name
        require(not p.exists(), "used folder")
        p.write_bytes(value)
    require(read(folder) == data, "copy")
    for name, value in data.items():
        p = folder / name
        p.write_bytes(value+b" ")
        negative("digest "+name, lambda: read(folder))
        p.write_bytes(value)
    require(read(folder) == data, "restored input")
    a, d = data["BoundaryAxioms.txt"], data["BoundaryRejected.txt"]
    axioms(a)
    rejected(d)
    negative("dependency", lambda: axioms(a.replace(b"propext", b"sorryAx", 1)))
    negative("axiom count", lambda: axioms(a+a))
    negative("declaration", lambda: axioms(a.replace(b"answerSet", b"unrelated", 1)))
    negative("rejection", lambda: rejected(d.replace(b"is false", b"missing import", 1)))
    negative("diagnostic count", lambda: rejected(d.split(b"Bad.lean:9:")[0]))
    require(tuple(re.findall(r"^theorem (\w+) ", data["BoundaryProof.lean"].decode(), re.M)) ==
            CLAIMS, "proof names")
    require(tuple(re.findall(r"^theorem ExportCheck\.(\w+) ", data["BoundaryTerms.txt"].decode(),
                             re.M)) == CLAIMS, "term names")
    require(data["BoundaryChecks.lean"].count(b"\nexample ") == 7, "type consumers")
    require(data["limits.smt2"].count(b"(check-sat)") == 7, "solver count")
    return data


def execute(folder, data, lean, z3, cv):
    env = {"HOME": str(folder), "PATH": str(lean)+os.pathsep+os.defpath,
           "LANG": "C", "LEAN_NUM_THREADS": "2", "LEAN_PATH": str(folder)}
    checked = set()

    def run(tag, cmd, expected=b"", status=0):
        require(tag not in checked, "duplicate command")
        result = subprocess.run(cmd, cwd=folder, env=env, capture_output=True, timeout=600)
        require(result.returncode == status and not result.stderr and
                (expected is None or result.stdout == expected),
                f"{tag} exit {result.returncode} {result.stdout[:350]!r} {result.stderr[:250]!r}")
        checked.add(tag)
        print(tag, result.returncode, sha256(result.stdout).hexdigest(), flush=True)
        return result.stdout

    version = run("version", [lean/"lean", "--version"], None)
    require(re.fullmatch(rb"Lean \(version 4\.33\.0, [^,\n]+, commit "
                         rb"d8b18978322de05a8f3dba51ef03cf5461676c17, Release\)\n", version), "Lean")
    flags = [lean/"lean", "--trust=0", "-DwarningAsError=true"]
    for module in MODULES:
        out = folder / (module+".olean")
        require(not out.exists(), "prebuilt")
        expected = data["BoundaryAxioms.txt"] if module == "BoundaryChecks" else b""
        run(module, [*flags, "-o", out.name, module+".lean"], expected)
        require(out.is_file() and not out.is_symlink() and out.stat().st_size > 0, "missing build")
    names = "".join(f"#print ExportCheck.{s}\n" for s in CLAIMS)
    (folder/"Show.lean").write_text("import BoundaryProof\n"+names)
    run("terms", [*flags, "Show.lean"], data["BoundaryTerms.txt"])
    pairs = json.loads(data["boundary-controls.json"])
    require(len(pairs) == 7 and all(len(p) == 2 and p[0] != p[1] for p in pairs), "examples")
    for i, stem in enumerate(("Good", "Bad")):
        examples = "".join(f"example : {p[i]} := by decide\n" for p in pairs)
        (folder/(stem+".lean")).write_text("import BoundaryProof\nopen ExportCheck\n"+examples)
    run("positive", [*flags, "-o", "Good.olean", "Good.lean"])
    rejected(run("negative", [*flags, "Bad.lean"], data["BoundaryRejected.txt"], 1))
    (folder/"Together.lean").write_text("import BoundaryChecks\nimport Good\n")
    run("together", [*flags, "-o", "Together.olean", "Together.lean"])
    run("replay", [lean/"leanchecker", "--fresh", "--verbose", "Together"],
        b"replaying Together with --fresh\n")
    run("z3-version", [z3, "--version"], b"Z3 version 4.16.0 - 64 bit\n")
    require(run("cvc5-version", [cv, "--version"], None).splitlines()[0] ==
            b"cvc5 1.4.2 [git 282d5e0 on branch HEAD]", "cvc5")
    # Change only the first code. The equality at v=0 now destroys recovery.
    text = data["limits.smt2"]
    require(text.count(b") 51)") == 4, "moduli")
    (folder/"short.smt2").write_bytes(text.replace(b") 51)", b") 50)", 2))
    for name, cmd in (("z3", [z3, "-T:60", "-smt2"]),
                      ("cvc5", [cv, "--tlimit=60000", "--lang=smt2", "--incremental"])):
        run(name, [*cmd, "limits.smt2"], ANSWERS)
        run(name+"-short", [*cmd, "short.smt2"], ANSWERS.replace(b"unsat", b"sat", 1))
    require(len(checked) == 19 and data == read(ROOT) == read(folder), "incomplete run")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--formal", nargs=3, type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        path = Path(work).resolve()
        files = check(path)
        if args.formal:
            execute(path, files, *(p.resolve(strict=True) for p in args.formal))
            print("Seven boundary theorems, seven example pairs, fresh replay, seven queries per solver.")
        else:
            print("Boundary files and hostile tests only. No external tool executed.")
