"""Recompute the finite results. External proof execution and fresh simulation are separate."""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
VERSION = "1.91.1"
SOURCE = "88f656ee095b856045b542156400acfb702e547736aa19ac3b32b650f486c1c4"
ROSTER = "2d68e88f905b93be25a78e9befa6fdc921e70b2335abbc5ea95a0e49673b80df"


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return sha256(data).hexdigest()


def roster():
    raw = (HERE / "files.sha256").read_bytes()
    need(digest(raw) == ROSTER, "unreviewed roster")
    names = set()
    for line in raw.decode().splitlines():
        value, name = line.split("  ")
        p = HERE / name
        need(p.resolve(strict=True) == p and name not in names and p.is_file(), "not unique or regular")
        need(digest(p.read_bytes()) == value, f"changed {name}")
        names.add(name)
    need(digest((HERE.parent / "symmetric-response/figures/draw.py").read_bytes()) ==
         "3037caa153d4423ddaa9c16a455b7039b51b01275b5b6c9c92cce30ffbcbd39a", "drawing helper")
    actual = {p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
              if p.is_file() and p.suffix in {".rs", ".py", ".lean", ".smt2", ".json", ".txt", ".svg"}
              and p != HERE / "check.py"}
    need(names == actual, "unlisted input or incomplete roster")
    return names


def script(program, *args, timeout=600):
    flags = "-OIBS" if sys.flags.optimize else "-IBS"
    run = subprocess.run([sys.executable, flags, HERE / program, *args], cwd=HERE,
                         capture_output=True, timeout=timeout)
    if run.returncode or run.stderr:
        raise ValueError(f"{program}: {run.returncode}, {run.stdout[-300:]!r}, {run.stderr[-500:]!r}")
    return run.stdout


def exact(program, file, *args):
    data = script(program, *args)
    expected = (HERE / file).read_bytes()
    need(data and data == expected, f"mismatch {program} / {file}")
    print(program, file, digest(data), flush=True)
    return json.loads(data)


def reader():
    summary = exact("trains.py", "totals.json")["runs_by_version_and_length"]
    need(set(summary) == {"3.10.0", "3.11.0"} and
         all(r["1"]["pairs"] == 186 and r["64"]["pairs"] == 24 and r["64"]["commands"] == 19
             and r["64"]["final_clip_incorrect"] == 256 for r in summary.values()), "simulation totals")
    codes = exact("decision.py", "results.json")
    for group, n, k in [("limited", 10, 1535988), ("observed", 10, 198192), ("broad", 7, 3245385)]:
        data = codes[group]["codes"]
        need(len(data) == n and all(len(row["replacements"]) == 4 for row in data.values()), "methods")
        need(sum(t["tried"] for r in data.values() for t in r["replacements"].values()) == k,
             "coverage " + group)
    exact("practical.py", "practical.json", "tables")
    report = exact("boundary.py", "boundary.json")
    outcomes = script("report_tests.py")
    need(outcomes == b"186 491475 125796 6000\n561 328450 271566 23255\n", "report domain")
    print("Both readers checked against the exact sets of possible answers for 2 x 623271 reports.")
    need(report["two_inputs"] == {"assignments": 467874, "symbols": 51, "rejected": 0, "wrong": 0},
         "two-input code")
    for lag, expected in (("one", (1062, 749, 728, 564)), ("any", (23498, 17284, 16827, 14816))):
        rejected = report[lag]["rejected"]
        keys = ("agreement", "unequal_or_agreement", "limited", "exact_for_this_scheme")
        need(tuple(rejected[k] for k in keys) == expected, "rejected reports " + lag)
    classes = exact("scope.py", "classes.json")
    need([classes[r]["symbols"] for r in ("one", "any", "arbitrary")] == [3, 4, 8], "classes")
    exact("certificates.py", "witnesses.json")
    measures = json.loads((HERE / "measurements.json").read_bytes())
    totals = script("export_cost.py", "read", "measurements.json")
    need(len(measures["summary"]) == 6 and json.loads(totals) == measures["summary"], "recorded times")
    drawings = script("figures/draw.py").decode().splitlines()
    need(drawings == [n + " " + digest((HERE / "figures" / (n+".svg")).read_bytes())
                      for n in ("wrist-record", "wrist-labels", "wrist-rejection")], "missing or changed figure")
    text = script("proof.py", "--read-only")
    need(text == b"Read-only source and hostile checks. No proof or solver executed.\n", "reader")
    need(script("limits.py") == b"Boundary files and hostile tests only. No external tool executed.\n",
         "boundary reader")
    print("Three figures and the six timing summaries agree. No fresh timings or simulations.")
    exact("worlds.py", "worlds.json")
    controls = script("test_worlds.py")
    need(controls == (b"17 altered runs, 2 address and 4 inventory failures. Tie, clipping and sign controls.\n"
                      b"15 altered totals and decisions rejected.\n"), "return comparison rejections")
    pictures = script("figures/draw_worlds.py").decode().splitlines()
    need(pictures == [name + " " + digest((HERE / "figures" / (name+".svg")).read_bytes())
                      for name in ("world-returns", "switch-histories", "earliest-fields")],
         "changed two-world figure")
    print("Three feedback figures. All 80 projections, 32 subsets, 1024 choices and 38 rejection tests.")

    print(text.decode().strip())


def source_tree(root):
    # Compare every source file in the pinned crate, build utilities and dependency declarations.
    base = root.resolve(strict=True)
    files = [base / f for f in ("Cargo.toml", "Cargo.lock", "scripts/pid_core_build.py")]
    files += [p for p in sorted((base / "crates/pid-core").rglob("*")) if p.is_file()]
    data = bytearray()
    for p in files:
        need(p.resolve(strict=True) == p, "linked build input")
        data.extend(f"{digest(p.read_bytes())}  {p.relative_to(base).as_posix()}\n".encode())
    need(len(files) == 112 and digest(data) == SOURCE, "use the pinned pid-rs archive")
    return base


def compiled(archive, temp):
    source = source_tree(archive)
    env = {**os.environ, "CARGO_NET_OFFLINE": "true", "RUSTUP_TOOLCHAIN": VERSION,
           "CARGO_BUILD_JOBS": "2"}
    need(not any(env.get(k) for k in ("RUSTC", "RUSTC_WRAPPER", "RUSTC_WORKSPACE_WRAPPER",
                                     "RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS")), "compiler override")

    def execute(*args, limit=900):
        print(Path(args[0]).name, *args[1:3], flush=True)
        return subprocess.check_output(args, cwd=temp, env=env, timeout=limit)

    for name in ("rustc", "cargo"):
        version = execute(name, "--version").decode().split()
        need(version[:2] == [name, VERSION], "toolchain " + name)
    sys.path.insert(0, str(source / "scripts"))
    from pid_core_build import ROOT, build
    need(ROOT == source, "wrong Cargo helper")
    flags, messages = build(temp / "target", env, "geometry", release=True, offline=True)
    need(messages and "--extern" in flags, "missing Cargo artifact")
    execute("rustc", *flags, "-Dwarnings", "-O", HERE / "compare.rs", "-o", "compare")
    data = execute(temp / "compare")
    # Retain exact integer results and compare the platform's logs by absolute tolerance.
    sys.path.insert(0, str(HERE))
    from decision import rust_check
    rust_check(data.decode(), json.loads((HERE / "results.json").read_bytes()))
    print("34 comparisons. Rust.txt byte match:", data == (HERE / "Rust.txt").read_bytes(), digest(data))
    execute("rustc", *flags, "-Dwarnings", "-Coverflow-checks=on", "-O",
            HERE / "histories.rs", "-o", "history")
    stats = script("rust_history.py", temp / "history")
    first = b"1282 inputs, 7692 records, 99996 numbers, 10 reader and 3 client rejections."
    need(stats.splitlines()[0] == first and len(stats.splitlines()) == 3, "new client scope")
    print(stats.decode(), end="")
    flags = ["--edition=2021", "-Dwarnings", "-Coverflow-checks=on", HERE / "search.rs"]
    execute("rustc", *flags, "--test", "-o", "tests")
    tests = execute(temp / "tests", "--test-threads=1")
    need(tests.count(b" ... ok\n") == 4 and b"4 passed; 0 failed; 0 ignored;" in tests and
         b"0 filtered out;" in tests, "missing Rust tests")
    execute("rustc", *flags, "-O", "-o", "screen")
    result = script("lag.py", "screen", temp / "screen", timeout=1900)
    need(result == b"640 matched development steps for east counts, request and both feedback currents.\n"
         + (HERE / "Screen.txt").read_bytes(), "surrogate results")
    need(source == source_tree(source), "changed Cargo inputs")
    print("Four Rust controls and the 612066-plan surrogate agree. The surrogate is not NEST.")


def formal(lean, z3, cvc5):
    out = script("proof.py", "--bin", lean, "--z3", z3, "--cvc5", cvc5, timeout=3600)
    need(len(out.splitlines()) == 22 and out.endswith(
        b"17 named types and terms, 15 pairs, fresh replay, 17 queries and endpoint control per solver.\n"
    ), "formal command roster")
    print(out.decode(), end="")
    exact("certificates.py", "witnesses.json", "--z3", z3, "--cvc5", cvc5)
    print("Each solver returned nine additional answers on the three graphs.")
    extra = script("limits.py", "--formal", lean, z3, cvc5, timeout=3600)
    need(len(extra.splitlines()) == 20 and extra.endswith(
        b"Seven boundary theorems, seven example pairs, fresh replay, seven queries per solver.\n"
    ), "boundary command roster")
    print(extra.decode(), end="")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--compiled", type=Path, help="directory of a clean pid-rs reference archive")
    p.add_argument("--formal", nargs=3, type=Path, metavar=("LEAN_BIN", "Z3", "CVC5"))
    a = p.parse_args()
    need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode, "use -IBS or -OIBS")
    before = roster()
    reader()
    if a.compiled:
        with tempfile.TemporaryDirectory() as work:
            compiled(a.compiled, Path(work).resolve())
    if a.formal:
        formal(*(q.resolve(strict=True) for q in a.formal))
    need(roster() == before, "changed study files")
    print(f"Checked {len(before)} inputs. Compiled={bool(a.compiled)}. Formal={bool(a.formal)}.")
