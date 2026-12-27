"""Check the enumeration and fixed SMT inputs. Use --execute for both solvers."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import runpy
import subprocess
import tempfile

HOME = Path(__file__).resolve().parent
PIN = "6b0a651a3d12ca878782418847b39109dcec154a373d52f28d7e3b2ec3a68179"
PROPERTIES = (
    "copy independent interior lower maximum minimal minimum order outside posterior "
    "range threshold tied tolerated weights xor"
).split()
WITNESSES = (
    "always correlated empty-event intersection lost-target negative nonminimal "
    "pairwise restricted reverse strict uncovered"
).split()
EXPECTED = {**dict.fromkeys(PROPERTIES, b"sat\nunsat\n"), **dict.fromkeys(WITNESSES, b"sat\nsat\n")}
TOOLS = {
    "z3": (["-in", "-smt2"], "Z3 version 4.16.0 - 64 bit"),
    "cvc5": (["--lang=smt2", "--incremental"], "cvc5 1.4.2 [git 282d5e0 on branch HEAD]"),
}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(x):
    return sha256(x).hexdigest()


def read():
    raw = (HOME / "Inputs.sha256").read_bytes()
    need(digest(raw) == PIN and len(EXPECTED) == 28 and len(WITNESSES) == 12, "manifest")
    files = {}
    for row in raw.decode().splitlines():
        checksum, name = row.split("  ")
        p = HOME / name
        need(p.is_file() and not p.is_symlink() and name not in files, "path")
        files[name] = p.read_bytes()
        need(digest(files[name]) == checksum, "changed " + name)
    need(len(files) == 31, "size")
    cases = {n: files["cases/" + n + ".smt2"] for n in EXPECTED}
    need({p.stem for p in (HOME / "cases").iterdir()} == set(cases), "cases")
    generated = list(runpy.run_path(str(HOME / "generate.py"))["generate"]())
    need(len(generated) == len(cases) and dict(generated) == cases, "generator")
    for key, raw in cases.items():
        need(raw.count(b"(check-sat)") == 2 and raw.endswith(b"(check-sat)\n(exit)\n"), key)
    return cases


def check(key, returncode, output, error):
    need(returncode == 0 and not error and output == EXPECTED[key], (key, returncode, output, error))


def controls():
    tested = 0
    for key in ("order", "reverse"):
        data = EXPECTED[key]
        check(key, 0, data, b"")
        for code, out, err in (
            (0, b"", b""), (1, data, b""), (0, data, b"warning"),
            (0, data + data, b""), (0, b"sat\n", b""), (0, b"sat\nunknown\n", b""),
            (0, b"unsat\n" + data[4:], b""), (0, b"sat\nsat\n" if key == "order" else b"sat\nunsat\n", b""),
        ):
            try:
                check(key, code, out, err)
            except ValueError as ex:
                need(ex.args == ((key, code, out, err),), "reason")
                tested += 1
            else:
                raise ValueError("false positive")
    need(tested == 16, "control roster")
    print("28 inputs regenerated, 16 malformed solver responses rejected")


def execute(inputs, programs, dest):
    records = {}
    env = {"HOME": str(dest), "PATH": os.defpath, "LC_ALL": "C", "TMPDIR": str(dest)}
    for (solver, (flags, version)), binary in zip(TOOLS.items(), programs, strict=True):
        identity = digest(binary.read_bytes())
        v = subprocess.run([binary, "--version"], env=env, cwd=dest, capture_output=True,
                           timeout=15, stdin=subprocess.DEVNULL)
        need(v.returncode == 0 and not v.stderr and v.stdout.decode().splitlines()[0] == version, "version")
        print(solver, version, identity, *flags, flush=True)
        statuses = {}
        for key in sorted(inputs):
            p = subprocess.run([binary, *flags], input=inputs[key], env=env, cwd=dest, capture_output=True, timeout=90)
            print(solver, key, digest(inputs[key]), p.returncode, repr(p.stdout), repr(p.stderr), flush=True)
            check(key, p.returncode, p.stdout, p.stderr)
            statuses[key] = p.stdout
        need(digest(binary.read_bytes()) == identity, "changed solver")
        records[solver] = statuses
    need(records == {k: EXPECTED for k in TOOLS} and inputs == read(), "incomplete run")
    print("2 solvers, 28 cases each, satisfiable premises, 16 unsatisfiable negations, 12 counterexamples per solver")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--execute", nargs=2, type=Path, metavar=("Z3", "CVC5"))
    args = cli.parse_args()
    packet = read()
    controls()
    runpy.run_path(str(HOME / "enumerate.py"))["run"]()
    if args.execute:
        with tempfile.TemporaryDirectory() as work:
            execute(packet, [p.resolve(strict=True) for p in args.execute], Path(work).resolve())
    else:
        print("Inputs and integer or rational examples only. No solver run.")
