"""Check three current input lists and six installed PDFs without running TeX.

An exact publication run still needs the registered producer, tools and controls.
The byte check also runs where that native toolchain is unavailable.
"""
from hashlib import sha256
import json
import os
from math import isfinite
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Each pair is the builder's kind and the corresponding installed file stem.
PROFILES = (
    ("prefix-mgw-bias/publication-inputs-v3.json", 28,
     "14063060af369b5f0c6c7f2b25c9f8ff7b3dd43b03d4cb4742f2344958008b06",
     {"full": "prefix-mgw-bias", "summary": "prefix-mgw-bias-summary"}),
    ("mgw-derivative-notes/publication-inputs-v4.json", 11,
     "157316281c0925d318f7406637ebf6bcfe0faac5c41fa77e851c428c83fc4691",
     {"gradient": "finite-prefix-mgw-gradient", "cusp": "support-change-mi-cusp"}),
    ("embodied-sensor-utility/publication-inputs-v2.json", 23,
     "5db07922eae4b94923d6b392e553ac8a33a37539508ca6ea152391d23b00faf3",
     {"full": "embodied-sensor-utility", "overview": "embodied-sensor-overview"}),
)
NOTE = "audit/research/embodied-sensor-utility/PUBLICATION.md"


def distinct(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def read(name):
    path = ROOT / name
    if not path.is_relative_to(ROOT) or path.resolve(strict=True) != path or not path.is_file():
        raise ValueError(f"expected regular file in the project: {name}")
    return path.read_bytes()


def compare(name, expected, raw):
    if (type(expected) is not dict or set(expected) != {"bytes", "sha256"}
            or type(expected["bytes"]) is not int or type(expected["sha256"]) is not str):
        raise ValueError(f"invalid record: {name}")
    if len(raw) != expected["bytes"] or sha256(raw).hexdigest() != expected["sha256"]:
        raise ValueError(f"pinned bytes differ: {name}")


# Registration checks use separate references. A manifest lists publication inputs.
# A self-test can have a newer roster than the list of publication inputs.
BASE = "audit/formal/latex/prefix-mgw-bias/"
BUILDER = "scripts/build-prefix-mgw-bias-pdf.py"
CONTROL = "scripts/check-prefix-mgw-bias-pdf-self-test.py"
ROSTER = BASE + "controls/roster-v6.json"
BUILD_SHA = "47e0b9f56426fe34b632c71c3ae17fa924e0525334f153df2de9ae88b92ccf4f"
TEST_SHA = "9f30fd1757165907d0701d5b02ad48a2480a006ce1cc515508c46d88ec5c1185"
ROSTER_SHA = "ebfdda4f9af219604e2090ca7a2638f24e6f41c96b6686c61eb330a6ecb15e4d"
REGISTRATIONS = (
    (BASE + "controls/registration-v3.template.json",
     "e1b2a94e5d84550799fa17910031aa4b0da84d3549e43711ff1fe6aacd3b2996",
     {"builder_sha256": BUILD_SHA, "self_test_sha256": TEST_SHA,
      "roster_sha256": ROSTER_SHA, "maximum_cases": 168}),
    (BASE + "execution-full-v3.template.json",
     "f95e3560140010a883af8f0ce70d364b6cbc43fba36511718cdf41cfef7985f9",
     {"kind": "full", "builder_sha256": BUILD_SHA, "manifest_sha256": PROFILES[0][2],
      "maximum_builds": 2, "maximum_commands": 44}),
    (BASE + "execution-summary-v3.template.json",
     "4e5c7c8547b257c6de30fa11ad0e4faec467a11f10dd03d4e3d09d33f84e091e",
     {"kind": "summary", "builder_sha256": BUILD_SHA, "manifest_sha256": PROFILES[0][2],
      "maximum_builds": 2, "maximum_commands": 38}),
)
OTHER_CHECKS = (
    ("mgw-derivative-notes-pdf", "mgw-derivative-notes", 95,
     "d5fd80143d948486c36f20502b97cc22a0abcf7e0fe40cf3969445ebb90dc78a",
     "fd04b2dcc3a0db931c522932046c24253353f545c5b823e9a68b2da639e52ddc",
     "fb61bb0110e9aa3a5d9969f160826031f67c1e2c7f26eaba1adff09605bccd38"),
    ("embodied-sensor-pdfs", "embodied-sensor-utility", 109,
     "4b80e36853447d51a3f10b0afe11eee0ab5540f4bdd2382ad13ff36b1e36b7d4",
     "85417ec23123e04d22d9ae5ca469cb5e4dfa5aff92b0afb65ff101f9d5e6932e",
     "0bd963b6658552bd4e2904d263f6041c1ccad5bca8ffc9b88a52517a58b2c980"),
)


def pinned(name, digest, raw):
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f"source digest differs: {name}")


def fields(name, expected, actual):
    if type(actual) is not dict:
        raise ValueError(f"expected a registration: {name}")
    for key, value in expected.items():
        if type(actual.get(key)) is not type(value) or actual[key] != value:
            raise ValueError(f"incorrect {key} in {name}")


def roster(name, digest, count):
    raw = read(name)
    pinned(name, digest, raw)
    cases = json.loads(raw, object_pairs_hook=distinct)["cases"]
    if type(cases) is not list or len(cases) != count:
        raise ValueError(f"case inventory differs: {name}")


def bindings():
    pinned(BUILDER, BUILD_SHA, read(BUILDER))
    pinned(CONTROL, TEST_SHA, read(CONTROL))
    roster(ROSTER, ROSTER_SHA, 168)
    if len(REGISTRATIONS) != 3 or len(OTHER_CHECKS) != 2:
        raise ValueError("incomplete publication bindings")
    for name, digest, expected in REGISTRATIONS:
        raw = read(name)
        fields(name, expected, json.loads(raw, object_pairs_hook=distinct))
        pinned(name, digest, raw)
    for service, directory, count, builder, test, cases in OTHER_CHECKS:
        for name, digest in ((f"scripts/build-{service}.py", builder),
                             (f"scripts/check-{service}-self-test.py", test)):
            pinned(name, digest, read(name))
        roster(f"audit/formal/latex/{directory}/controls/roster-v1.json", cases, count)
    print("Three builders, three self-tests, three case lists and three bias templates match")


def reject(reason, call, *arguments):
    try:
        call(*arguments)
    except ValueError as exc:
        if str(exc) != reason:
            raise
    else:
        raise ValueError(f"missing rejection: {reason}")


def binding_controls():
    old_builder = "fea1d9e1b252dd5c0cb8be3182f201491d9b71c701ce71c0e8f621d10767f789"
    old_test = "c9cc4d001a9278e63eabe28e9cf7ce5789617bde24c9455e2d5b3050b132b25e"
    old_manifest = "c449a5c5ec54ebb924555b7bd356959a2be180ac3c6a2bc2cf8b1ba77464ef53"
    # Restore one obsolete source reference at a time in memory.
    for name, before, now, expected in (
        (BUILDER, old_manifest, PROFILES[0][2], BUILD_SHA),
        (CONTROL, old_builder, BUILD_SHA, TEST_SHA),
    ):
        previous = read(name).replace(now.encode(), before.encode())
        reject(f"source digest differs: {name}", pinned, name, expected, previous)
    substitutions = 0
    for name, _, expected in REGISTRATIONS:
        actual = json.loads(read(name), object_pairs_hook=distinct)
        for key, value in (("builder_sha256", old_builder), ("manifest_sha256", old_manifest),
                           ("self_test_sha256", old_test), ("maximum_cases", 168.0),
                           ("maximum_builds", 2.0), ("maximum_commands", True)):
            if key in expected:
                reject(f"incorrect {key} in {name}", fields, name, expected, {**actual, key: value})
                substitutions += 1
    if substitutions != 11:
        raise ValueError("incomplete registration controls")
    print("Rejected two obsolete source references and eleven incorrect registration fields")


def reader_identity(reference, reader, navigation):
    """Match both retained observations to the installed bias paper before registration."""
    if reader.get("pdf_sha256") != reference or navigation.get("pdf_sha256") != reference:
        raise ValueError("bias reader input identity differs")
    fields("bias navigation", {
        "schema": "pid-rs/prefix-mgw-bias-pdf-navigation-v4", "pages": 14,
        "heading_count": 30, "numeric_tolerance_pt": 0.00001,
    }, navigation)
    fields("bias extraction", {"reader": "pypdf 6.16.1"}, reader)
    pages = reader.get("pages")
    if type(pages) is not list or len(pages) != 14 or any(
            type(page) is not str or not page.strip() for page in pages):
        raise ValueError("incomplete bias extraction")
    outline, headings = reader.get("outline"), navigation.get("headings")
    if any(type(items) is not list or len(items) != 30 for items in (outline, headings)):
        raise ValueError("incomplete bias outline")
    names = set()
    for entry, heading in zip(outline, headings, strict=True):
        if (type(entry) is not dict or type(heading) is not dict
                or type(entry.get("level")) is not int or entry["level"] not in (0, 1)
                or type(entry.get("page")) is not int or not 1 <= entry["page"] <= 14
                or any(type(entry.get(key)) is not str or not entry[key].strip()
                       for key in ("title", "name"))
                or any(type(entry.get(key)) is not float or not isfinite(entry[key])
                       for key in ("x", "top"))):
            raise ValueError("invalid bias outline entry")
        fields("bias heading", {
            "title": entry["title"], "level": entry["level"], "destination_name": entry["name"],
            "destination_page": entry["page"], "destination_x": entry["x"],
            "destination_y_from_top": entry["top"],
        }, heading)
        names.add(entry["name"])
    if len(names) != 30:
        raise ValueError("duplicate bias destination")


def bias_controls():
    raw = read("audit/formal/latex/" + PROFILES[0][0])
    profile = json.loads(raw, object_pairs_hook=distinct)
    reference = sha256(read("output/pdf/prefix-mgw-bias.pdf")).hexdigest()
    keys = [BASE + name for name in (
        "controls/full-reader-v4.json", "navigation-v4.json",
        "controls/full-v4.layout.txt", "controls/full-v4.words.xhtml.txt",
    )]
    if any(key not in profile["files"] for key in keys):
        raise ValueError("missing bias reader input")
    reader, nav = (json.loads(read(key), object_pairs_hook=distinct) for key in keys[:2])
    reader_identity(reference, reader, nav)
    # Each old pair is internally consistent. Neither describes the selected PDF.
    obsolete = 0
    for revision in ("-v2.", "-v3."):
        old_reader, old_nav = (json.loads(read(key.replace("-v4.", revision)), object_pairs_hook=distinct)
                               for key in keys[:2])
        if old_reader["pdf_sha256"] != old_nav["pdf_sha256"]:
            raise ValueError("inconsistent historical bias inputs")
        for left, right in ((old_reader, old_nav), (old_reader, nav), (reader, old_nav)):
            reject("bias reader input identity differs", reader_identity, reference, left, right)
            obsolete += 1
    if obsolete != 6:
        raise ValueError("incomplete bias identity controls")
    reject("incomplete bias extraction", reader_identity, reference, {**reader, "pages": []}, nav)
    reject("incomplete bias outline", reader_identity, reference, {**reader, "outline": []}, nav)
    reject("incomplete bias outline", reader_identity, reference, reader, {**nav, "headings": []})
    row = reader["outline"][0]
    for key, value, reason in (
        ("page", True, "invalid bias outline entry"),
        ("level", 0.0, "invalid bias outline entry"),
        ("top", row["top"] + 1, "incorrect destination_y_from_top in bias heading"),
        ("title", "Unrelated", "incorrect title in bias heading"),
    ):
        outline = [{**row, key: value}, *reader["outline"][1:]]
        reject(reason, reader_identity, reference, {**reader, "outline": outline}, nav)
    repeated = {**reader["outline"][1], "name": row["name"]}
    heading = {**nav["headings"][1], "destination_name": row["name"]}
    reject("duplicate bias destination", reader_identity, reference,
           {**reader, "outline": [row, repeated, *reader["outline"][2:]]},
           {**nav, "headings": [nav["headings"][0], heading, *nav["headings"][2:]]})
    print("Bias paper, reader and navigation agree on file identity and 30 headings."
          " Rejected 14 incorrect combinations.")


def check():
    inputs = 0
    installed = set()
    for profile, count, digest, reports in PROFILES:
        raw = read("audit/formal/latex/" + profile)
        if sha256(raw).hexdigest() != digest:
            raise ValueError(f"unreviewed input list: {profile}")
        data = json.loads(raw, object_pairs_hook=distinct)
        files, outputs = data["files"], data["outputs"]
        if len(files) != count or outputs.keys() != reports.keys():
            raise ValueError(f"wrong inventory: {profile}")
        for path, record in files.items():
            compare(path, record, read(path))
            inputs += 1
        for kind, stem in reports.items():
            path = f"output/pdf/{stem}.pdf"
            record = outputs[kind]
            if "pdf" in record:
                expected = record["pdf"]
            else:
                # The bias profile also includes the two reference PDFs as inputs.
                if record["path"] != path:
                    raise ValueError(f"wrong report path: {kind}")
                expected = {key: record[key] for key in ("bytes", "sha256")}
            compare(path, expected, read(path))
            installed.add(path)
    if inputs != 62 or len(installed) != 6:
        raise ValueError("incomplete coverage")
    print(f"{inputs} input entries and {len(installed)} installed PDFs match their profiles")


# Only the table headed "Current file" describes this checkout. Earlier
# sizes and digests belong to the dated records below each table.
TABLES = {
    "audit/formal/latex/prefix-mgw-bias/PUBLICATION.md": (
        "output/pdf/prefix-mgw-bias.pdf",
        "output/pdf/prefix-mgw-bias-summary.pdf",
        "audit/formal/latex/prefix-mgw-bias/publication-inputs-v3.json",
    ),
    "audit/formal/lean-mgw-fixed-world/PUBLICATION.md": (
        "output/pdf/mgw-fixed-world-added-information.pdf",
        "audit/formal/latex/mgw-fixed-world/publication-inputs-v18.json",
    ),
    "audit/formal/lean-mgw-target-copy/PUBLICATION.md": (
        "audit/evidence/finite-target-copy-mgw-synergy.md",
        "output/pdf/finite-target-copy-mgw-synergy.pdf",
        "audit/formal/latex/mgw-target-copy/publication-inputs-v6.json",
    ),
}
HEADER = "| Current file | Bytes | SHA-256 |\n|---|---:|---|\n"


def current_rows(note, raw):
    text = raw.decode("utf-8")
    if text.count(HEADER) != 1:
        raise ValueError("current file table")
    rows = text.split(HEADER)[1].split("\n\n")[0].splitlines()
    if len(rows) != len(TABLES[note]):
        raise ValueError("current file count")
    for line, name in zip(rows, TABLES[note], strict=True):
        relative = os.path.relpath(ROOT / name, (ROOT / note).parent)
        data = read(name)
        suffix = f"]({relative}) | {len(data):,} | `{sha256(data).hexdigest()}` |"
        if not (line.startswith("| [") and line.count("](") == 1 and line.endswith(suffix)
                and line.count("|") == 4):
            raise ValueError("current file differs: " + name)
    return rows


def publication_tables():
    total = 0
    for note in TABLES:
        raw = read(note)
        rows = current_rows(note, raw)
        reject("current file table", current_rows, note, raw + HEADER.encode())
        reject("current file count", current_rows, note, raw.replace((rows[0] + "\n").encode(), b"", 1))
        for row, name in zip(rows, TABLES[note], strict=True):
            for wrong in (row.replace("](", "](wrong/"), row.replace(") | ", ") | 0"),
                          row.replace(" | `", " | `0")):
                reject("current file differs: " + name, current_rows, note,
                       raw.replace(row.encode(), wrong.encode(), 1))
                total += 1
        total += 2
    if len(TABLES) != 3 or total != 30:
        raise ValueError("incomplete table checks")
    print("Three publication notes match eight installed files. Rejected 30 alterations.")


def negative_controls():
    raw = read(NOTE)
    digest = sha256(raw).hexdigest()
    prior = {"bytes": 13617, "sha256": "3fec662141fb6f4356d9c68a5d10fc675f22b08eec43e0c2ca5d9e9c1a3f50f1"}
    good = {"bytes": len(raw), "sha256": digest}
    compare(NOTE, good, raw)
    cases = (
        ("pinned bytes differ: " + NOTE, lambda: compare(NOTE, prior, raw)),
        ("pinned bytes differ: " + NOTE, lambda: compare(NOTE, good, bytes([raw[0] ^ 1]) + raw[1:])),
        ("invalid record: " + NOTE, lambda: compare(NOTE, {**good, "bytes": float(len(raw))}, raw)),
        ("duplicate key: bytes", lambda: json.loads('{"bytes":1,"bytes":1}', object_pairs_hook=distinct)),
    )
    for reason, attempt in cases:
        try:
            attempt()
        except ValueError as exc:
            if str(exc) != reason:
                raise
        else:
            raise ValueError(f"missing rejection: {reason}")
    if len(cases) != 4:
        raise ValueError("incomplete negative controls")
    print("Rejected the stale note reference, a one-bit change, a float and a duplicate key")


if __name__ == "__main__":
    check()
    bias_controls()
    publication_tables()
    bindings()
    negative_controls()
    binding_controls()
