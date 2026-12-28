"""Time complete offline calls on retained recordings. Recheck all 392 first in a separate pass."""

from __future__ import annotations

import argparse
from collections import Counter
from itertools import permutations
import json
from pathlib import Path
import platform
from statistics import median
import sys
import tempfile
import time
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from runs import digest, need, packet, setup

PROGRAM = {
    "export_rows.py": "5da21a85c83efc4c61e9d60562d70ee5a19ff6425dd668d404a4004f47ed2e1c",
    "test_export.py": "584dbc48460422d4a6a883a6c2af6ff1202730487413ea5157fa7dbc5bc54774",
}
VERSIONS = ("3.10.0", "3.11.0")
JOBS = ("verify", "export", "check")
ORDER = tuple(permutations(JOBS))
CLOCK = time.perf_counter_ns


def original(app):
    base = app.resolve(strict=True)
    setup(base, packet()["sources"])
    import export_rows
    import test_export

    for mod in (export_rows, test_export):
        path = Path(mod.__file__).resolve(strict=True)
        need(path == base / "integrations/ncp2-routes" / path.name and
             digest(path) == PROGRAM[path.name], "unreviewed reader")
    return export_rows, test_export


def saved():
    src = HERE / "observations.json"
    need(digest(src) == "311e6cbcb83478faee1050baa56e8e155e71eb3472faa762d136836af02cb0ce", "observations")
    return json.loads(src.read_bytes())


def observe(reader, tests, expected, version, rec):
    data, meta = reader.table(rec)
    tick = expected["ticks"]
    plan = json.loads((rec / "plan.json").read_bytes())
    currents = [i for k in plan["kernels"] for p in k["populations"] for i in p["currents_pa"]]
    need(currents == expected["currents_pa"] and meta["ticks"] == len(tick) and meta["nest"] == version,
         "different input or runtime")
    # Second calculation from events, not the journal.
    n, k, clips = tests.check_rows(unittest.TestCase(), rec, data, meta)
    need((n, k) == (5*len(tick), 10*len(tick)), "partial export")
    rows = list(map(json.loads, data.splitlines()))
    inputs = 0
    for i, target in enumerate(tick):
        east, _, _, west, lift = rows[5*i:5*i+5]
        need((east["world"], east["part"], west["world"], west["part"], lift["part"]) ==
             ("east", "wrist", "west", "elbow", "lift"), "destination")
        z, x, y = [part["spikes"] for part in east["inputs"]]
        w = west["inputs"][0]["spikes"]
        need(w == lift["inputs"][0]["spikes"] == y, "west")
        q = target[6]
        need([x, y, z, min(50, x+10*z), y, w, q] == target and
             (q-50)/10 == east["requested_mps2"] == east["applied_mps2"], "command")
        inputs += len(east["inputs"])
    need(inputs == 3*len(tick), "incomplete east count")
    return meta, data, clips


def check_all(app, recordings):
    reader, tests = original(app)
    records = saved()
    need(len(records) == 392 and set(records) == {p.name for p in recordings.iterdir()}, "source roster")
    sums, sessions = Counter(), set()
    for name, row in records.items():
        version, _ = name.split("-", 1)
        meta, data, clips = observe(reader, tests, row, version, recordings / name)
        need(meta["run"] not in sessions and version in VERSIONS, "reused or unexpected run")
        sessions.add(meta["run"])
        print(name, meta["run"], meta["recording_sha256"], meta["sha256"], len(data), file=sys.stderr)
        sums.update({"tables": 1, "rows": meta["rows"], "contributions": meta["contributions"],
                     "clips": clips, "ticks": meta["ticks"]})
    need(sums["ticks"] == 1652 and sums["rows"] == 8260 and sums["contributions"] == 16520, "coverage")
    return dict(sums)


def measure(app, recordings):
    need(platform.python_implementation() == "CPython" and platform.python_version() == "3.11.15"
         and sys.flags.optimize == 0, "timing runtime")
    reader, tests = original(app)
    records = saved()
    entries = []
    started = CLOCK()
    for v, version in enumerate(VERSIONS):
        for idx in range(10):
            name = f"{version}-{idx:02}"
            rec = recordings / name
            meta, data, _ = observe(reader, tests, records[name], version, rec)
            need(meta["ticks"] == 64, "timing input")
            with tempfile.TemporaryDirectory() as work:
                target = Path(work) / "base"
                target.write_bytes(data)
                # The independently checked bytes are the reference for every saved table.
                baseline = reader.routes.verify(rec)
                need(baseline["run"] == meta["run"] and baseline["routed_counts"] == 640, "baseline")
                times = []
                for rep in range(-1 if idx == 0 else 0, 5):
                    output = Path(work) / str(rep)
                    elapsed = {}
                    order = JOBS if rep < 0 else ORDER[(v+idx+rep) % len(ORDER)]
                    for method in order:
                        before = CLOCK()
                        if method == "verify":
                            result = reader.routes.verify(rec)
                        else:
                            result = reader.process(method, rec, target if method == "check" else output)
                        elapsed[method] = CLOCK()-before
                        need(result == (baseline if method == "verify" else meta), "changed value")
                    need(output.read_bytes() == data == target.read_bytes(), "wrong table")
                    if rep >= 0:
                        times.append({"order": list(order), "ns": elapsed})
                entries.append({"key": name, "table_bytes": len(data), "recording": meta["recording_sha256"],
                                "table_sha256": meta["sha256"], "repetitions": times})
            need(CLOCK()-started <= 7200*10**9, "time budget")
    return {"machine": platform.machine(), "system": platform.system(), "release": platform.release(),
            "python": platform.python_version(), "reader": PROGRAM, "schedules": entries,
            "summary": summarize(entries)}


def summarize(entries):
    need(len(entries) == 20, "schedules")
    groups = {}
    for j, version in enumerate(VERSIONS):
        times = {m: [] for m in JOBS}
        for idx, row in enumerate(entries[j*10:j*10+10]):
            need(row["key"] == f"{version}-{idx:02}" and len(row["repetitions"]) == 5, "schedule")
            need(type(row["table_bytes"]) is int and 0 < row["table_bytes"] <= 16*1024**2, "size")
            for k, record in enumerate(row["repetitions"]):
                need(tuple(record["order"]) == ORDER[(j+idx+k) % len(ORDER)] and
                     set(record["ns"]) == set(JOBS), "order")
                for job, t in record["ns"].items():
                    need(type(t) is int and t > 0, "time")
                    times[job].append(t)
        for job, values in times.items():
            need(len(values) == 50, "partial repetitions")
            groups[version+"-"+job] = {"min_ns": min(values), "max_ns": max(values),
                                       "total_ns": sum(values), "mean_ns": sum(values)/50,
                                       "median_ns": median(values)}
    return groups


def review(path):
    report = json.loads(path.read_bytes())
    rows = report["schedules"]
    need(report["reader"] == PROGRAM and summarize(rows) == report["summary"], "time summary")
    for field in ("recording", "table_sha256"):
        ids = {row[field] for row in rows}
        need(len(ids) == 20 and all(len(i) == 64 and bytes.fromhex(i).hex() == i for i in ids), "identity")
    for key in ("time", "schedule", "order"):
        bad = json.loads(json.dumps(rows))
        if key == "time":
            bad[0]["repetitions"][1]["ns"]["check"] = True
        if key == "schedule":
            bad[-1]["repetitions"].pop()
        if key == "order":
            bad[3]["repetitions"][4]["order"].reverse()
        try:
            summarize(bad)
        except ValueError as exc:
            need(str(exc) == key, "wrong rejection")
        else:
            raise ValueError("missed " + key)
    return report["summary"]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    modes = p.add_subparsers(dest="mode", required=True)
    for command in ("measure", "all"):
        sub = modes.add_parser(command)
        sub.add_argument("app", type=Path)
        sub.add_argument("recordings", type=Path)
    modes.add_parser("read").add_argument("report", type=Path)
    a = p.parse_args()
    if a.mode == "read":
        out = review(a.report)
    else:
        out = (measure if a.mode == "measure" else check_all)(a.app, a.recordings)
    print(json.dumps(out, sort_keys=True, indent=2))
