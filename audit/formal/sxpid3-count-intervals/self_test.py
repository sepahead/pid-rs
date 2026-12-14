"""Check the evidence readers with known good inputs and single changes.

This script tests Python predicates. It cannot replace a fresh Lean replay.
"""
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import basis
import replay
from receipt import pinned, reference, require, validate


def reject(reason, call, *args):
    try:
        call(*args)
    except ValueError as exc:
        if str(exc) != reason:
            raise RuntimeError(f"wanted {reason!r}, got {exc!r}") from exc
    else:
        raise RuntimeError("accepted " + reason)
    print("rejected", reason)
    return 1


def change(raw, old, new):
    require(old in raw and new != old, "missing mutation")
    return raw.replace(old, new, 1)


def matrix_tests(src):
    replay.prepare(src)
    stream = io.StringIO()
    with redirect_stdout(stream):
        basis.compare(src)
    require(stream.getvalue() == "zeta 129 terms\nmobius 65 terms\nsix minus seven [(6, 16, -48)]\n",
            "baseline matrices")
    failures = 0
    for name, old, new, reason in [
        ("RegistryData", "[1]", "[true]", "mask families"),
        ("RegistryData", "[1, 2]", "[1, 3]", "mask families"),
        ("RegistryData", "[1, 2]", "[2, 1]", "mask families"),
        ("A2Rows", "(true, 0)", "(true, 18), (true, 0)", "signed index in zeta"),
        ("A2Rows", "(true, 0)", "(true, false)", "signed index in zeta"),
        ("A2Rows", "(true, 0)", "(1, 0)", "signed index in zeta"),
        ("A2Rows", "(true, 0)", "(true, 0), (false, 0), (true, 0)", "column order in zeta"),
        ("A2Rows", "(true, 0), (true, 7)", "(true, 7), (true, 0)", "column order in zeta"),
        ("A2Rows", "(true, 0), ", "", "term count in zeta"),
        ("A2Rows", "(true, 0)", "(false, 0)", "zeta"),
        ("A2Rows", "(false, 9)", "(true, 9)", "mobius"),
        ("A2Rows", "(false, 9)", "(false, 9.0)", "signed index in mobius"),
        ("A2Rows", "prelude", "prelude ", "bytes of A2Rows.lean"),
        ("RegistryData", "prelude", "prelude ", "bytes of RegistryData.lean"),
    ]:
        file = src / (name + ".lean")
        original = file.read_bytes()
        file.write_bytes(change(original, old.encode(), new.encode()))
        failures += reject(reason, basis.compare, src)
        file.write_bytes(original)
    return failures


def graph_tests(tmp, names, records):
    for name in ("terms.json", "statements.json", "CandidateAudit.lean", "Terms.lean", "STATEMENTS.txt"):
        (tmp / name).write_bytes((HERE / name).read_bytes())
    original = (tmp / "terms.json").read_bytes()
    failures = 0
    for file, old, new, reason in [
        ("terms.json", b"{", b'{"CountEnclosure.all_coordinates": false,', "duplicate field"),
        ("terms.json", b'"nodes": 852', b'"nodes": 0, "nodes": 852', "duplicate field"),
        ("terms.json", b'"nodes": 852', b'"nodes": 852.0', "node count"),
        ("terms.json", b'"nodes": 852', b'"nodes": false', "node count"),
        ("terms.json", b'"nodes": 852', b'"nodes": 851', "total node count"),
        ("terms.json", b'"nodes": 852', b'"nodes": NaN', "nonfinite number NaN"),
        ("terms.json", b'"nodes": 852', b'"nodes": 852, "x": 1', "fields"),
        ("terms.json", b'b92c4ed5', b'Z92c4ed5', "term digest"),
        ("terms.json", b'b92c4ed5', b'b92c4ed6', "bytes of terms.json"),
        ("terms.json", b'CountEnclosure.contained', b'unknown', "dependencies"),
        ("terms.json", b'CountEnclosure.contained', b'CountEnclosure.all_coordinates', "dependencies"),
        ("terms.json", b'CountEnclosure.contained', b'CountEnclosure.independent_formula', "dependencies"),
        ("terms.json", b'"CountEnclosure.inner",', b'', "not a strict dependency order"),
        ("statements.json", b'{', b'{"PIDRealTail.sharp": "False",', "duplicate field"),
        ("statements.json", b'"OddProof"', b'"Inner"', "bytes of statements.json"),
        ("statements.json", b'"OddProof"', b'1', "declaration names"),
        ("CandidateAudit.lean", b'#check @PIDRealTail.sharp', b'', "declaration order"),
        ("Terms.lean", b'PIDRealTail.sharp', b'Fake.sharp', "declaration order"),
        ("STATEMENTS.txt", b'propext', b'missing', "bytes of STATEMENTS.txt"),
    ]:
        path = tmp / file
        raw = path.read_bytes()
        path.write_bytes(change(raw, old, new))
        failures += reject(reason, reference, tmp)
        path.write_bytes(raw)
    require(reference(tmp) == (names, records), "round trip")
    failures += reject("roster", validate, names, {})
    # Drive the actual command line. The duplicate used to give an identical diagram.
    for file in ("map.py", "receipt.py"):
        (tmp / file).write_bytes((HERE / file).read_bytes())
    flags = ["-O"] if sys.flags.optimize else []
    command = [sys.executable, *flags, "-I", "-S", "-B", str(tmp / "map.py")]
    good = subprocess.run(command, capture_output=True, timeout=30, check=True)
    require(good.stdout == (HERE / "DEPENDENCIES.md").read_bytes() and not good.stderr, "printed graph")
    (tmp / "terms.json").write_bytes(change(original, b"{", b'{"CountEnclosure.all_coordinates": false,'))
    bad = subprocess.run(command, capture_output=True, timeout=30)
    require(bad.returncode == 1 and not bad.stdout and
            bad.stderr.splitlines()[-1:] == [b"ValueError: duplicate field"], "duplicate diagram")
    return failures + 1


def replay_tests(src, names):
    count = 0
    for lexeme in ("OddCheck", "OddFalse", "Controls", "Terms", "CandidateAudit"):
        f = lexeme + ".lean"
        count += reject("bytes of " + f, pinned, f, (src / f).read_bytes() + b"\n")
    raw = replay.read_source(HERE, "Rejected.lean.txt")
    count += reject("bytes of Rejected.lean.txt", pinned, "Rejected.lean.txt",
                    raw.replace(b"1,.eq,1,1", b"1,.lt,0,0"))
    for name in ("OddFalse", "Rejected"):
        raw = replay.read_source(HERE, name + ".expected.txt")
        replay.diagnostic(name, raw)
        for edited in (b"", raw + b"error: extra\n", raw.replace(b"Type mismatch", b"timeout"),
                       raw.replace(b"but is expected to have type", b"")):
            count += reject("diagnostic " + name, replay.diagnostic, name, edited)
    count += reject("diagnostic Rejected", replay.diagnostic, "Rejected",
                    raw.replace(b"lo := 1, hi := 1", b"lo := 0, hi := 1"))
    # Synthetic frames test field validation only. The full digest check runs on real terms.
    name = next(iter(names))
    row = dict(name=name, owner=names[name], trust=1025, axioms=sorted(replay.judge.AXIOMS),
               closure=[name], frame=dict(nodes=[["test"]], typeRoot=0, proofRoot=0))
    def inspect(record):
        return replay.proof_record(json.dumps(record).encode(), name, names)
    require(inspect(row)["nodes"] == 1, "frame baseline")
    for field, value, reason in [("trust", 1025.0, "term "), ("owner", "Inner", "term "),
                                 ("axioms", [], "term "), ("closure", [name, name], "closure "),
                                 ("closure", [], "closure "), ("typeRoot", False, "frame "),
                                 ("proofRoot", 1, "frame "), ("nodes", [], "frame ")]:
        other = deepcopy(row)
        (other if field in other else other["frame"])[field] = value
        count += reject(reason + name, inspect, other)
    modules = [str(i) for i in range(52)]
    commands = {key: (int(key in ("Rejected", "OddFalse")), replay.hash_bytes(b""), 0)
                for key in ["version", *modules, *names, "OddFalse", "Rejected", "fresh"]}
    replay.check_commands(commands, modules, names)
    for missing in (commands, ["fresh"], ["Rejected"], [name]):
        count += reject("command roster", replay.check_commands,
                        {k: v for k, v in commands.items() if k not in missing}, modules, names)
    for label, code in (("OddFalse", 0), ("Rejected", 2), ("fresh", False), ("fresh", 1)):
        count += reject("exit status " + label, replay.check_commands,
                        {**commands, label: (code, replay.hash_bytes(b""), 0)}, modules, names)
    count += reject("kernel output", replay.check_commands,
                    {**commands, "fresh": (0, replay.hash_bytes(b"unexpected"), 0)}, modules, names)
    return count


def main():
    names, records = reference()
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        src = root / "source"
        src.mkdir()
        counts = matrix_tests(src), graph_tests(root, names, records), replay_tests(src, names)
    require(counts == (14, 21, 32), "test counts " + repr(counts))
    print("Python rejections for basis, graph and replay:", *counts)


if __name__ == "__main__":
    main()
