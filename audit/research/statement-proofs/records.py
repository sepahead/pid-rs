"""Read the five retained local observations. No kernel or solver is executed."""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
RECORDS = HERE / "runs"
PIN = "3897d071c4d7a851ce60c4ed49c23115596437629f60b01a660349a50a40ccad"
PROGRAMS = {
    "events": "statement-proofs",
    "extension": "statement-proofs/extensions",
    "bounds": "component-bounds",
    "choices": "statement-proofs/smt",
    "intervals": "component-bounds/smt",
}
EVENTS = "FaultTolerantInformation OrderSum SourceOrder FaultScore Decision Availability "
LAUNCHES = {
    "events": EVENTS + "Applications Observe Types Terms Changed Extra replay",
    "extension": (EVENTS + "Components TargetChain AvailabilityOrder PairOrder MaskChecks "
                  "Checks Observe Types Terms ExtWrong intersection/Availability "
                  "intersection/AvailabilityOrder intersection/PairOrder replay"),
    "bounds": ("FaultTolerantInformation OrderSum SourceOrder FaultScore Components BoxOrder "
               "BoxIntegral BoxBounds BoxSupport Relabel Permutation XorAtoms Switch SwitchRate "
               "Envelope Moment TaylorPair TaylorPolynomial TaylorShift TaylorBounds TaylorAtom "
               "Differences Quadratic WidthDomain RationalPair Quadrature OddPrimitive OddShift "
               "OddBounds MomentApplication MixtureApplication SmallWidth PositiveDifference "
               "StrictPrimitive Mixture Nested LogSeries RangeReduction LogGuarantee BoxChecks "
               "Observe Types Terms BoxWrong replay"),
}
NEGATIVES = {"Changed", "ExtWrong", "intersection/PairOrder", "BoxWrong"}
WITNESSES = {
    "choices": ("always correlated empty-event intersection lost-target negative nonminimal "
                "pairwise restricted reverse strict uncovered"),
    "intervals": ("unsupported scale equal-axes repeated reverse touch nonuniform wrong-fourth "
                  "wrong-cubic reversal one four"),
}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return sha256(data).hexdigest()


def read(path):
    require(path.is_file() and not path.is_symlink(), "regular input")
    return path.read_bytes()


def index(raw):
    data = json.loads(raw)
    require(set(data) == {s + ".txt" for s in PROGRAMS}, "observation roster")
    for group, folder in PROGRAMS.items():
        row = data[group + ".txt"]
        require(row["program"] == folder + "/replay.py", "program")
        require(set(row["runs"]) == {"-IBS", "-OIBS"}, "interpreter modes")
        for run in row["runs"].values():
            require(type(run["exit"]) is int and run["exit"] == 0, "observed status")
            size = run["max_resident_bytes"]
            require(type(size) is int and size > 0, "memory")
            seconds = run["elapsed_seconds"]
            require(type(seconds) is str and re.fullmatch(r"[0-9]+\.[0-9]{2}", seconds)
                    and float(seconds) > 0, "elapsed time")
    require(digest(raw) == PIN, "original index")
    return data


def solver_lines(group, path):
    inputs = sorted(path.glob("*.smt2"))
    witnesses = set(WITNESSES[group].split())
    require(len(inputs) == {"choices": 28, "intervals": 32}[group]
            and len(witnesses) == 12 and witnesses <= {p.stem for p in inputs}, "solver inputs")
    lines = []
    for solver in ("z3", "cvc5"):
        for p in inputs:
            answer = b"sat\nsat\n" if p.stem in witnesses else b"sat\nunsat\n"
            lines.append(f"{solver} {p.stem} {digest(read(p))} 0 {answer!r} b''")
    return lines


def check(group, entry, program, output, cases):
    require(digest(program) == entry["program_sha256"], "program bytes")
    lines = output.decode().splitlines()
    if group in LAUNCHES:
        launches = [line.split() for line in lines if re.fullmatch(
            r"\S+ [0-9]+ [0-9]+ [0-9a-f]{64}", line)]
        require([row[0] for row in launches] == LAUNCHES[group].split(), "launches")
        for name, status, size, _ in launches:
            require(status == ("1" if name in NEGATIVES else "0"), "diagnostic status")
            if name in NEGATIVES or name in {"Terms", "Types", "replay", "Extra"}:
                require(int(size) > 0, "empty observation")
    else:
        results = [line for line in lines if line.startswith(("z3 ", "cvc5 "))
                   and not line.startswith(("z3 Z3 ", "cvc5 cvc5 "))]
        require(results == cases, "solver observations")
    require(digest(output) == entry["stdout_sha256"], "output bytes")


def reject(reason, call, *args):
    try:
        call(*args)
    except ValueError as exc:
        require(str(exc) == reason, "unexpected diagnostic " + str(exc))
    else:
        raise ValueError("missed " + reason)


def audit(controls=False):
    raw = read(RECORDS / "index.json")
    data = index(raw)
    require({p.name for p in RECORDS.iterdir()} == set(data) | {"index.json"}, "record files")
    tested = lean_calls = solver_calls = 0
    for group, folder in PROGRAMS.items():
        entry = data[group + ".txt"]
        src = HERE.parent / folder
        program = read(src / "replay.py")
        output = read(RECORDS / (group + ".txt"))
        cases = [] if group in LAUNCHES else solver_lines(group, src / "cases")
        check(group, entry, program, output, cases)
        lean_calls += len(LAUNCHES.get(group, '').split())
        solver_calls += len(cases)
        if not controls:
            continue
        reject("program bytes", check, group, entry, program + b" ", output, cases)
        reject("output bytes", check, group, entry, program, output + b"\n", cases)
        if group in LAUNCHES:
            changed = {"events": b"Changed", "extension": b"ExtWrong", "bounds": b"BoxWrong"}[group]
            reject("launches", check, group, entry, program, output.replace(b"replay 0 ", b"lost 0 "), cases)
            reject("diagnostic status", check, group, entry, program,
                   output.replace(changed + b" 1 ", changed + b" 0 "), cases)
        else:
            reject("solver observations", check, group, entry, program,
                   output.replace(b"sat\\nunsat", b"sat\\nsat", 1), cases)
            reject("solver observations", check, group, entry, program,
                   output.replace(b" 0 b'sat", b" 1 b'sat", 1), cases)
        tested += 4
    require((len(data), lean_calls, solver_calls) == (5, 78, 120), "observation counts")
    print("Five stored outputs, ten statuses, 78 Lean calls and 120 solver cases across two solvers.")
    if controls:
        reject("observation roster", index, b"{}")
        reject("observed status", index, raw.replace(b'"exit": 0', b'"exit": false', 1))
        reject("interpreter modes", index, raw.replace(b'"-OIBS"', b'"-IBS"', 1))
        reject("original index", index, raw + b" ")
        require(tested == 20, "control roster")
        print("Rejected 24 alterations. No proof tool ran.")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("use no argument or --self-test")
    audit(bool(sys.argv[1:]))
