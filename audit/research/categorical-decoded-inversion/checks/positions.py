"""Replay the closed checks in POSITIONS.md and NEGATIONS.md after stock/replay.py prepare.

Pass the Lean bin directory, the 24-object directory and a new output directory.
This driver tests examples. It does not replace any general proof checker.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
STOCK = HERE.parent / "stock"
CASES = (
    ("revealing", 37, "cumulative", ".s2", "27/4"),
    ("revealing", 38, "cumulative", ".s12", "27/4"),
    ("revealing", 91, "atom", ".s2", "27/4"),
    ("revealing", 92, "atom", ".s12", "1"),
    ("negative", 100, "atom", ".s2, .s3", "9/16"),
)
PRELUDE = """prelude
import A2Fixtures
set_option maxRecDepth 16000
set_option maxHeartbeats 9000000
"""
SAFE = {"propext", "Classical.choice", "Quot.sound"}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def pinned(path, sha):
    raw = path.read_bytes()
    need(hashlib.sha256(raw).hexdigest() == sha, f"identity {path.name}")
    return raw


def literal(s):
    if "/" in s:
        n, d = s.split("/")
        return "(mkRat " + n + " " + d + ")"
    return s


def inputs(bin_dir, modules, out):
    pinned(HERE / "NEGATIONS.md", "8f7a29ab0bfff01d078edb4a6b88dff5b62ca8092054fd508fddea63cbdf4f6a")
    pinned(HERE / "POSITIONS.md", "e316fcd10f9b8b6a0dd15185f3ba92bd3e5cc9db88b199f48df18c15820564f9")
    pinned(bin_dir / "lean", "1b370cfcbf44e80d1b004ab1b1ab9a4c73951f9f7c242140bcff9bc577576554")
    pinned(bin_dir / "leanchecker", "cfde41cb11dde58c84e9c60c551fd104bb2fc1104ad44dca932a923120272a35")
    bound = json.loads(pinned(STOCK / "contract" / "PRIOR-OBJECTS.json",
                              "c4bc9ef651b1316d5f88cdb44f16d3038bdce0cad954380649b4220e043d6fd4"))
    src = STOCK / "prerequisite"
    sources = json.loads(pinned(src / "SOURCES.json",
                                "42977d822e3e1e8a1d141f52a3ceeda7ee07cf7e4289a0e6454c571f397c52bd"))
    need(len(bound) == len(sources) == 24, "objects and sources")
    for name, sha in sources.items():
        pinned(src / name, sha)
    for name, sha in bound.items():
        (out / name).write_bytes(pinned(modules / name, sha))

    old = HERE.parent / "examples"
    guards = pinned(old / "A2Controls.lean",
                    "92992d2f34f86f33f55fe4c247beae0cf8af1adf4e4991d706de6c677249ac4c").decode()
    expected = json.loads(pinned(old / "checked.json",
                          "ed77061160bf1c33825aad4d8307b9b7579cb9f8b151e82de00ff97d5d11d5f3"))
    data = json.loads(pinned(HERE / "matrices.json",
                      "f644a85655cb6afa514cca9cedff7ffabe69ef7efdbc72e3d0bab017ac24d0fe"))
    need(set(expected) == set(data["examples"]) == {"copy", "negative", "revealing", "uneven"}, "four fixtures")
    wrong = ""
    for line, name in enumerate(("copy", "negative", "revealing", "uneven"), start=7):
        record = data["examples"][name]
        products = [entry[k] for level in ("cumulative", "atom") for k in range(3)
                    for entry in record[level]]
        need(len(products) == 108 and products == expected[name]["products"], name + " products")
        prefix = "#guard values " + ("" if name == "copy" else "A1.Examples.") + name + " == some ["
        text = prefix + ", ".join(map(literal, products)) + "]"
        need(guards.splitlines()[line - 1] == text and guards.count(text) == 1, name + " guard")
        if name == "revealing":
            products[91] = "1"
            wrong = guards.replace(text, prefix + ", ".join(map(literal, products)) + "]")
    need(wrong and wrong != guards, "guard mutation")
    for name, i, _, _, value in CASES:
        need(expected[name]["products"][i] == value, f"product {i}")
    return guards, wrong


def equation(case, change=None):
    name, i, layer, masks, value = case
    product = literal(value if change is None else change)
    return (f"theorem test{i} : A2.coord A1.Examples.{name} {i} = "
            f"(.{layer}, .net, [{masks}], {product}) := by decide +kernel\n")


def check_axioms(text, names):
    lines = text.splitlines()
    need(len(lines) == len(names) == 7, "seven axiom reports")
    for line, i in zip(lines, names, strict=True):
        if line == f"'{i}' does not depend on any axioms":
            continue
        match = re.fullmatch(rf"'{i}' depends on axioms: \[([^]]+)\]", line)
        need(match and set(match[1].split(", ")) <= SAFE, f"axioms at {i}")


def run(bin_dir, modules, out):
    out.mkdir()
    guards, wrong = inputs(bin_dir, modules, out)
    env = {"HOME": str(out), "PATH": str(bin_dir) + ":/usr/bin:/bin", "LEAN_PATH": str(out),
           "LC_ALL": "C", "TZ": "UTC", "LEAN_NUM_THREADS": "1"}

    def call(name, cmd, reason="", line=0):
        with (out / (name + ".stdout")).open("xb") as stdout, (out / (name + ".stderr")).open("xb") as stderr:
            c = subprocess.run(cmd, cwd=out, env=env, stdout=stdout, stderr=stderr, timeout=300)
        (out / (name + ".exit")).write_text(str(c.returncode) + "\n")
        log = (out / (name + ".stdout")).read_text()
        need(not (out / (name + ".stderr")).stat().st_size, name + " stderr")
        if reason:
            need(c.returncode == 1 and log.count("error:") == 1 and "warning:" not in log and
                 re.search(rf"^{name}\.lean:{line}:\d+: error: ", log) and reason in log, name + " rejection")
        else:
            need(c.returncode == 0 and "error:" not in log and "warning:" not in log, name + " run")
        return log

    def compile_one(name, source, reason="", line=0):
        src = name + ".lean"
        obj = name + ".olean"
        (out / src).write_text(source)
        cmd = [str(bin_dir / "lean"), "-j", "1", "-M", "690", "-DwarningAsError=true",
               "-R", ".", "-o", obj, src]
        log = call(name, cmd, reason, line)
        if reason:
            need(not (out / obj).exists(), name + " no object")
        else:
            need((out / obj).stat().st_size > 0, name + " object")
        return log

    need(compile_one("A2Controls", guards) == "", "guards quiet")
    compile_one("BadGuard", wrong, "did not evaluate to `true`", 9)
    print("All 432 guarded products and the changed guard.", flush=True)
    source = PRELUDE + "".join(map(equation, CASES))
    names = [f"test{i}" for _, i, _, _, _ in CASES]
    alternatives = {}
    for index, replacement in ((2, "1"), (3, "27/4")):
        case = CASES[index]
        alt = equation(case, replacement)
        i = case[1]
        need(alt != equation(case) and alt.count(" = ") == 1, "changed equation")
        names.append(f"unequal{i}")
        source += alt.replace(" = ", " ≠ ").replace(f"test{i}", f"unequal{i}")
        # A proposed proof of the wrong equality must fail at the exact replacement.
        original = equation(case)
        proposed = alt.replace(f"test{i}", f"bad{i}").replace("by decide +kernel", f"test{i}")
        alternatives[i] = PRELUDE + original + proposed
    source += "".join(f"#print axioms {name}\n" for name in names)
    check_axioms(compile_one("Positions", source), names)
    call("fresh", [str(bin_dir / "leanchecker"), "--fresh", "Positions"])
    print("Five equations, two negations, seven axiom lists and fresh checking.", flush=True)
    for i, body in alternatives.items():
        rejection = compile_one("Bad" + str(i), body, "Type mismatch", 6)
        mask = "s2" if i == 91 else "s12"
        prefix = (f"A2.coord A1.Examples.revealing {i} = "
                  f"(A2.Layer.atom, A1.Part.net, [CountedEvent.Mask.{mask}], ")
        right, wrong = ("mkRat 27 4", "1") if i == 91 else ("1", "mkRat 27 4")
        a, marker, b = " ".join(rejection.split()).partition("but is expected to have type")
        need(marker and f"test{i}" in a and prefix + right + ")" in a and
             prefix + wrong + ")" in b, f"exact mismatched products at {i}")
    print("The wrong values at 91 and 92 each failed by type mismatch.")


if __name__ == "__main__":
    run(*(Path(x).resolve() for x in sys.argv[1:]))
