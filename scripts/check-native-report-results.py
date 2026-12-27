#!/usr/bin/env python3
"""Check the registered interpreters before dispatch and the actual report files afterwards."""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import time

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "audit/formal/latex"
GATE = ROOT / "scripts/check-formal-pdf-set.sh"
PROFILE = ROOT / "audit/evidence/native-report-checks-v2.json"
NATIVE_PYTHON = "b502cb4c5b46b8d4192ec6bcb600ce8922f1afc396fcf646e8765c6eba74a0bf"
COUPLING_PYTHON = "6463bf4bc31d94a758f6bec34b28c89bcf5f56f73e7122dd7223cdffa93499fc"
# Directory, producer, publication revision, control roster, case count.
FAMILIES = {
    "bias": ("prefix-mgw-bias", "prefix-mgw-bias-pdf", 4, 7, 172),
    "derivative": ("mgw-derivative-notes", "mgw-derivative-notes-pdf", 5, 1, 95),
    "embodied_sensor": ("embodied-sensor-utility", "embodied-sensor-pdfs", 3, 1, 109),
}
# Installed PDF stem, number of native commands across two builds, input count.
REPORTS = {
    "bias_full": ("prefix-mgw-bias", 44, 170),
    "bias_summary": ("prefix-mgw-bias-summary", 38, 170),
    "derivative_gradient": ("finite-prefix-mgw-gradient", 40, 186),
    "derivative_cusp": ("support-change-mi-cusp", 36, 181),
    "embodied_sensor_full": ("embodied-sensor-utility", 68, 246),
    "embodied_sensor_overview": ("embodied-sensor-overview", 62, 231),
}
COUPLING = "source-coupling-compression"
BUILDER = ROOT / ("scripts/build-" + COUPLING + "-pdf.py")
SOURCE = ROOT / ("audit/research/" + COUPLING + "/EXPOSITION.md")


def require(ok, label):
    if not ok:
        raise ValueError(label)


def equal(got, expected, label):
    require(json.dumps(got, sort_keys=True, allow_nan=False) ==
            json.dumps(expected, sort_keys=True, allow_nan=False), label)


def fields(data, expected, label):
    require(type(data) is dict and data.keys() >= expected.keys(), label)
    for k, v in expected.items():
        equal(data[k], v, label + " " + k)


def read(path):
    require(path.is_file() and path.resolve() == path, "missing or indirect record " + path.name)
    return path.read_bytes()


def parse(raw):
    def pairs(items):
        data = dict(items)
        require(len(data) == len(items), "duplicate key")
        return data

    def finite(token):
        value = float(token)
        require(math.isfinite(value), "nonfinite")
        return value

    return json.loads(raw.decode("utf-8"), object_pairs_hook=pairs, parse_float=finite, parse_constant=finite)


def load(path):
    return parse(read(path))


def digest(path):
    with path.open("rb") as stream:
        result = sha256()
        while chunk := stream.read(1024 * 1024):
            result.update(chunk)
    return result.hexdigest()


def identity(path):
    return {"bytes": path.stat().st_size, "sha256": digest(path)}


def regular(path):
    require(path.resolve() == path and path.is_file(), "not a direct file " + path.name)
    return identity(path)


def utc(value):
    instant = datetime.fromisoformat(value)
    require(instant.utcoffset() == timedelta(0), "UTC")
    return instant


def profile():
    raw = read(PROFILE)
    require(sha256(raw).hexdigest() == "ba9182779f8cf75f39b192ebdb1cb860877d8864de3aa45f73f175bf3a3622ee",
            "reviewed report contract")
    data = parse(raw)
    require(data["production"].keys() == REPORTS.keys()
            and data["controls"].keys() == FAMILIES.keys() | {"source_coupling"}, "report keys")
    for group, (folder, _, _, version, size) in FAMILIES.items():
        roster = load(ASSETS / folder / f"controls/roster-v{version}.json")["cases"]
        names = [name for name, _ in data["controls"][group]]
        require(names == roster and len(names) == len(set(names)) == size, "registered cases " + group)
    for key, (_, count, _) in REPORTS.items():
        commands = data["production"][key]
        require(2 * len(commands) == count and len({c[0] for c in commands}) == len(commands), "commands " + key)
    rows = data["controls"]["source_coupling"]
    require(len(rows) == len({row[0] for row in rows}) == 86
            and sum(row[1] == "positive" for row in rows) == 6
            and sum(row[1] == "rejected" for row in rows) == 80, "source coupling cases")
    require(data["observations"].keys() == REPORTS.keys(), "observation roster")
    for key in REPORTS:
        group, kind = key.rsplit("_", 1)
        folder, _, revision, _, _ = FAMILIES[group]
        selection = load(ASSETS / folder / f"publication-inputs-v{revision}.json")
        equal(data["observations"][key], selection["outputs"][kind]["observation"], "reader reference")
    return data


def env(key):
    return os.environ["PID_RS_" + key.upper()]


def job_paths():
    paths = {}
    for family in FAMILIES:
        for mode in ("normal", "optimized"):
            key = family + "_control_" + mode
            paths[key] = Path(env(key + "_output"))
    for key in REPORTS:
        paths[key] = Path(env(key + "_work_dir"))
    for suffix in ("control_normal", "control_optimized", "work_dir"):
        key = "source_coupling_" + suffix
        paths[key] = Path(env(key))
    return paths


def selector(path, expected):
    require(path.is_absolute() and path.is_file() and os.access(path, os.X_OK)
            and digest(path) == expected, "interpreter identity")


def check_paths(paths, before):
    require(len(paths) == len(set(paths.values())) == 15, "fifteen distinct outputs")
    for path in paths.values():
        require(path.is_absolute() and path.resolve() == path and path.parent.is_dir(), "canonical output")
        if before:
            require(not os.path.lexists(path), "output already exists")
        else:
            require(path.is_dir(), "child produced no directory")


def registration(key, path, before):
    control = "_control_" in key
    group = key.split("_control_")[0] if control else key.rsplit("_", 1)[0]
    folder, producer, revision, version, count = FAMILIES[group]
    name = Path(env(key + "_registration"))
    raw = read(name)
    require(sha256(raw).hexdigest() == env(key + "_registration_sha256"), "registration bytes " + key)
    data = parse(raw)
    builder = ROOT / f"scripts/build-{producer}.py"
    manifest = ASSETS / folder / f"publication-inputs-v{revision}.json"
    expected = {"root": str(ROOT), "optimization": int(key.endswith("_optimized")),
                "builder_sha256": digest(builder), "output" if control else "work_dir": str(path)}
    if group != "bias":
        deadline = float(env(group + ("_control" if control else "_production") + "_monotonic_deadline"))
        require(math.isfinite(deadline) and (not before or deadline > time.monotonic()), "stage deadline")
        expected.update(stage_monotonic_deadline=deadline, python_sha256=NATIVE_PYTHON)
        require(digest(manifest) == env(group + "_manifest_sha256"), "manifest environment")
    if group != "bias" or not control:
        expected["manifest_sha256"] = digest(manifest)
    if control:
        expected.update(maximum_cases=count, python_sha256=NATIVE_PYTHON,
                        self_test_sha256=digest(ROOT / f"scripts/check-{producer}-self-test.py"),
                        roster_sha256=digest(ASSETS / folder / f"controls/roster-v{version}.json"))
    else:
        expected.update(kind=key.rsplit("_", 1)[1], maximum_commands=REPORTS[key][1], maximum_builds=2)
    fields(data, expected, "registration " + key)
    start, end = utc(data["registered_utc"]), utc(data["deadline_utc"])
    require(start < end and (not before or start <= datetime.now(timezone.utc) < end), "registration window")
    if not control:
        require(utc(data["stage_started_utc"]) <= start < end <= utc(data["stage_deadline_utc"]), "outer window")
    return data


def inert(key, result, roster):
    bias = key.startswith("bias_")
    if bias:
        fields(result, {"status": "all_registered_inert_controls_matched", "count": len(roster)}, "bias controls")
    else:
        fields(result, {"status": "finite-inert-controls-passed"}, "controls")
    cases = result["cases"]
    require(type(cases) is list and len(cases) == len(roster) > 0, "case count")
    for case, (name, reason) in zip(cases, roster, strict=True):
        fields(case, {"name": name, "expected_rejection": reason}, "case")
        if bias:
            fields(case, {"matched": True}, "case")
        outcome = case["observed"]
        if reason is None:
            require(outcome is None, "positive " + name)
        else:
            require(type(outcome) is str and reason and reason in outcome, "rejection " + name)


def check_return(data):
    fields(data, {"returncode": 0, "failure": None, "execution_error": None,
                  "remaining_live_group_processes": []}, "child")
    elapsed = data["elapsed_seconds"]
    require(type(elapsed) is float and 0 < elapsed <= data["limits"]["seconds"], "child duration")


def native_commands(attempt, commands, expected, selectors, start, end):
    home = attempt / "commands"
    require({p.name for p in home.iterdir()} == {f"{i:02d}-{row[0]}" for i, row in enumerate(expected)},
            "command directory inventory")
    for i, (record, (label, tool, *args)) in enumerate(zip(commands, expected, strict=True)):
        command = [selectors[tool], *(a.replace("@work", str(attempt)) for a in args)]
        settings = {"command": command, "cwd": str(attempt / "build")}
        fields(record, {**settings, "label": label}, "native command")
        check_return(record)
        folder = home / f"{i:02d}-{label}"
        enrolled = load(folder / "registered.json")
        fields(enrolled, {**settings, "preparation": False, "output": str(folder)}, "command registration")
        require(start <= utc(enrolled["registered_utc"]) <= utc(record["started_utc"]) <= end, "child time")
        equal(load(folder / "command.json"), record, "command copy")
        for stream in ("stdout", "stderr"):
            info = regular(folder / (stream + ".log"))
            fields(record, {"retained_" + stream + "_bytes": info["bytes"],
                            stream + "_sha256": info["sha256"]}, "native stream")
            if stream == "stdout" and label in ("lualatex-1", "lualatex-2", "pdffonts", "pdfinfo"):
                require(info["bytes"] > 0, "empty " + label)


def copied_sources(inputs, source, copy, expected):
    require(source != copy, "reader copy overlaps source")
    for folder in (source, copy):
        for name, info in expected.items():
            fields(inputs.get(str(folder / name)), info, "reader source entry")


def reader_profile():
    name = ASSETS / "prefix-mgw-bias/reader-source-v3.json"
    raw = read(name)
    require(sha256(raw).hexdigest() == profile()["reader"]["inventory_sha256"], "reader inventory")
    items = parse(raw)["files"]
    require(len(items) == 61, "reader inventory count")
    return items


def verified_observations(first, second, reference):
    equal(first, second, "reader results")
    equal(first, reference, "reader differs from registered observation")


def coupling_reader(admission, expected):
    equal(admission.get("pypdf"), expected["reader"], "coupling reader identity")


def production(key, path, result, reg, expected):
    stem, count, input_count = REPORTS[key]
    installed = regular(ROOT / "output/pdf" / (stem + ".pdf"))
    bias = key.startswith("bias_")
    if bias:
        fields(result, {"status": "two_fresh_exact_reviewed_pdfs_reproduced", "build_count": 2,
                        "pdf_sha256": installed["sha256"], "new_proofs": 0}, "bias production")
    else:
        fields(result, {"status": "two-exact-reference-builds-reproduced", "mode": "exact",
                        "new_formal_results": 0, "adoption": False,
                        "original_stage_monotonic_deadline": reg["stage_monotonic_deadline"]}, "production")
    fields(result, {"kind": key.rsplit("_", 1)[1]}, "production")
    builds, commands, inputs = result["builds"], result["commands"], result["inputs"]
    require(type(builds) is list and len(builds) == 2, "two builds")
    require(type(commands) is list and len(commands) == count == 2 * len(expected), "command count")
    require(type(inputs) is dict and len(inputs) == input_count, "input count")
    copied_sources(inputs, Path(reg["reader_directory"]), path / "reader/pypdf", reader_profile())
    start, end = utc(result["started_utc"]), utc(result["completed_utc"])
    require(utc(reg["registered_utc"]) <= start < end <= utc(reg["deadline_utc"]), "production window")
    seen = []
    for i, build in enumerate(builds, 1):
        attempt = path / ("build-" + str(i))
        fields(build, {"index": i}, "build")
        if bias:
            fields(build, {"status": "exact_reviewed_pdf_reproduced"}, "bias copy")
        fields(build if bias else build["pdf"], installed, "PDF copy")
        equal(regular(attempt / "build/report.pdf"), installed, "rebuilt PDF")
        native_commands(attempt, commands[(i-1)*len(expected):i*len(expected)], expected,
                        reg["tool_selectors"], start, end)
        seen.append(load(attempt / "build/PDF_STRUCTURE.json") if bias else build["observation"])
    verified_observations(*seen, profile()["observations"][key])
    for source, entry in inputs.items():
        fields(entry, regular(Path(source)), "recorded input")


def check_coupling_controls(path, mode, expected):
    result = load(path / "result.json")
    fields(result, {"accepted": True, "dispatch_only": False, "optimized": mode == "optimized",
                    "schema": "pid-rs-source-coupling-pdf-controls-v1",
                    "controller_sha256": digest(BUILDER), "gate_sha256": digest(GATE)}, "coupling controls")
    equal(result["cases"], [{"name": n, "kind": k, "detail": detail} for n, k, detail in expected],
          "complete coupling outcomes")


def check_coupling(path, deadline, expected):
    pinned = regular(ROOT / "output/pdf" / (COUPLING + ".pdf"))
    admission = load(path / "admission.json")
    fields(admission, {"script_sha256": digest(BUILDER), "committed_pdf": pinned, "deadline": deadline},
           "coupling admission")
    coupling_reader(admission, expected)
    fields(admission["python"], {"sha256": COUPLING_PYTHON}, "coupling interpreter")
    equal(admission["committed_semantics"], next(v[2] for v in expected["controls"]["source_coupling"]
                                                if v[0] == "real selected PDF semantics"), "coupling semantics")
    require(str(SOURCE.relative_to(ROOT)) in admission["inputs"], "coupling source missing")
    for name, info in admission["inputs"].items():
        equal(regular(ROOT / name), info, "coupling input")
    fields(load(path / "result.json"), {"accepted": True, "schema": "pid-rs-source-coupling-pdf-exact-v1",
                                       "pdf_bytes": pinned["bytes"], "pdf_sha256": pinned["sha256"],
                                       "repeated_builds": 2, "source_sha256": digest(SOURCE)}, "coupling report")
    for directory in (path, path / "first", path / "second"):
        if directory != path:
            equal(regular(directory / (COUPLING + ".pdf")), pinned, "coupling copy")
            equal(load(directory / "semantic-check.json"), admission["committed_semantics"], "coupling reader")
        commands = expected["source_coupling"]["versions" if directory == path else "build"]
        for label, tool, *args in commands:
            record = load(directory / (label + ".json"))
            executable = Path(record["argv"][0])
            require(executable.is_absolute() and executable.name == tool, "coupling selector")
            equal(identity(executable), admission["tools"][tool], "coupling tool")
            fields(record, {"terminal": True, "exit": 0, "failure": None, "deadline": deadline,
                            "cwd": str(directory), "argv": [str(executable),
                                *(t.replace("@work", str(directory)) for t in args)]}, "coupling command")
            a, b = record["started_monotonic"], record["finished_monotonic"]
            require(type(a) is float and type(b) is float and 0 < a < b <= deadline, "coupling time")
            streams = [regular(directory / (label + suffix)) for suffix in (".stdout", ".stderr")]
            equal(record["streams"], streams, "coupling streams")
            if label.startswith("tex-"):
                require(streams[0]["bytes"] > 0, "coupling TeX log")


def run(before):
    expected = profile()
    for family in FAMILIES:
        selector(Path(env(family + "_python")), NATIVE_PYTHON)
    selector(Path(env("source_coupling_python")), COUPLING_PYTHON)
    paths = job_paths()
    check_paths(paths, before)
    for key in ("source_coupling_control_deadline", "source_coupling_deadline"):
        deadline = float(env(key))
        require(math.isfinite(deadline) and (not before or deadline > time.monotonic()), key)
    for key, path in paths.items():
        if key.startswith("source_coupling_"):
            continue
        reg = registration(key, path, before)
        if before:
            continue
        result = load(path / "RESULT.json")
        require(utc(reg["registered_utc"]) <= utc(result["completed_utc"]) <= utc(reg["deadline_utc"]),
                "completion time")
        if key in REPORTS:
            production(key, path, result, reg, expected["production"][key])
        else:
            inert(key, result, expected["controls"][key.split("_control_")[0]])
    if before:
        print("Checked the four interpreter selectors, twelve registrations and fifteen unused output paths.")
        return
    for mode in ("normal", "optimized"):
        check_coupling_controls(paths["source_coupling_control_" + mode], mode,
                                expected["controls"]["source_coupling"])
    check_coupling(paths["source_coupling_work_dir"], float(env("source_coupling_deadline")), expected)
    print("Checked eight control results, fourteen rebuilt PDFs and 305 native commands.")


def self_test():
    from tempfile import TemporaryDirectory
    checked = set()

    def reject(test, reason, operation, *args):
        require(test not in checked, "duplicate control")
        try:
            operation(*args)
        except ValueError as exc:
            if str(exc) != reason:
                raise RuntimeError(test + " rejected for a different reason") from exc
        else:
            raise RuntimeError("incorrectly accepted " + test)
        checked.add(test)

    data = profile()
    reject("duplicate", "duplicate key", parse, b'{"ok":false,"ok":true}')
    reject("nonfinite", "nonfinite", parse, b'[1e9999]')
    reject("boolean", "fixture", equal, 0, False, "fixture")
    reject("float", "fixture", equal, {"n": [2.0]}, {"n": [2]}, "fixture")
    for group in FAMILIES:
        cases = data["controls"][group]
        bias = group == "bias"
        rows = [dict(name=name, expected_rejection=why, observed=why, matched=True) for name, why in cases]
        example = {"status": "all_registered_inert_controls_matched" if bias else "finite-inert-controls-passed",
                   "count": len(rows), "cases": rows}
        inert(group + "_control_normal", example, cases)

        def changed(label, reason, rows):
            reject(group + label, reason, inert, group + "_control_normal", {**example, "cases": rows}, cases)

        changed("empty", "case count", [])
        changed("duplicate", "case name", [rows[1], *rows[1:]])
        for i, row in enumerate(rows):
            if row["expected_rejection"]:
                bad = {**row, "observed": "unrelated"}
                changed("wrong reason", "rejection " + row["name"], [*rows[:i], bad, *rows[i+1:]])
                break
        if bias:
            changed("matched bit", "case matched", [{**rows[0], "matched": 1}, *rows[1:]])
    fixture = dict(returncode=0, failure=None, execution_error=None, remaining_live_group_processes=[],
                   elapsed_seconds=0.25, limits={"seconds": 300})
    check_return(fixture)
    for key, value in (("returncode", False), ("failure", "timeout"), ("execution_error", "missing"),
                       ("remaining_live_group_processes", [123])):
        reject(key, "child " + key, check_return, {**fixture, key: value})
    reject("duration", "child duration", check_return, {**fixture, "elapsed_seconds": 0.0})
    with TemporaryDirectory() as temp:
        root = Path(temp).resolve()
        paths = {i: root / str(i) for i in range(15)}
        check_paths(paths, True)
        reject("exit alone", "child produced no directory", check_paths, paths, False)
        reject("collision", "fifteen distinct outputs", check_paths, {**paths, 2: paths[1]}, True)
        paths[0].mkdir()
        reject("stale", "output already exists", check_paths, paths, True)
        script = root / "no-op"
        script.write_text("#!/bin/sh\nexit 0\n")
        script.chmod(0o700)
        reject("no-op", "interpreter identity", selector, script, NATIVE_PYTHON)
        reject("missing", "missing or indirect record RESULT.json", load, root / "RESULT.json")
    require(len(checked) == 24, "earlier coverage")
    for key, ref in data["observations"].items():
        verified_observations(ref, ref, ref)
        bad = {**ref, "pages": True}
        reject("two stale " + key, "reader differs from registered observation",
               verified_observations, bad, bad, ref)
        reject("one stale " + key, "reader results", verified_observations, ref, bad, ref)
    coupling_reader({"pypdf": data["reader"]}, data)
    for label, obj in (("absent", {}), ("old", {"pypdf": {"version": "6.16.1"}}),
                       ("float count", {"pypdf": {**data["reader"], "files": 60.0}})):
        reject(label + " reader", "coupling reader identity", coupling_reader, obj, data)
    require(len(checked) == 39, "observation coverage")
    source, copy = Path("source"), Path("copy")
    items = reader_profile()
    sample = {str(base / name): info for base in (source, copy) for name, info in items.items()}
    copied_sources(sample, source, copy, items)
    reject("alias", "reader copy overlaps source", copied_sources, sample, source, source, items)
    for folder in (source, copy):
        absent = str(folder / "py.typed")
        extra = {**sample, str(folder / "other"): sample[absent]}
        del extra[absent]
        reject(str(folder) + " missing", "reader source entry", copied_sources,
               extra, source, copy, items)
        bad = {**sample, absent: {**sample[absent], "bytes": False}}
        reject(str(folder) + " type", "reader source entry bytes", copied_sources, bad, source, copy, items)
    require(len(checked) == 44, "coverage")
    print("Checked the native result reader against 44 alterations. No native build ran.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("before", "after", "self-test"))
    phase = parser.parse_args().phase
    if phase == "self-test":
        self_test()
    else:
        run(phase == "before")
