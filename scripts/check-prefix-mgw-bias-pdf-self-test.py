#!/usr/bin/env python3
"""Finite inert controls for the bias PDF builder's new source/data boundaries.

No PDF producer, PDF parser, pypdf import, Lean, package installer or external child is run.
The unchanged runtime's child-supervision controls are separate historical evidence.
"""
from __future__ import annotations

import argparse
from contextlib import redirect_stderr, redirect_stdout
import copy
import datetime as dt
import hashlib
import io
import json
import logging
import os
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace
import warnings

BUILDER = "scripts/build-prefix-mgw-bias-pdf.py"
BUILDER_SHA256 = "f285bc22458c32ebec8a4e96cb9e9d35a41db5db567e8e7fb2c3d00ac18e427b"
ASSETS = "audit/formal/latex/prefix-mgw-bias/"
CASE_ROSTER = ASSETS + "controls/roster-v7.json"
CASE_ROSTER_SHA256 = "52191f70379bb30814a32ec8151d9db73a1cdba0a501a049fc2502381c85879b"
PREDECESSOR_READER_MANIFEST = ASSETS + "reader-source-v1.json"
PREDECESSOR_READER_MANIFEST_SHA256 = "a336da17771c47c3ad1c47169abae8da0bae630427368de19fa1a51974b413db"
PREDECESSOR_NATIVE_PROFILE = ASSETS + "native-tools-v1.json"
PREDECESSOR_NATIVE_PROFILE_SHA256 = "915e84b9c4b08d5e880b4e28b7d5ff8bc49750bcf6649d2f916de8aa34a60d09"


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write(path, value):
    with path.open("x") as stream:
        json.dump(value, stream, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).absolute().parents[1])
    parser.add_argument("--registration", type=Path, required=True)
    parser.add_argument("--registration-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    require(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode
            and sys.flags.optimize in (0, 1), "controls require -I -S -B, optionally -O")
    root = args.root.absolute()
    require(root == root.resolve(strict=True), "control root is not canonical")
    source = (root / BUILDER).read_bytes()
    require(sha(source) == BUILDER_SHA256, "builder source changed")
    b = ModuleType("bias_pdf_builder_under_control")
    b.__file__ = str(root / BUILDER)
    exec(compile(source, b.__file__, "exec", dont_inherit=True,
                 optimize=sys.flags.optimize), b.__dict__)
    runtime = b.load_runtime(root)
    actual_builder_now = b.now
    reg_raw = b.read_direct(args.registration.absolute())
    require(sha(reg_raw) == args.registration_sha256, "control registration changed")
    reg = runtime.strict_json(reg_raw)
    actual_now = dt.datetime.now(dt.timezone.utc)
    required = {"schema", "status", "registered_utc", "deadline_utc", "optimization",
                "root", "output", "builder_sha256", "self_test_sha256",
                "roster_sha256", "maximum_cases", "python_sha256",
                "reader_directory"}
    require(type(reg) is dict and set(reg) == required
            and reg["schema"] == "pid-rs/prefix-mgw-bias-pdf-controls-v2"
            and reg["status"] == "reviewed_source_ready_for_inert_controls",
            "control registration fields/status differ")
    start, deadline = b.date(reg["registered_utc"]), b.date(reg["deadline_utc"])
    require(start <= actual_now < deadline and (deadline - start).total_seconds() <= 1200,
            "control registration deadline differs")
    require(type(reg["reader_directory"]) is str,
            "control registration reader directory differs")
    reader_source = b.direct_directory(Path(reg["reader_directory"]))
    require(type(reg["optimization"]) is int and reg["optimization"] == sys.flags.optimize
            and reg["root"] == str(root) and reg["output"] == str(args.output.absolute())
            and reg["builder_sha256"] == BUILDER_SHA256
            and reg["self_test_sha256"] == sha(b.read_direct(Path(__file__).absolute()))
            and reg["python_sha256"] == sha(b.read_direct(Path(sys.executable).resolve(strict=True)))
            and reg["roster_sha256"] == CASE_ROSTER_SHA256
            and reg["reader_directory"] == str(reader_source),
            "control registration source/command binding differs")
    roster_raw = b.read_direct(root / CASE_ROSTER)
    require(sha(roster_raw) == CASE_ROSTER_SHA256, "control roster changed")
    roster = runtime.strict_json(roster_raw)["cases"]
    require(type(reg["maximum_cases"]) is int and reg["maximum_cases"] == len(roster),
            "control case budget differs")
    out = args.output.absolute()
    b.direct_directory(out.parent)
    require(not out.exists() and not out.is_symlink(), "control output exists")
    out.mkdir(mode=0o700)
    result = {"status": "failed", "cases": [], "external_child_starts": 0,
              "reader_imports": 0, "pdf_parses": 0, "pdf_productions": 0,
              "proof_executions": 0,
              "scope": "Finite inert source/data and reader-admission controls only."}
    cases = []

    def add(name, function, rejection=None):
        cases.append((name, function, rejection))

    try:
        manifest_raw = b.read_direct(root / b.MANIFEST)
        require(sha(manifest_raw) == b.MANIFEST_SHA256, "control publication manifest changed")
        manifest = runtime.strict_json(manifest_raw)
        inputs = {}
        for path, entry in manifest["files"].items():
            data = b.read_direct(root / path)
            b.check_entry(data, entry, path)
            inputs[path] = data
        profile = runtime.strict_json(inputs[b.NATIVE_PROFILE])
        b.admit_native_profile(profile)
        reader_manifest_raw = inputs[b.READER_MANIFEST]
        reader_manifest = b.admit_reader_source_profile(
            profile, reader_manifest_raw, runtime)
        reader_snapshot = runtime.Snapshot()
        reader_bytes = b.capture_reader_source(
            reader_source, reader_manifest, reader_snapshot)
        reader_snapshot.verify()
        predecessor_reader_raw = b.read_direct(root / PREDECESSOR_READER_MANIFEST)
        require(sha(predecessor_reader_raw) == PREDECESSOR_READER_MANIFEST_SHA256,
                "predecessor reader manifest changed")
        predecessor_reader = runtime.strict_json(predecessor_reader_raw)
        v2_path = root / (ASSETS + "reader-source-v2.json")
        v2_raw = b.read_direct(v2_path)
        require(sha(v2_raw) == "5a0474ea26892b04b6ff1c931096ee115bdfdf68adc5945644a849bea064a378",
                "6.16.1 reader manifest changed")
        v2 = runtime.strict_json(v2_raw)
        v2_names = set(v2["files"])
        additions = {"_codecs/_predictors.py", "_configuration.py",
                     "generic/_color.py", "generic/_font.py"}
        require(v2["version"] == "6.16.1" and len(v2_names) == 58
                and set(reader_manifest["files"]) - v2_names == additions
                and v2_names - set(reader_manifest["files"]) == {"_font.py"}
                and predecessor_reader["version"] == "6.15.0"
                and set(predecessor_reader["files"]) == v2_names
                and predecessor_reader["files"]["_version.py"] != v2["files"]["_version.py"]
                and predecessor_reader["files"]["_version.py"]
                != reader_manifest["files"]["_version.py"],
                "predecessor reader identity differs")
        predecessor_profile_raw = b.read_direct(root / PREDECESSOR_NATIVE_PROFILE)
        require(sha(predecessor_profile_raw) == PREDECESSOR_NATIVE_PROFILE_SHA256,
                "predecessor native profile changed")
        predecessor_profile = runtime.strict_json(predecessor_profile_raw)
        nav = runtime.strict_json(inputs[ASSETS + "navigation-v4.json"])
        bbox = inputs[ASSETS + "controls/full-v4.words.xhtml.txt"]
        layout = inputs[ASSETS + "controls/full-v4.layout.txt"].decode().split("\f")
        if layout and not layout[-1].strip():
            layout.pop()
        # Retained pypdf outline and text were read separately from Poppler.
        # The production build must still parse its own PDF with both readers.
        actual = runtime.strict_json(inputs[ASSETS + "controls/full-reader-v5.json"])
        require(actual["pdf_sha256"] == nav["pdf_sha256"] == manifest["outputs"]["full"]["sha256"]
                and actual["reader"] == "pypdf 7.4.2", "reader input identity differs")
        pages = actual["pages"]
        b.retained_text(pages, manifest["outputs"]["full"])
        rows = [{"title": item["title"], "level": item["level"],
                 "destination_name": item["name"], "destination_page": item["page"],
                 "destination_x": item["x"], "destination_y_from_top": item["top"]}
                for item in actual["outline"]]
        def baseline():
            require(b.check_navigation(rows, nav, bbox, pages, layout) == 8,
                    "incomplete navigation and identifier comparison")
        add("bytes-positive", lambda: b.check_entry(b"abc", {"bytes": 3, "sha256": sha(b"abc")}, "fixture"))
        add("bytes-content-negative", lambda: b.check_entry(b"abd", {"bytes": 3, "sha256": sha(b"abc")}, "fixture"), "pinned bytes changed")
        add("bytes-size-negative", lambda: b.check_entry(b"abc", {"bytes": 4, "sha256": sha(b"abc")}, "fixture"), "pinned bytes changed")
        add("bytes-bool-size-negative", lambda: b.check_entry(b"x", {"bytes": True, "sha256": sha(b"x")}, "fixture"), "pinned bytes changed")
        add("blocked-full-reference-rejected",
            lambda: b.check_entry(inputs[ASSETS + "controls/blocked-full-04.pdf"],
                                  manifest["outputs"]["full"], "navigation-blocked reference"),
            "pinned bytes changed")
        add("relative-path-positive", lambda: b.relative_path("audit/formal/latex/a.tex"))
        for index, value in enumerate(("", "/absolute", "../outside", "a/../b", "a//b", "a\\b", "a/./b")):
            add("relative-path-negative-" + str(index), lambda value=value: b.relative_path(value), "source path")
        for kind in ("full", "summary"):
            raw = inputs[ASSETS + kind + ".pandoc.expected.tex"]
            expected = inputs[ASSETS + kind + ".expected.tex"]
            add("derived-tex-positive-" + kind,
                lambda raw=raw, expected=expected, kind=kind:
                require(b.derive_tex(raw, kind) == expected, "derived TeX did not match fixture"))
        full = inputs[ASSETS + "full.pandoc.expected.tex"]
        summary = inputs[ASSETS + "summary.pandoc.expected.tex"]
        spacing = rb"\setlength{\parskip}{0.48em plus 0.10em minus 0.06em}"
        require(summary.count(spacing) == 1, "summary spacing control anchor changed")
        add("derived-tex-summary-spacing-missing",
            lambda: b.derive_tex(summary.replace(spacing, b""), "summary"),
            "summary paragraph-spacing boundary changed")
        add("derived-tex-summary-spacing-duplicate",
            lambda: b.derive_tex(summary + b"\n" + spacing, "summary"),
            "summary paragraph-spacing boundary changed")
        add("derived-tex-float-boundary", lambda: b.derive_tex(full.replace(b"microtype,ragged2e", b"microtype,ragged3e"), "full"), "float package boundary")
        for index, marker in enumerate((b"Consequently, at the chosen", b"The accepted mean bridge proves", b"A zero fiber contains only")):
            add("derived-tex-introducer-" + str(index),
                lambda marker=marker: b.derive_tex(full.replace(marker, b"changed-boundary", 1), "full"),
                "page-flow introducer")
        add("derived-tex-figure-count", lambda: b.derive_tex(full + b"\n\\begin{figure}", "full"), "figure inventory")
        add("derived-tex-package-order", lambda: b.derive_tex(full.replace(b"hyperref,xurl,bookmark", b"hyperref,xurl"), "full"), "package-order boundary")
        tokens = (r"actual\_finite\_bias", r"fiber\_inverse\_moment", r"support\_moment\_bounds",
                  r"projected\_support\_bias", r"mass\_floor\_bias", "Classical.choice", "Quot.sound", "propext")
        for index, token in enumerate(tokens):
            add("derived-tex-identifier-" + str(index),
                lambda token=token: b.derive_tex(full + ("\n\\texttt{" + token + "}").encode(), "full"),
                "protected identifier occurrence")
        for index, name in enumerate(sorted(path for path in manifest["canonical"] if path.endswith(".svg"))):
            raw = inputs[manifest["canonical"][name]]
            expected = inputs[ASSETS + "render-svg/" + Path(name).name]
            add("derived-svg-positive-" + str(index),
                lambda raw=raw, expected=expected: require(b.derive_svg(raw) == expected, "SVG derivative differs"))
        add("derived-svg-nested-text", lambda: b.derive_svg(b'<svg xmlns="http://www.w3.org/2000/svg"><text><tspan>x</tspan></text></svg>'), "simple original SVG text")
        add("navigation-positive", baseline)
        for index in range(30):
            changed = copy.deepcopy(rows)
            changed[index]["destination_page"] = changed[index]["destination_page"] % 14 + 1
            add("navigation-page-" + str(index).zfill(2),
                lambda changed=changed: b.check_navigation(changed, nav, bbox, pages, layout),
                "heading identity/page changed")
            changed = copy.deepcopy(rows)
            changed[index]["destination_y_from_top"] += 24
            add("navigation-coordinate-" + str(index).zfill(2),
                lambda changed=changed: b.check_navigation(changed, nav, bbox, pages, layout),
                "heading destination coordinate changed")
        changed = copy.deepcopy(rows)
        changed[1]["destination_name"] = changed[0]["destination_name"]
        add("navigation-duplicate", lambda: b.check_navigation(changed, nav, bbox, pages, layout), "heading destinations are not distinct")
        add("navigation-missing", lambda: b.check_navigation(rows[:-1], nav, bbox, pages, layout), "outline count changed")
        nonfinite = copy.deepcopy(rows)
        nonfinite[0]["destination_x"] = float("nan")
        add("navigation-nonfinite", lambda: b.check_navigation(nonfinite, nav, bbox, pages, layout), "heading destination coordinate changed")
        bad_bbox = bbox.replace(b'xMin="70.866000"', b'xMin="72.866000"')
        add("navigation-visible-coordinate", lambda: b.check_navigation(rows, nav, bad_bbox, pages, layout), "visible heading coordinate changed")
        for index, identifier in enumerate(nav["identifiers"]):
            split = [page.replace(identifier["token"], "BROKEN_IDENTIFIER") for page in pages]
            add("identifier-pypdf-" + str(index),
                lambda split=split: b.check_navigation(rows, nav, bbox, split, layout),
                "protected identifier is split, missing or duplicated")
            split = [page.replace(identifier["token"], "BROKEN_IDENTIFIER") for page in layout]
            add("identifier-poppler-" + str(index),
                lambda split=split: b.check_navigation(rows, nav, bbox, pages, split),
                "protected identifier is split, missing or duplicated")
        fixed_now = dt.datetime(2026, 9, 8, 12, tzinfo=dt.timezone.utc)
        b.now = lambda: fixed_now
        command = SimpleNamespace(kind="full", root=Path("/reviewed"), work_dir=Path("/fresh"), output=None)
        valid = {
            "schema": "pid-rs/prefix-mgw-bias-pdf-execution-v1",
            "status": "reviewed_source_ready_for_exact_production", "kind": "full",
            "root": "/reviewed", "work_dir": "/fresh", "output": None,
            "optimization": sys.flags.optimize, "registered_utc": "2026-09-08T11:59:00+00:00",
            "deadline_utc": "2026-09-08T12:30:00+00:00",
            "stage_started_utc": "2026-09-08T11:59:00+00:00",
            "stage_deadline_utc": "2026-09-08T13:20:00+00:00",
            "maximum_builds": 2, "maximum_commands": 44,
            "manifest_sha256": "manifest", "builder_sha256": "builder",
            "tool_selectors": {name: "/admitted/" + name for name in b.TOOLS},
            "reader_directory": "/reader",
        }
        check_reg = lambda value: b.admit_registration(value, command, profile, "manifest", "builder")
        add("registration-positive", lambda: check_reg(valid))
        for case_index, (key, value, reason) in enumerate((
            ("kind", "summary", "command binding"), ("status", "pending", "not admitted"),
            ("maximum_builds", 1, "production budget"), ("maximum_commands", 43, "production budget"),
            ("maximum_builds", True, "production budget"), ("builder_sha256", "other", "source digest"),
            ("manifest_sha256", "other", "source digest"), ("root", "/other", "command binding"),
            ("deadline_utc", "2026-09-08T11:59:30+00:00", "chronology or deadline"),
            ("stage_deadline_utc", "2026-09-08T14:00:00+00:00", "duration exceeds"),
            ("registered_utc", "2026-09-08T12:01:00+00:00", "chronology or deadline"),
            ("optimization", 1 - sys.flags.optimize, "optimization differs"),
        )):
            changed_reg = copy.deepcopy(valid)
            changed_reg[key] = value
            add("registration-negative-" + str(case_index).zfill(2) + "-" + key,
                lambda changed_reg=changed_reg: check_reg(changed_reg), reason)

        def cross(kind):
            old = sys.argv
            stderr, stdout = io.StringIO(), io.StringIO()
            try:
                sys.argv = ["builder", "--kind", kind, "--cross-toolchain"]
                with redirect_stderr(stderr), redirect_stdout(stdout):
                    code = b.main()
                require(code == 2 and stdout.getvalue() == ""
                        and stderr.getvalue() == "Bias publication: no reviewed cross-toolchain relation; status 2 refusal.\n",
                        "cross refusal differs")
            finally:
                sys.argv = old

        add("cross-refusal-full", lambda: cross("full"))
        add("cross-refusal-summary", lambda: cross("summary"))

        def reader_warning():
            with b.reader_diagnostics():
                warnings.warn("inert reader warning")

        def reader_log():
            with b.reader_diagnostics():
                logging.getLogger("pypdf").warning("inert reader warning")

        add("reader-warning", reader_warning, "reader emitted a diagnostic")
        add("reader-logging", reader_log, "reader emitted a diagnostic")
        def final_result_case(expire):
            case = out / ("final-result-expiry" if expire else "final-result-positive")
            case.mkdir()
            target = case / "RESULT.json"
            clock = [fixed_now]
            limit = fixed_now + dt.timedelta(seconds=1)
            original_record, original_now = b.record, b.now
            events = []

            def writer(path, value):
                original_record(path, value)
                events.append({"name": path.name, "raw": b.read_direct(path)})
                if expire and path == target:
                    clock[0] = limit

            b.record, b.now = writer, lambda: clock[0]
            try:
                try:
                    b.record_final_result(target,
                                          {"status": "inert_successful_precursor", "new_proofs": 0},
                                          limit)
                except RuntimeError as error:
                    require(expire and str(error) ==
                            "final result persistence exceeded its registered deadline",
                            "final writer rejected for an unrelated reason")
                    preserved = case / "RESULT.before-late-finalization.json"
                    require([event["name"] for event in events] ==
                            ["RESULT.json", "RESULT.failed-finalization.json"]
                            and b.read_direct(preserved) == events[0]["raw"],
                            "final writer did not preserve its successful precursor")
                    failed = runtime.strict_json(b.read_direct(target))
                    require(failed["status"] == "failed"
                            and failed["deadline_exhausted_during_finalization"] is True
                            and failed["result_write_completed_utc"] == limit.isoformat()
                            and failed["before_late_finalization_sha256"] == sha(events[0]["raw"])
                            and b.read_direct(target) == events[1]["raw"],
                            "final writer did not retain the targeted late disposition")
                    original_record(case / "OBSERVATION.json", {
                        "scope": "inert final writer only; no production precursor",
                        "first_result_sha256": sha(events[0]["raw"]),
                        "failed_result_sha256": sha(events[1]["raw"]),
                        "clock_after_first_write": clock[0].isoformat(),
                        "deadline_utc": limit.isoformat(), "targeted_rejection": str(error),
                    })
                    raise
                require(not expire and [event["name"] for event in events] == ["RESULT.json"]
                        and runtime.strict_json(b.read_direct(target))["status"] ==
                        "inert_successful_precursor"
                        and not (case / "RESULT.before-late-finalization.json").exists(),
                        "final writer positive control differs")
            finally:
                b.record, b.now = original_record, original_now

        add("final-result-write-positive", lambda: final_result_case(False))
        add("final-result-write-expiry", lambda: final_result_case(True),
            "final result persistence exceeded its registered deadline")
        uri_action = {"/Type": "/Action", "/S": "/URI",
                      "/URI": "https://arxiv.org/abs/2002.03356v5"}

        def uri_positive():
            require(b.read_https_uri_action(uri_action) == uri_action["/URI"],
                    "URI action positive result differs")

        add("uri-action-positive", uri_positive)
        for name, value in (
            ("uri-action-missing-type", {k: v for k, v in uri_action.items() if k != "/Type"}),
            ("uri-action-wrong-type", {**uri_action, "/Type": "/Other"}),
            ("uri-action-extra-key", {**uri_action, "/Next": {}}),
            ("uri-action-wrong-scheme", {**uri_action, "/URI": "http://example.invalid/"}),
            ("uri-action-nonstring-uri", {**uri_action, "/URI": 0}),
        ):
            add(name, lambda value=value: b.read_https_uri_action(value), "PDF URI action changed")

        def json_bytes(value):
            return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                               allow_nan=False) + "\n").encode()

        def changed_manifest(change):
            value = copy.deepcopy(reader_manifest)
            change(value)
            raw = json_bytes(value)
            changed_profile = copy.deepcopy(profile)
            changed_profile["reader_source_sha256"] = sha(raw)
            return changed_profile, raw

        def materialize_reader(label, mode):
            source = out / label
            source.mkdir()
            backing = None
            for relative, raw in reader_bytes.items():
                if mode == "missing" and relative == "_version.py":
                    continue
                target = source / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                if relative == "_version.py" and mode in {"symlink", "hardlink"}:
                    backing = out / (label + "-backing.py")
                    backing.write_bytes(raw)
                    if mode == "symlink":
                        target.symlink_to(backing)
                    else:
                        os.link(backing, target)
                else:
                    target.write_bytes(
                        raw + b"\n# deliberate byte drift\n"
                        if mode == "bytes" and relative == "_version.py" else raw)
            if mode == "extra":
                (source / "_unexpected.py").write_bytes(
                    b"# deliberate inventory drift\n")
            return source

        def reader_source_copy_positive():
            admitted = b.admit_reader_source_profile(
                profile, reader_manifest_raw, runtime)
            source_snapshot = runtime.Snapshot()
            captured = b.capture_reader_source(
                reader_source, admitted, source_snapshot)
            copied_snapshot = runtime.Snapshot()
            b.stage_reader_source(
                out / "reader-source-copy-positive" / "pypdf",
                captured, copied_snapshot)
            source_snapshot.verify()
            copied_snapshot.verify()

        add("reader-source-copy-positive", reader_source_copy_positive)
        add("reader-v1-profile-substitution",
            lambda: b.admit_native_profile(predecessor_profile),
            "native producer profile schema differs")

        wrong_path_profile = copy.deepcopy(profile)
        wrong_path_profile["reader_source"] = PREDECESSOR_READER_MANIFEST
        add("reader-profile-path-drift",
            lambda: b.admit_reader_source_profile(
                wrong_path_profile, reader_manifest_raw, runtime),
            "reader source profile binding differs")

        wrong_digest_profile = copy.deepcopy(profile)
        wrong_digest_profile["reader_source_sha256"] = "0" * 64
        add("reader-profile-digest-drift",
            lambda: b.admit_reader_source_profile(
                wrong_digest_profile, reader_manifest_raw, runtime),
            "reader source profile binding differs")

        field_profile, field_raw = changed_manifest(
            lambda value: value.__setitem__("unexpected", 0))
        add("reader-manifest-field-drift",
            lambda: b.admit_reader_source_profile(
                field_profile, field_raw, runtime),
            "reader source manifest fields differ")

        schema_profile, schema_raw = changed_manifest(
            lambda value: value.__setitem__(
                "schema", predecessor_reader["schema"]))
        add("reader-manifest-schema-drift",
            lambda: b.admit_reader_source_profile(
                schema_profile, schema_raw, runtime),
            "reader source manifest schema differs")

        version_profile, version_raw = changed_manifest(
            lambda value: value.__setitem__(
                "version", predecessor_reader["version"]))
        add("reader-manifest-version-real-v1",
            lambda: b.admit_reader_source_profile(
                version_profile, version_raw, runtime),
            "reader source manifest version differs")

        def remove_version_entry(value):
            del value["files"]["_version.py"]

        roster_profile, roster_manifest_raw = changed_manifest(
            remove_version_entry)
        add("reader-manifest-roster-count-drift",
            lambda: b.admit_reader_source_profile(
                roster_profile, roster_manifest_raw, runtime),
            "reader source manifest roster differs")

        for name, mode, reason in (
            ("reader-source-missing", "missing", "reader source inventory differs"),
            ("reader-source-extra", "extra", "reader source inventory differs"),
            ("reader-source-byte-drift", "bytes",
             "pinned bytes changed: reader/_version.py"),
            ("reader-source-listed-symlink", "symlink",
             "noncanonical or symlink input"),
            ("reader-source-listed-hardlink", "hardlink",
             "input must be a regular single-link file"),
        ):
            add(name,
                lambda name=name, mode=mode: b.capture_reader_source(
                    materialize_reader(name, mode), reader_manifest,
                    runtime.Snapshot()),
                reason)

        wrong_hash_manifest = copy.deepcopy(reader_manifest)
        wrong_hash_manifest["files"]["_version.py"] = copy.deepcopy(
            predecessor_reader["files"]["_version.py"])
        wrong_hash_raw = json_bytes(wrong_hash_manifest)
        wrong_hash_profile = copy.deepcopy(profile)
        wrong_hash_profile["reader_source_sha256"] = sha(wrong_hash_raw)

        def reader_file_hash_real_v1():
            admitted = b.admit_reader_source_profile(
                wrong_hash_profile, wrong_hash_raw, runtime)
            b.capture_reader_source(reader_source, admitted, runtime.Snapshot())

        add("reader-file-hash-real-v1", reader_file_hash_real_v1,
            "pinned bytes changed: reader/_version.py")

        retained_v1_module = ModuleType("retained_pypdf_v1_version_guard")
        retained_v1_module.__version__ = predecessor_reader["version"]
        add("reader-import-version-guard-real-v1",
            lambda: b.require_reader_version(retained_v1_module),
            "PDF reader version differs")

        expected_copy = out / "reader-import-origin-expected" / "pypdf"
        expected_copy.mkdir(parents=True)
        (expected_copy / "__init__.py").write_bytes(reader_bytes["__init__.py"])
        wrong_origin_module = ModuleType("reader_import_origin_guard")
        wrong_origin_module.__file__ = str(reader_source / "__init__.py")
        add("reader-import-origin-guard",
            lambda: b.require_reader_import_origin(
                wrong_origin_module, expected_copy),
            "PDF reader import route differs")

        def reader_preloaded_top_level():
            absent = object()
            prior = sys.modules.get("pypdf", absent)
            sys.modules["pypdf"] = ModuleType("pypdf")
            try:
                b.import_pinned_reader(expected_copy)
            finally:
                if prior is absent:
                    del sys.modules["pypdf"]
                else:
                    sys.modules["pypdf"] = prior

        add("reader-preloaded-top-level-guard",
            reader_preloaded_top_level,
            "ambient PDF reader was already loaded")
        for name, key, value in (("navigation-boolean-page", "destination_page", True),
                                 ("navigation-floating-level", "level", 0.0)):
            variant = copy.deepcopy(rows)
            variant[0][key] = value
            add(name, lambda view=variant: b.check_navigation(view, nav, bbox, pages, layout),
                "heading identity/page changed: " + key)
        for name in ("missing-identifiers", "identifier-float-count",
                     "identifier-boolean-page", "identifier-duplicate"):
            variant = copy.deepcopy(nav)
            items = variant["identifiers"]
            reason = "protected identifier inventory changed"
            if name == "missing-identifiers":
                items.clear()
            elif name == "identifier-float-count":
                items[0]["expected_count"] = 2.0
                reason = "protected identifier count changed"
            elif name == "identifier-boolean-page":
                items[0]["poppler_pages"][0] = True
                reason = "invalid identifier page index"
            else:
                items[-1] = items[0]
            add(name, lambda view=variant: b.check_navigation(rows, view, bbox, pages, layout), reason)
        add("navigation-truncated-reader",
            lambda: b.check_navigation(rows, nav, bbox, pages[:-1], layout), "incomplete text extraction")
        add("navigation-empty-poppler",
            lambda: b.check_navigation(rows, nav, bbox, pages, []), "incomplete text extraction")
        add("navigation-empty-bbox",
            lambda: b.check_navigation(rows, nav, b"", pages, layout), "empty word inventory")

        def change_copy():
            directory = out / "canonical-control"
            directory.mkdir()
            for local, path in manifest["canonical"].items():
                destination = directory / local
                destination.parent.mkdir(exist_ok=True, parents=True)
                destination.write_bytes(inputs[path])
            require(b.check_copies(directory, manifest["canonical"], inputs) == 10,
                    "wrong number of canonical copies")
            (directory / "SUMMARY.md").write_bytes(b"changed")
            b.check_copies(directory, manifest["canonical"], inputs)

        add("copied-input-drift", change_copy, "staged input changed: SUMMARY.md")
        v2_profile = {**profile, "reader_source_sha256": sha(v2_raw)}
        add("reader-manifest-real-v2",
            lambda: b.admit_reader_source_profile(v2_profile, v2_raw, runtime),
            "reader source manifest schema differs")
        add("reader-source-files-real-v2",
            lambda: b.capture_reader_source(reader_source, v2, runtime.Snapshot()),
            "reader source inventory differs")

        def reader_preloaded_submodule():
            name = "pypdf.generic"
            require(name not in sys.modules, "unexpected submodule")
            sys.modules[name] = ModuleType(name)
            try:
                b.import_pinned_reader(expected_copy)
            finally:
                del sys.modules[name]

        add("reader-preloaded-submodule-guard", reader_preloaded_submodule,
            "ambient PDF reader was already loaded")
        add("reader-text-nonempty-drift",
            lambda: b.retained_text(["unrelated", *pages[1:]], manifest["outputs"]["full"]),
            "retained page text differs")
        require([name for name, _, _ in cases] == roster, "actual case roster differs")
        for name, function, rejection in cases:
            require(dt.datetime.now(dt.timezone.utc) < deadline, "control deadline exhausted")
            observed = None
            try:
                function()
            except (RuntimeError, ValueError, KeyError, TypeError) as error:
                observed = str(error)
            matched = observed is None if rejection is None else observed is not None and rejection in observed
            row = {"name": name, "expected_rejection": rejection, "observed": observed, "matched": matched}
            result["cases"].append(row)
            write(out / (str(len(result["cases"])).zfill(3) + ".json"), row)
            require(matched, "control outcome mismatch: " + name)
        require((root / BUILDER).read_bytes() == source, "builder changed during controls")
        require(all(b.read_direct(root / path) == raw for path, raw in inputs.items())
                and b.read_direct(root / b.MANIFEST) == manifest_raw
                and b.read_direct(root / CASE_ROSTER) == roster_raw
                and b.read_direct(root / PREDECESSOR_READER_MANIFEST)
                == predecessor_reader_raw
                and b.read_direct(v2_path) == v2_raw
                and b.read_direct(root / PREDECESSOR_NATIVE_PROFILE)
                == predecessor_profile_raw
                and sha(b.read_direct(Path(__file__).absolute())) == reg["self_test_sha256"],
                "control input/source changed during controls")
        reader_snapshot.verify()
        require(dt.datetime.now(dt.timezone.utc) < deadline, "control finalization deadline exhausted")
        result.update(status="all_registered_inert_controls_matched", count=len(cases))
    except BaseException as error:
        result["failure"] = repr(error)
        raise
    finally:
        result["completed_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
        b.now = actual_builder_now
        b.record_final_result(out / "RESULT.json", result, deadline)
    print("OK: " + str(len(cases)) + " registered bias PDF source/data controls matched")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, KeyError, TypeError) as error:
        print("Bias PDF inert controls failed: " + str(error), file=sys.stderr)
        raise SystemExit(1)
