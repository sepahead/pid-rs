#!/usr/bin/env python3
"""Read the four warm Criterion calls in the Galadriel guide. No new timing run."""

import argparse
from copy import deepcopy
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
import io
import json
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "audit/evidence/categorical-pid-latency-718447aa-explicit-20260830"
RECEIPT_SHA = "dad518ad87b6c6290d6bc6b6f5c0b797bcd8a9a7cabe98a8bb75f12434251e48"
ARCHIVE_SHA = "debd6e36e662dfe50e377bfdef588dc85019f389e5712035009666f112e1eb56"
# id, numbers of rows, sources, symbols, and occupied joint states, sampling mode
CASES = (
    ("imin2_n128_q4", 128, 2, 4, 31, "Linear"),
    ("sx2_averaged_n128_q4", 128, 2, 4, 31, "Linear"),
    ("sx3_averaged_n64_q2", 64, 3, 2, 15, "Linear"),
    ("sx4_averaged_n32_q2", 32, 4, 2, 17, "Flat"),
)
STDOUT = "pid-rs-categorical-pid-latency-718447aa-explicit-20260830.txt"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def decode(raw):
    def unique(pairs):
        require(len(dict(pairs)) == len(pairs), "duplicate timing field")
        return dict(pairs)

    def refuse(_):
        raise ValueError("nonfinite timing field")

    return json.loads(raw, object_pairs_hook=unique, parse_float=Decimal, parse_constant=refuse)


def integer(actual, expected, key):
    require(type(actual) is int and actual == expected, key)


def generator():
    # Separate translation of make_categorical_system, 718447aa. Restart at each fixture.
    value = 0xD1B54A32D192ED03
    mask = (1 << 64) - 1
    while True:
        value ^= (value << 13) & mask
        value ^= value >> 7
        value ^= (value << 17) & mask
        yield value


def occupied(n, width, alphabet):
    state = generator()
    cells = set()
    for _ in range(n):
        row = tuple(next(state) % alphabet for _ in range(width))
        target = (sum(row) + int(next(state) % 5 == 0)) % alphabet
        cells.add(row + (target,))
    return len(cells)


def extract(raw):
    # Check the byte identity before decompression. No member is installed.
    require(sha256(raw).hexdigest() == ARCHIVE_SHA, "timing archive")
    wanted = {STDOUT}
    for name, *_ in CASES:
        for part in ("benchmark", "estimates", "sample", "tukey"):
            wanted.add(f"target/criterion/categorical_pid_latency/{name}/placement-audit-explicit-20260830/{part}.json")
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as archive:
        members = [m for m in archive if m.isfile()]
        require(len(members) == len(wanted) == 17 and {m.name for m in members} == wanted,
                "timing members")
        files = {m.name: archive.extractfile(m).read() for m in members}
    log = files.pop(STDOUT)
    records = {tuple(p.split("/")[i] for i in (-3, -1)): decode(b) for p, b in files.items()}
    require(len(records) == 16, "timing JSON inventory")
    return log, records


def verify(data, log, records, source):
    receipt = decode(data)
    details = receipt["retained_evidence"]
    integer(details["exit_status"], 0, "timing status")
    integer(details["regular_files"], 17, "timing file count")
    integer(details["criterion_json_files"], 16, "criterion file count")
    require(details["archive_sha256"] == ARCHIVE_SHA and details["raw_stdout_member"] == STDOUT
            and sha256(log).hexdigest() == details["raw_stdout_sha256"], "timing identity")
    results = receipt["results"]
    require(type(results) is list and len(results) == 4, "timing calls")
    output = log.decode("utf-8").splitlines()
    intervals = []
    for result, (name, n, width, alphabet, support, mode) in zip(results, CASES, strict=True):
        bench = records[name, "benchmark.json"]
        require(result["id"] == bench["function_id"] == name and
                bench["full_id"] == f"categorical_pid_latency/{name}", "timing call identity")
        integer(result["rows"], n, "timing rows")
        integer(result["source_cardinality_parameter"], alphabet, "timing alphabet")
        require(occupied(n, width, alphabet) == support, "joint occupancy")
        if name.startswith("sx"):
            integer(result["observed_joint_states"], support, "timing support")
        sample = records[name, "sample.json"]
        require(sample["sampling_mode"] == mode and result["sampling_mode"] == mode.lower(),
                "timing mode")
        counts, times = sample["iters"], sample["times"]
        require(len(counts) == len(times) == 100 and all(
            type(x) is Decimal and x > 0 and x == int(x) for x in counts + times), "timing samples")
        integer(result["total_iterations"], int(sum(counts)), "timing iterations")
        # Each batch contributes one observation, even under the linear schedule.
        values = [Fraction(t) / Fraction(c) for t, c in zip(times, counts, strict=True)]
        fences = records[name, "tukey.json"]
        integer(result["outliers"], sum(x < fences[1] or x > fences[2] for x in values), "timing outliers")
        estimate = records[name, "estimates.json"]["mean"]
        require(round(sum(values) / 100) == round(estimate["point_estimate"]), "mean to nearest ns")
        ci = estimate["confidence_interval"]
        require(ci["confidence_level"] == Decimal("0.95"), "timing level")
        scale, places, unit, short = ((10**6, 4, "milliseconds", "ms") if width == 4
                                      else (1000, 3, "microseconds", "µs"))
        endpoints = [ci[k] for k in ("lower_bound", "upper_bound")]
        require(0 < endpoints[0] < estimate["point_estimate"] < endpoints[1], "timing order")
        low, high = (f"{x / scale:.{places}f}" for x in endpoints)
        actual = result["mean_ci95_seconds"]
        require(all(type(x) is Decimal for x in actual) and
                actual == [Decimal(x) * scale / 10**9 for x in (low, high)], "mean interval in seconds")
        # The console prints five significant digits. The receipt and guide
        # print three decimal places in microseconds, four in milliseconds.
        a, b = (f"{x / scale:.5g}" for x in endpoints)
        intervals.append(f"mean   [{a} {short} {b} {short}]")
        description = f"`n={n}`, cardinality parameter {alphabet}"
        if name.startswith("sx"):
            description += f", {support} joint states"
        method = (r"Williams-Beer $I_{\min}$ PID2 comparator" if name.startswith("imin")
                  else f"Categorical MGW SxPID{width} averaged")
        require(source.count(f"| {method} | {description} | {low}-{high} {unit} |") == 1,
                "guide timing row")
    require([s.split(" std. dev.")[0] for s in output if s.startswith("mean ")] == intervals,
            "timing stdout intervals")
    require(sha256(data).hexdigest() == RECEIPT_SHA, "timing receipt bytes")


def tests(data, log, records, source):
    def reject(expected, *args):
        try:
            verify(*args)
        except ValueError as exc:
            if str(exc) == expected:
                return
            raise
        raise RuntimeError(f"accepted error in {expected}")

    changes = (
        ('"exit_status": 0', '"exit_status": false', "timing status"),
        ('"exit_status": 0', '"exit_status": 1, "exit_status": 0', "duplicate timing field"),
        ('"regular_files": 17', '"regular_files": 17.0', "timing file count"),
        ('"criterion_json_files": 16', '"criterion_json_files": NaN', "nonfinite timing field"),
        ("imin2_n128_q4", "wrong", "timing call identity"),
        ("0.000062266, 0.000062650", "1, 2", "mean interval in seconds"),
        ("retained_local_smoke_evidence", "unrestricted", "timing receipt bytes"),
    )
    for before, after, reason in changes:
        altered = data.replace(before.encode(), after.encode(), 1)
        require(altered != data, "missing timing control")
        reject(reason, altered, log, records, source)
    for before, after in (("62.266", "62.392"), ("5.6064 milliseconds", "5.6064 microseconds"),
                          ("15 joint states", "17 joint states")):
        reject("guide timing row", data, log, records, source.replace(before, after))
    case = CASES[1][0]
    copy = deepcopy(records)
    copy[case, "sample.json"]["times"].pop()
    reject("timing samples", data, log, copy, source)
    copy = deepcopy(records)
    copy[case, "estimates.json"]["mean"]["point_estimate"] += 1
    reject("mean to nearest ns", data, log, copy, source)
    copy = deepcopy(records)
    copy[case, "estimates.json"]["mean"]["confidence_interval"]["lower_bound"] += 5
    reject("mean interval in seconds", data, log, copy, source)
    reject("timing identity", data, log + b"\n", records, source)
    print("Rejected 14 timing changes including a false exit status, wrong units and a shifted endpoint.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    data = BASE.with_suffix(".json").read_bytes()
    log, records = extract(BASE.with_suffix(".tar.gz").read_bytes())
    source = (ROOT / "PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md").read_text(encoding="utf-8")
    verify(data, log, records, source)
    print("Four archived warm-call means agree to the nearest ns. All eight displayed endpoints match.")
    if args.self_test:
        tests(data, log, records, source)


if __name__ == "__main__":
    main()
