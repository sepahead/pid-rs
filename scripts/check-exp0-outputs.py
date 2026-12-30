#!/usr/bin/env python3
"""Exercise the actual exp0 and replay binaries on a private set of files.

Run with -I -S -B and with -O -I -S -B on a POSIX host. The two profiles
are selected by Cargo. The checks concern records, not estimator accuracy.
"""

import argparse
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("case_results", "monotonicity_violations", "normalized_invariant_violations",
          "geometry_warnings", "geometry_abstentions")
SCOPE = "high_dimensional_mi_coherence"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def binary(crate, name, filename, release):
    command = ["cargo", "build", "--locked", "--message-format=json-render-diagnostics",
               "-p", crate, "--bin", name]
    if crate == "pid-core":
        command.append("--all-features")
    if release:
        command.append("--release")
    output = subprocess.check_output(command, cwd=ROOT, timeout=1200)
    source = ROOT / "crates" / crate / "src" / "bin" / filename
    matches = []
    for line in output.splitlines():
        item = json.loads(line)
        if item["reason"] != "compiler-artifact" or not item.get("executable"):
            continue
        target = item["target"]
        if (target["kind"] == ["bin"] and target["name"] == name
                and Path(target["src_path"]).resolve() == source):
            matches.append(Path(item["executable"]).resolve(strict=True))
    require(len(matches) == 1, f"expected one Cargo executable for {name}")
    return matches[0]


def run(directory, binary_path, *args, status=0, error=b"", pipe=False):
    stdout = subprocess.PIPE
    if pipe:
        reader, stdout = os.pipe()
        os.close(reader)  # No reader exists, including before the first write.
    try:
        job = subprocess.run([binary_path, *args], cwd=directory, stdout=stdout,
                             stderr=subprocess.PIPE, timeout=900, check=False)
    finally:
        if pipe:
            os.close(stdout)
    require(job.returncode == status and error in job.stderr,
            (binary_path.name, args, job.returncode, job.stderr[:500]))
    return job.stdout


def parse(raw):
    def unique(items):
        result = {}
        for key, value in items:
            require(key not in result, "duplicate JSON key")
            result[key] = value
        return result

    def reject_number(value):
        raise ValueError(f"invalid JSON number: {value}")

    return json.loads(raw, object_pairs_hook=unique, parse_constant=reject_number)


SYSTEMS = ("independent_additive", "redundant_copy", "unique_s1", "xor_like")
BASE = {(system, dimension) for system in SYSTEMS for dimension in (10, 64, 256)}


def interval(text, digits):
    require(re.fullmatch(r"-?\d{1,5}\.\d{" + str(digits) + "}", text), "display precision")
    center = Fraction(text)
    delta = Fraction(1, 2 * 10**digits)
    return center - delta, center + delta


def decide(low, high):
    # The interval must lie to one side with room for arithmetic rounding.
    # This additional margin applies only to the displayed-row check.
    slack = Fraction(1, 10**8)
    require(low <= high and (low > slack or high < -slack), "unresolved rounded comparison")
    return low > 0


def margin(value):
    return max(Fraction(1, 20), abs(value) / 10)


def recount(lines):
    """Use exact fractions for the intervals implied by the printed precision."""
    seen = set()
    single = tested = bounds = 0
    for line in lines:
        columns = line.split("|")
        header = columns[0].split()
        if not header or header[0] not in SYSTEMS:
            continue
        require(len(header) == 3 and header[1].startswith("d=")
                and header[2] == "seed=42", "system header")
        key = header[0], int(header[1][2:])
        require(key in BASE and key not in seen, "unexpected or repeated system")
        seen.add(key)
        info = re.fullmatch(r"\s*I1=\s*(\S+)\s+I2=\s*(\S+)\s+I12=\s*(\S+)\s+CoI=\s*\S+\s*",
                            columns[1])
        require(info, "information columns")
        a, b, joint = (interval(x, 3) for x in info.groups())
        for lo, hi in (a, b):
            # x - margin(x) increases with x. The difference decreases with j.
            single += decide(lo - margin(lo) - joint[1], hi - margin(hi) - joint[0])
        if not decide(joint[0] - Fraction(1, 20), joint[1] - Fraction(1, 20)):
            continue
        tested += 1
        ratios = re.fullmatch(r"\s*r_bar=(\S+)\s+v_bar=(\S+)\s*", columns[2])
        require(ratios, "degree columns")
        failed = False
        for number in ratios.groups():
            lo, hi = interval(number, 2)
            below = decide(-hi - margin(hi), -lo - margin(lo))
            above = decide(lo - margin(lo) - 2, hi - margin(hi) - 2)
            failed |= below or above
        bounds += failed
    require(seen == BASE, "missing system")
    return single, tested, bounds


def compare_rows(doc, lines):
    single, tested, bounds = recount(lines)
    require(single == doc["monotonicity_violations"]
            and bounds == doc["normalized_invariant_violations"], "individual rows")
    return single, tested, bounds


def altered_rows(doc, lines):
    def reject(expected, trial, rows):
        try:
            compare_rows(trial, rows)
        except ValueError as exc:
            require(str(exc) == expected, f"wrong row refusal: {exc}")
        else:
            raise ValueError(f"accepted {expected}")

    pos = next(i for i, line in enumerate(lines) if line.lstrip().startswith("redundant_copy d=10 "))
    line = lines[pos]
    remainder = lines[:pos] + lines[pos + 1:]
    reject("missing system", doc, remainder)
    reject("unexpected or repeated system", doc, lines + [line])
    reject("system header", doc, remainder + [line.replace("seed=42", "seed=43")])
    uncertain, count = re.subn(r"I12=\s*\S+", "I12= 0.050", line)
    require(count == 1, "joint replacement")
    reject("unresolved rounded comparison", doc, remainder + [uncertain])
    for key in ("monotonicity_violations", "normalized_invariant_violations"):
        reject("individual rows", {**doc, key: doc[key] + 1}, lines)


def check_sweep(doc, stdout, verdict):
    pivot = doc["geometry_warnings"] or doc["geometry_abstentions"]
    disposition = "PIVOT" if pivot else "GO"
    require(doc["geometry_disposition"] == disposition, "geometry disposition")
    require(doc["monotonicity_violations"] <= 24 and doc["normalized_invariant_violations"] <= 12
            and doc["geometry_warnings"] <= 3 and doc["geometry_abstentions"] <= 3, "case limits")
    summary = [
        "--- Experiment 0 Summary ---",
        f"Verdict Scope: {SCOPE}",
        "Case Results: 12",
        f"Geometry Warnings: {doc['geometry_warnings']}",
        f"Geometry Abstentions: {doc['geometry_abstentions']}",
        f"Geometry Disposition (descriptive, non-gating): {disposition}",
        f"Monotonicity Violations (= CMI nonnegativity): {doc['monotonicity_violations']}",
        f"Normalized Invariant Bound Violations: {doc['normalized_invariant_violations']}",
        f"MI/Coherence Verdict: {verdict}",
        "Atom Measure Validation: not_adjudicated reason=no_matching_shared_exclusions_measure_oracle_ran",
        "Atom Estimator Validation: blocked reason=measure_validation_not_adjudicated_and_application_validation_not_established",
    ]
    lines = stdout.decode("utf-8").splitlines()
    require(lines[-len(summary):] == summary and lines.count(summary[0]) == 1
            and sum(line.startswith("MI/Coherence Verdict:") for line in lines) == 1,
            "printed summary")
    compare_rows(doc, lines)
    return summary


def validate_pair(summary, log, stdout):
    raw = summary.read_bytes()
    doc = parse(raw)
    events = [parse(row) for row in log.read_bytes().splitlines()]
    expected_inputs = {"n": 500, "k": 3, "dims": [10, 64, 256], "hash_project_to": 64,
                       "seeds": [42]}

    def inputs_match(data):
        return all(json.dumps(data[key]) == json.dumps(value)
                   for key, value in expected_inputs.items())

    require(inputs_match(doc) and doc["case_results"] == 12, "default inputs")
    require(all(type(doc[key]) is int and doc[key] >= 0 for key in FIELDS), "counts")
    bad = doc["monotonicity_violations"] + doc["normalized_invariant_violations"]
    verdict = "NO-GO" if bad else "GO"
    lines = check_sweep(doc, stdout, verdict)
    for role, line in zip(["measure", "estimator"], lines[-2:], strict=True):
        check = doc["atom_validation"][role]
        require(f"Atom {role.title()} Validation: {check['status']} reason={check['reason']}" == line,
                "atom scope")
    expected = ["run_started", "config_logged"] + ["pid_metric"] * 6 + ["artifact_logged"]
    if bad:
        expected.append("error_logged")
        require(events[-2]["recoverable"] is True
                and events[-2]["message"] == f"Experiment 0 {SCOPE} verdict: {verdict}",
                "missing negative finding")
    require([e["type"] for e in events] == expected + ["run_ended"], "event sequence")
    require(events[0]["run_id"] == events[-1]["run_id"] == "exp0-rust-quick-run"
            and events[-1]["status"] == "succeeded"
            and events[-1]["message"] == f"Exp0 {SCOPE} verdict: {verdict}; "
            "atom measure validation: not_adjudicated; atom estimator validation: blocked",
            "execution status")
    config = events[1]["config"]
    require(events[0]["config_hash"] == events[1]["config_hash"]
            and config["experiment"] == "exp0" and config["strict_gate_enforced"] is False
            and config["strict_band_requested"] is False and inputs_match(config), "run configuration")
    resampling = config["uncertainty"]
    require(resampling["enabled"] is False
            and all(type(resampling[k]) is int and resampling[k] == 0 for k in ("n_boot", "n_perm")),
            "unexpected resampling")
    for item in [events[0]["metadata"], events[8]["metadata"]]:
        require(item["atom_measure_validation"] == "not_adjudicated"
                and item["atom_estimator_validation"] == "blocked", "logged atom scope")
    for item in [doc, events[0]["metadata"], events[8]["metadata"]]:
        require(item["mi_coherence_verdict"] == item["default_sweep_status"]
                == item["status"] == verdict and item["status_scope"]
                == item["verdict_scope"] == SCOPE, "diagnostic status")
    for index, key in enumerate((*FIELDS, "mi_coherence_verdict_code")):
        event = events[index + 2]
        value = doc[key] if key in FIELDS else (2 if bad else 0)
        require(event["name"] == "exp0." + key and type(event["step"]) is int and event["step"] == index
                and type(event["value"]) is float and event["value"] == value
                and event["metadata"]["verdict_scope"] == SCOPE
                and event["metadata"]["mi_coherence_verdict"] == verdict, key)
    artifact = events[8]
    digest = hashlib.sha256(raw).hexdigest()
    require(artifact["name"] == "exp0_summary_json" and artifact["kind"] == "summary_json"
            and artifact["uri"] == summary.name and artifact["sha256"] == digest,
            "external summary identity")
    return events, digest, verdict


def altered_transcripts(work, summary, log, printed, events):
    def reject(expected, payload, output):
        altered.write_bytes(payload)
        require(altered.read_bytes() == payload, "test log write")
        try:
            validate_pair(summary, altered, output)
        except ValueError as exc:
            require(str(exc) == expected, f"wrong refusal for {expected}: {exc}")
        else:
            raise ValueError(f"accepted altered {expected}")

    original = log.read_bytes()
    altered = work / "altered.jsonl"
    change = b"MI/Coherence Verdict: GO\n" + printed
    reject("printed summary", original, change)
    reject("printed summary", original, printed.replace(b"Case Results: 12", b"Case Results: 13"))
    for index, key, wrong, reason in [
        (2, "step", False, "case_results"),
        (4, "value", True, "normalized_invariant_violations"),
        (-1, "message", "unreported", "execution status"),
    ]:
        rows = list(events)
        rows[index] = {**rows[index], key: wrong}
        payload = b"".join(json.dumps(row).encode() + b"\n" for row in rows)
        trial = parse(payload.splitlines()[index])[key]
        require(type(trial) is type(wrong) and trial == wrong, "test value")
        reject(reason, payload, printed)
    reject("duplicate JSON key", original.replace(b"{", b'{"type":null,', 1), printed)
    altered.unlink()
    require(log.read_bytes() == original, "test changed the real log")
    validate_pair(summary, log, printed)


def check_exits(work, exp):
    summary, log = work / "previous.json", work / "old.jsonl"
    summary.write_bytes(b"keep summary")
    log.write_bytes(b"keep log")
    alias = work / "alias"
    os.link(summary, alias)
    fifo = work / "fifo"
    os.mkfifo(fifo)
    cases = [
        ("../previous.json", log.name, b"parent traversal"),
        (r"folder\..\previous.json", log.name, b"parent traversal"),
        ("file://example.invalid/x", log.name, b"URI syntax"),
        ("x\u200by", log.name, b"control, format"),
        (summary.name, alias.name, b"distinct files"),
        (summary.name, summary.name, b"distinct files"),
        (fifo.name, log.name, b"regular file"),
        (summary.name, fifo.name, b"regular file"),
        (b"non-utf8-\xff", log.name, b"valid UTF-8"),
    ]
    for kind in ["summary", "manifest", "validation"]:
        cases.append((f"{log.name}.{kind}.json", log.name, b"distinct from all run-log sidecars"))
    for name in (b"--summary-json", b"--runlog"):
        run(work, exp, name, b"a", name, b"b", status=2, error=name + b" can only be given once")
    for first, second, reason in cases:
        run(work, exp, "--summary-json", first, "--runlog", second, status=2, error=reason)
    run(work, exp, "--seeds", "1", "--summary-json", summary.name, "--runlog", log.name,
        pipe=True, status=1, error=b"exp0: IO error: Broken pipe")
    require(set(work.iterdir()) == {summary, log, alias, fifo} and log.read_bytes() == b"keep log"
            and summary.read_bytes() == alias.read_bytes() == b"keep summary",
            "failed requests changed earlier output")
    return len(cases) + 3


def check_pair(work, exp, replay):
    summary, log = work / "α 100%.json", work / "diagnostic.jsonl"
    printed = run(work, exp, "--seeds", "1", "--summary-json", summary.name, "--runlog", log.name)
    events, digest, verdict = validate_pair(summary, log, printed)
    altered_transcripts(work, summary, log, printed, events)
    doc = parse(summary.read_bytes())
    lines = printed.decode('utf-8').splitlines()
    altered_rows(doc, lines)
    single, tested, bounds = compare_rows(doc, lines)
    print(f'{single} failures in 24 single-source comparisons, {bounds} failures in {tested} tested ratio pairs out of 12 cases')
    result = run(work, replay, "--validate", log.name)
    require(result.splitlines() == [b"valid=true", f"events={len(events)}".encode(),
                                    b"errors=0", b"warnings=0"], "replay validation")
    original, raw_log = summary.read_bytes(), log.read_bytes()
    for _ in range(2):
        run(work, replay, "--write-sidecars", log.name)
        result = run(work, replay, "--verify-sidecars", log.name)
        require(result.splitlines() == [b"valid=true", b"sidecars_checked=3", b"issues=0"],
                "replay verification")
    for flag in ["--summary-json", "--manifest-json"]:
        dest = work / (flag[2:] + ".export")
        run(work, replay, flag, log.name, dest.name)
        expected = work / (log.name + "." + flag[2:].replace("-", "."))
        require(dest.read_bytes() == expected.read_bytes(), flag)
        run(work, replay, flag, log.name, summary.name, status=2,
            error=b"refusing to replace a recorded artifact")
    require(original == summary.read_bytes() and raw_log == log.read_bytes(), "damaged output")

    # A companion file and the diagnostic are different objects. Validation of the log
    # and its companions cannot detect a change to the original external diagnostic.
    summary.write_bytes(original + b" ")
    require(run(work, replay, "--validate", log.name).startswith(b"valid=true\n"), "log scope")
    require(run(work, replay, "--verify-sidecars", log.name).startswith(b"valid=true\n"),
            "sidecar scope")
    try:
        validate_pair(summary, log, printed)
    except ValueError as error:
        require(str(error) == "external summary identity", "wrong byte-change rejection")
    else:
        raise ValueError("changed external file passed")
    summary.unlink()
    try:
        validate_pair(summary, log, printed)
    except FileNotFoundError as error:
        require(error.filename == str(summary), "wrong missing file")
    else:
        raise ValueError("absent external file passed")
    summary.write_bytes(original)
    validate_pair(summary, log, printed)

    # Reconstruct a legacy log whose original diagnostic uses a reserved name.
    legacy = work / "legacy.jsonl"
    conflict = work / (legacy.name + ".summary.json")
    conflict.write_bytes(original)
    for name in (conflict.name, "independent.json"):
        events[8]["uri"] = name
        legacy.write_text("".join(json.dumps(item) + "\n" for item in events), encoding="utf-8")
        require(run(work, replay, "--validate", legacy.name).startswith(b"valid=true\n"),
                "legacy fixture validity")
        snapshot = {p: p.read_bytes() for p in work.glob("legacy.*")}
        expected = (b"refusing to replace a recorded artifact" if name == conflict.name
                    else b"refusing to replace bytes matching a recorded artifact")
        run(work, replay, "--write-sidecars", legacy.name, status=2, error=expected)
        require(snapshot == {p: p.read_bytes() for p in work.glob("legacy.*")}, "legacy collision")

    events[8]["uri"] = "../invalid.json"
    legacy.write_text("".join(json.dumps(item) + "\n" for item in events), encoding="utf-8")
    reason = run(work, replay, "--validate", legacy.name, status=1)
    require(b"valid=false\n" in reason and b"parent traversal" in reason, "wrong validation error")
    print(f"{len(events)} events, diagnostic {verdict}, SHA-256 {digest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true", help="use both release binaries")
    args = parser.parse_args()
    require(os.name == "posix", "the closed pipe and named pipe controls require POSIX")
    exp = binary("pid-core", "exp0", "exp0.rs", args.release)
    replay = binary("pid-runlog", "pid-runlog-replay", "replay.rs", args.release)
    with tempfile.TemporaryDirectory() as parent:
        work = Path(parent).resolve() / "work"
        work.mkdir()
        count = check_exits(work, exp)
        require(count == 15, "incomplete refusal set")
        check_pair(work, exp, replay)
    print(f"{count} command failures, two safe exports, three companions and negative controls OK")


if __name__ == "__main__":
    main()
