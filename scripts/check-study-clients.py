"""Build the study clients from this checkout. Repeat exact and empirical comparisons.

Use both -IBS and -OIBS. No downloads of human or fish signals. The historical
source archive is checked separately by partition-agreement/build-readers.py.
"""

from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "audit/research/partition-agreement"
B = ROOT / "audit/research/recorded-imaging"
CARGO = runpy.run_path(str(ROOT / "scripts/pid_core_build.py"))
PAPER = runpy.run_path(str(A / "build-readers.py"))
need, stamp = PAPER["need"], PAPER["stamp"]
SOURCES = {
    A: "04daace1ceed0ab581590f34e75e234ad3633bc52e30fb3cfa4488d9f2e31968",
    B: "a69543df63e3dc3471398de1386e466b8d059b8b37144130df1039838aa2e2b3",
}
WORKFLOW = "14b779b16cf21aed22d3d2170020810af8385baecdbeaaf0b477481f2bcd4954"
REQUIRED = (
    "statement-proofs/records.py --self-test",
    "result-map/attribution.py --self-test",
    "result-map/attribution_tables.py",
    "result-map/attribution.py --products",
    "result-map/sequence_check.py --self-test",
    "result-map/training_grid.py --self-test",
    "result-map/reliance.py --self-test",
    "result-map/room_rule.py --self-test",
    "recorded-imaging/printed.py",
    "result-map/guide.py",
)
MRI = ("compare", "order", "entropy", "transfer/score", "transfer/printed", "published")
# The earlier decimal calculation summed terms in two orders. The corrected
# frequency calculation must give exact equality in the child process.
OLD_DIFFERENCES = [
    ("e1ra", "second", "-4E-60"),
    ("e2ra", "second", "3E-60"),
    ("e5ra", "second", "-4E-60"),
    ("f1ra", "first", "4E-60"),
    ("f3ra", "first", "-4E-60"),
    ("f4ra", "first", "-4E-60"),
    ("f5ra", "first", "4E-60"),
]
TABLES = (
    "54337 tables 238788 positive cells per target "
    "35bd7adbaef40ef97a41e701003149d863e2acbd78dc8f6d743369f9643358c6"
)
SCANS = {
    "face-task": "40 comparisons 180 tables 1199 occupied cells "
    "79354735eae9117ea26412678bb8fda22e5e151f02534d71a33f33e213227f17",
    "zebrafish": "64 comparisons 128 tables 897 occupied cells "
    "24d91d67016505a5ad5cdff23405bdff7c67706a65abc9774cc76006decd3d41",
}


def reject(reason, call, *args):
    try:
        call(*args)
    except ValueError as ex:
        need(str(ex) == reason, f"{reason} instead gave {ex}")
        return
    raise ValueError(f"accepted damaged evidence for {reason}")


def command(name):
    return "            python $opt -I -S -B audit/research/" + name + "\n"


def workflow(text):
    """Check the reviewed instructions. Only the hosted log records execution."""
    need(text.count("--execute ") == 6, "live replay missing")
    need(text.count("scripts/check-study-clients.py") == 1, "client command")
    lines = text.splitlines(keepends=True)
    for name in REQUIRED:
        need(lines.count(command(name)) == 1, "guide command " + name)
    modules = re.findall(r"^ +(?P<root>Mathlib\.[A-Za-z0-9._]+)$", text, re.M)
    sources = [
        *A.glob("Partition*.lean"),
        *(A.parent / "component-bounds").glob("*.lean"),
        *(A.parent / "statement-proofs").glob("*.lean"),
        *(A.parent / "statement-proofs/extensions").glob("*.lean"),
        A.parent
        / "fault-tolerant-shared-exclusions/lean/FaultTolerantInformation.lean",
        *(A.parent / "symmetric-response").glob("*.lean"),
        *(ROOT / "audit/formal/lean/PidFiniteConvergence").glob("*.lean"),
    ]
    imports = {
        m
        for path in sources
        for m in re.findall(
            r"^import (Mathlib\.[A-Za-z0-9._]+)$", path.read_text(), re.M
        )
    }
    # The new replay checks the original import and substitutes the renamed module.
    imports.remove("Mathlib.Data.Real.Basic")
    imports.add("Mathlib.Basic.Real.Basic")
    need(set(modules) == imports and len(modules) == len(imports) == 27, "Lean imports")
    for run in ("replay", "extensions/replay", "smt/replay"):
        need(
            text.count("audit/research/statement-proofs/" + run + ".py") == 1,
            "proof command",
        )
    for run in ("replay", "smt/replay"):
        need(
            text.count("audit/research/component-bounds/" + run + ".py") == 1,
            "component command",
        )
    for run in ("compare", "recount", "test"):
        need(text.count("-S -B " + run + ".py") == 1, "table command")
    need(sha256(text.encode()).hexdigest() == WORKFLOW, "unreviewed workflow")


def instructions():
    text = (ROOT / ".github/workflows/reader-guide.yml").read_bytes().decode()
    workflow(text)
    removals = [
        ("live replay missing", "--execute "),
        ("client command", "scripts/check-study-clients.py"),
        ("Lean imports", "Mathlib.Analysis.Convex.Birkhoff"),
        ("Lean imports", "Mathlib.Algebra.Order.Field.Basic"),
        (
            "Lean imports",
            "Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus",
        ),
        ("component command", "component-bounds/replay"),
        ("component command", "component-bounds/smt/replay"),
        ("table command", "compare.py"),
        ("table command", "recount.py"),
        ("table command", "test.py"),
        ("proof command", "statement-proofs/smt/replay"),
        ("proof command", "statement-proofs/extensions/replay"),
        ("proof command", "statement-proofs/replay"),
        ("unreviewed workflow", "set -euo pipefail"),
    ]
    need(len(removals) == 14 and len(set(REQUIRED)) == len(REQUIRED) == 10, "workflow control inventory")
    for reason, drop in removals:
        reject(reason, workflow, text.replace(drop, ""))
    omitted = text
    for name in REQUIRED:
        line = command(name)
        omitted = omitted.replace(line, "")
        for value in ("", line.replace("python ", "# python "), line + line):
            reject("guide command " + name, workflow, text.replace(line, value))
    reject("guide command " + REQUIRED[0], workflow, omitted)
    print(
        "Workflow source, 27 direct imports and 45 adverse changes checked. No Lean execution here."
    )


def compilation(messages, target, mode, links):
    lib, dirs = PAPER["select"](messages, target, mode, ROOT)
    need(
        f"pid_core={lib}" in links and all(f"-Ldependency={d}" in links for d in dirs),
        "library disagreement",
    )
    items = [json.loads(row) for row in messages.splitlines()]
    (pos,) = [
        i
        for i, row in enumerate(items)
        if row["reason"] == "compiler-artifact" and row["target"]["name"] == "pid_core"
    ]
    core = items[pos]

    def change(reason, **fields):
        altered = items.copy()
        altered[pos] = {**core, **fields}
        text = "\n".join(map(json.dumps, altered))
        reject(reason, PAPER["select"], text, target, mode, ROOT)

    change("reused library", fresh=True)
    change("library profile", profile={**core["profile"], "opt_level": "1"})
    change(
        "library profile",
        profile={**core["profile"], "debug_assertions": mode != "debug"},
    )
    change("library source", manifest_path=str(ROOT / "Cargo.toml"))
    change("library object", filenames=core["filenames"] * 2)
    reject(
        "unfinished",
        PAPER["select"],
        "\n".join(messages.splitlines()[:-1]),
        target,
        mode,
        ROOT,
    )
    return lib


def checked_output(rows, patterns):
    need(len(rows) == len(patterns), "incomplete study")
    for line, pattern in zip(rows, patterns, strict=True):
        need(re.fullmatch(pattern, line) is not None, "wrong study")


def maximum(line):
    """Check the printed maximum too. Each child checks its unrounded differences."""
    value = line.split()[-1]
    need(
        re.fullmatch(r"[0-9]+(?:\.[0-9]+)?(?:e[+-]?[0-9]{1,3})?", value) is not None,
        "invalid maximum",
    )
    need(Decimal(value) <= Decimal("1e-11"), "excessive maximum")


def maxima(rows):
    need(len(rows) == 3, "missing maximum")
    for row in rows:
        maximum(row)


def studies(readers, env):
    flag = "-OIBS" if sys.flags.optimize else "-IBS"

    def run(script, *args):
        p = subprocess.run(
            [sys.executable, flag, script, *args],
            cwd=ROOT,
            env=env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=1200,
            text=True,
        )
        print(p.stdout, end="", flush=True)
        if p.stderr:
            print(p.stderr, file=sys.stderr)
        need(p.returncode == 0 and not p.stderr, "study process " + script.name)
        return p.stdout.splitlines()

    tables = run(A / "robot/test.py", readers[A])
    need(
        len(tables) == 2
        and tables[0]
        == "Two trace assignments, one subset, five name changes and five extra errors."
        and re.fullmatch(
            r"Eight tables, two targets each, maximum difference [0-9.e+-]+", tables[1]
        ),
        "robot table coverage",
    )
    maximum(tables[1])
    patterns = [
        r"Four-row pair: products 16 and 9, errors 2 and 1, equal variation product 16",
        "Rust refusals 6",
    ]
    for cols, count, tight, rows in [
        (2, 714, 124, 2),
        (3, 5004, 402, 2),
        (3, 48619, 1935, 3),
    ]:
        patterns += [
            f"{rows} {cols} {count} {tight}",
            f"Rust: {count} both max absolute mean difference [0-9.e+-]+",
        ]
    patterns.append(TABLES)
    observed = run(A / "check.py", readers[A])
    checked_output(observed, patterns)
    differences = [row for row in observed if row.startswith("Rust: ")]
    maxima(differences)
    reject("missing maximum", maxima, differences[:-1])
    maximum("boundary 1e-11")
    for value in ("88.8", "1.00000000000000001e-11", "1e+308"):
        reject("excessive maximum", maximum, "maximum " + value)
    for value in ("-1e-500", "0.1.1", "inf", "nan", "1e+65536"):
        reject("invalid maximum", maximum, "maximum " + value)
    reject("incomplete study", checked_output, observed[:-1], patterns)
    reject("wrong study", checked_output, list(reversed(observed)), patterns)
    for name, result in SCANS.items():
        checked_output(
            run(B / "compare.py", name, "--rust", readers[B]), [f"{name} {result}"]
        )
        checked_output(
            run(B / "direct.py", name, B / name / "results.json"),
            [
                f"{name} {result.split()[0]} comparisons checked with expanded rows, plus group totals"
            ],
        )
    checked_output(
        run(B / "check.py", "--rust", readers[B]),
        [
            re.escape(f"order differences {OLD_DIFFERENCES}"),
            "imaging 105 rejections including seven Rust refusals",
        ],
    )


def sources(expected, observed):
    need(tuple(expected) == tuple(observed) == MRI, "map inventory")
    for name in MRI:
        need(observed[name] == expected[name][0], "map source " + name)


def map_tables(env):
    """No downloads. The table calculation, printed values and figure are different checks."""
    folder = B / "quantitative"
    mode = "-OIBS" if sys.flags.optimize else "-IBS"
    expected = {
        "compare": (
            "197b3ab01142e96310738e35cf7a99df0425f966f56344e37f1b5e40a06e3ce7",
            [
                "Seven arithmetic controls, four expected rejections",
                "150 paired tables and 18 common translations "
                "d8cff2776a33f1f7fe5c3b35fd1aac6a1512a6e842719986e2d4474ba0b67353",
            ],
        ),
        "order": (
            "23912b5567b18e53736f753a2af861dc05302079cc19d3fdb94610a157a8686b",
            [
                "2 bands 209 tables 139 ordered",
                "3 bands 5004 tables 1595 ordered",
                "aligned Counter({True: 150})",
                "unique_condition Counter({True: 150})",
                "cuts equals error 150",
                "distance equals error 150",
                "fixed_min equals error 60",
                "free_min equals error 31",
                "order digest 0226dba3171256dfc09371f07992a0196101baabe06566cf145e28c90b228258",
            ],
        ),
        "entropy": (
            "327ae782d37818cf388df187dc940124b75e7202091de0e671be4be9fd1cd93f",
            [
                "150 inverse checks, four examples and three rejections",
                "all variation {'G2': 150}",
                "all entropy {'G2': 150}",
                "all cell {'G2': 148, 'cell': 2}",
                "all inverse {'inverse': 150}",
                "primary/4 variation {'G2': 25}",
                "primary/4 entropy {'G2': 25}",
                "primary/4 cell {'G2': 23, 'cell': 2}",
                "primary/4 inverse {'inverse': 25}",
                "entropy digest 70fc3f9d9270c88c7a1375dacc089aa2b771488f4a0b20cacac86b70e4778514",
            ],
        ),
        "transfer/score": (
            "9c9ff096515a648e98a829a270ea76f506b2bdc296f1c834407c4b9968a2d33b",
            [
                "order, ties, empty classes and five refusal controls checked",
                "12 visits, 36 band settings, 72 paired comparisons",
                "all saved results match",
            ],
        ),
        "transfer/printed": (
            "c1e6836e72bb36653e1a79528857fbf735657af37a7e5015c657ea2194e13c2a",
            [
                "36 paired settings, 96 coordinate choices, six printed tables and 12 changed tables refused"
            ],
        ),
        "published": (
            "4c2834f4d32c01b1f4c1bf589d5fe8f230340d258091b45b898beb255c5cdd82",
            ["150 cases, two documents, ten changed tables rejected"],
        ),
    }

    def snapshot():
        return {name: stamp(folder / (name + ".py")) for name in expected}

    initial = snapshot()
    sources(expected, initial)
    need(len(initial) == 6, "map count")
    for name in MRI:
        damaged = dict(initial)
        damaged.pop(name)
        reject("map inventory", sources, expected, damaged)
        reject("map source " + name, sources, expected, {**initial, name: "0" * 64})
    completed = []
    for name, (identity, lines) in expected.items():
        script = folder / (name + ".py")
        need(stamp(script) == identity, "map source " + name)
        out = subprocess.run(
            [sys.executable, mode, script],
            cwd=ROOT,
            env=env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=600,
            text=True,
        )
        print(out.stdout, end="", flush=True)
        if out.stderr:
            print(out.stderr, file=sys.stderr)
        need(out.returncode == 0 and not out.stderr, "map run " + name)
        need(stamp(script) == identity, "changed map source " + name)
        rows = out.stdout.splitlines()
        patterns = list(map(re.escape, lines))
        checked_output(rows, patterns)
        reject("incomplete study", checked_output, rows[1:], patterns)
        reject(
            "wrong study", checked_output, [rows[0] + " changed", *rows[1:]], patterns
        )
        completed.append(name)
    need(tuple(completed) == MRI and snapshot() == initial, "map coverage")
    print("Six MRI table checks, twelve source controls and twelve output controls.")
    print("MRI scripts before and after", initial)


def main():
    instructions()
    env = PAPER["controlled_env"]()
    for tool in ("cargo", "rustc"):
        subprocess.run([tool, "-Vv"], cwd=ROOT, env=env, check=True, timeout=60)
    inputs = [root / "read.rs" for root in SOURCES] + [ROOT / "Cargo.lock"]
    before = [stamp(p) for p in inputs]
    print(
        "Source and current lock",
        before,
        "Python",
        sys.version,
        "optimization",
        sys.flags.optimize,
    )
    need(before[:2] == list(SOURCES.values()), "reader source")
    map_tables(env)
    for root, figures in [
        (A, ("matching", "spike-agreement", "renaming", "robot-labels")),
        (B, ("trace-forecast", "stored-action", "face-forecast", "contrast-bands")),
    ]:
        directory = root / "figures"
        reply = subprocess.run(
            [
                sys.executable,
                "-OIBS" if sys.flags.optimize else "-IBS",
                directory / "draw.py",
            ],
            cwd=ROOT,
            env=env,
            text=True,
            capture_output=True,
            timeout=120,
            check=True,
        )
        expected = [n + " " + stamp(directory / (n + ".svg")) for n in figures]
        need(
            not reply.stderr and reply.stdout.splitlines() == expected,
            "figure coverage",
        )
        print(reply.stdout, end="")
    for mode, flags in [("debug", ["-g"]), ("release", ["-O", "-C", "lto=thin"])]:
        with tempfile.TemporaryDirectory(prefix="pid-study-") as tmp:
            work = Path(tmp).resolve()
            target = work / "cargo"
            links, messages = CARGO["build"](
                target, env, "default", release=mode == "release"
            )
            lib = compilation(messages, target, mode, links)
            readers = {}
            identities = {lib: stamp(lib)}
            for root in SOURCES:
                output = work / root.name
                need(not output.exists() and not output.is_symlink(), "existing client")
                subprocess.run(
                    [
                        "rustc",
                        "-Dwarnings",
                        *flags,
                        *links,
                        root / "read.rs",
                        "-o",
                        output,
                    ],
                    cwd=ROOT,
                    env=env,
                    timeout=600,
                    check=True,
                )
                need(output.is_file() and not output.is_symlink(), "missing client")
                readers[root] = output
                identities[output] = stamp(output)
            for path, digest in identities.items():
                print(mode, path.name, digest)
            studies(readers, env)
            need(all(stamp(p) == v for p, v in identities.items()), "changed binaries")
            need([stamp(p) for p in inputs] == before, "inputs changed")
    print("Both original clients in two Rust profiles and all eight figures checked.")


if __name__ == "__main__":
    main()
