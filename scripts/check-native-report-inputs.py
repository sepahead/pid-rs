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
    ("prefix-mgw-bias/publication-inputs-v4.json", 28,
     "0773e267750c118e288bac911061d1aeb347afc8e61a160794371fae471ec407",
     {"full": "prefix-mgw-bias", "summary": "prefix-mgw-bias-summary"}),
    ("mgw-derivative-notes/publication-inputs-v5.json", 11,
     "e343404f241e6dfbd0360c709935e1daace1d75ce64a17aff4f7808fcad9a9f5",
     {"gradient": "finite-prefix-mgw-gradient", "cusp": "support-change-mi-cusp"}),
    ("embodied-sensor-utility/publication-inputs-v3.json", 23,
     "12174565742551a7980556f76d83c37dc756700bc01df0efeec66b49bd805b75",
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
ROSTER = BASE + "controls/roster-v7.json"
BUILD_SHA = "f285bc22458c32ebec8a4e96cb9e9d35a41db5db567e8e7fb2c3d00ac18e427b"
TEST_SHA = "f8ce6687b1c97fb26ff2697326b856d6319330183f1614223c3ed404b7d404d8"
ROSTER_SHA = "52191f70379bb30814a32ec8151d9db73a1cdba0a501a049fc2502381c85879b"
REGISTRATIONS = (
    (BASE + "controls/registration-v4.template.json",
     "6a10ff4d9b3a82731af4a229d513172bbb6f309c956d7901cfd7cf4fc15c9603",
     {"builder_sha256": BUILD_SHA, "self_test_sha256": TEST_SHA,
      "roster_sha256": ROSTER_SHA, "maximum_cases": 172}),
    (BASE + "execution-full-v4.template.json",
     "24e3bf6d7cabdc747b526fdcd961bf17df58a98e6a2c877ae35d6f7b8ecccf68",
     {"kind": "full", "builder_sha256": BUILD_SHA, "manifest_sha256": PROFILES[0][2],
      "maximum_builds": 2, "maximum_commands": 44}),
    (BASE + "execution-summary-v4.template.json",
     "2ce55c15baa5deb1c5ec6678a40ca9bb67d962622994fd270913d318afd6f1c7",
     {"kind": "summary", "builder_sha256": BUILD_SHA, "manifest_sha256": PROFILES[0][2],
      "maximum_builds": 2, "maximum_commands": 38}),
)
OTHER_CHECKS = (
    ("mgw-derivative-notes-pdf", "mgw-derivative-notes", 95,
     "fc1f6590d408ca3743c564e893c52c4d96e5fd4a35d7b16e1e4cf750cd442db9",
     "e4213c5354dc6096707c339316dc5c1ce62f5af6d18e967f42000c032427bd02",
     "fb61bb0110e9aa3a5d9969f160826031f67c1e2c7f26eaba1adff09605bccd38"),
    ("embodied-sensor-pdfs", "embodied-sensor-utility", 109,
     "0182412125f2e5c3159acea751c68b9ba30881ccd747c4ce84b3c3bc15fffdf8",
     "91bc62575ac49064e5f2df982e47662e5f8d01111ca5f828d06d2fced88a4b9f",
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
    roster(ROSTER, ROSTER_SHA, 172)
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
                           ("self_test_sha256", old_test), ("maximum_cases", 172.0),
                           ("maximum_builds", 2.0), ("maximum_commands", True)):
            if key in expected:
                reject(f"incorrect {key} in {name}", fields, name, expected, {**actual, key: value})
                substitutions += 1
    if substitutions != 11:
        raise ValueError("incomplete registration controls")
    print("Rejected two obsolete source references and eleven incorrect registration fields")


BIAS_TEXT = [
    "01179c62d7bba500be0d0361a960aa0cfa25e528b53e1f0c5aa940ec39ec7634",
    "3926e031ce9c0c35bba11853fe5c3ab79de587abc6ac7abd7f62a230c6ece530",
    "5d4decdb94ec80ddddae4fa34949e74721adc498477292f8709a4416dbf8dab6",
    "6721ce9554b275b3aaa338744a4c727c2f3e69b259f8c994867ee2cb4b9840fb",
    "d79cc329f3d177a04f38bb7716cea16cf67621bd5a65bf44d54c4cbe3b796112",
    "ce715823e82179b3267f3c57f56b3be03ac96f51f2466f03566b969af3176569",
    "aa5c03b9f0628d1965994ff575298e17d51dc4cdd3f3e030279397ba2ae6e2e7",
    "dc6ef09cec15b795eceb0e2e3d242f8704a0c065d04115b4188c1cb961afba9c",
    "b8e4112534446f2a66f4302182f463959b7a314565332db2e23f067515bb8640",
    "c0cc14ea6edcf7fd3f9eff5739ee646c6220a224551105df3e469be3258417a6",
    "0d048b046b4b32ed4ddfd84df38a710e6aee5d93fca69d89247ee88b90a0a99a",
    "8aeb649ae038914dd23e7f3dee257374388c5809d5eefb6d346c5f7558a4a778",
    "24c0be1c8ed3bf36bfe5d1d8accdb25b0789297eee10e987bdeff4a42955a647",
    "75208ce5e7ecd4967865d61d19ded7fc4cfd2fb056ac5b95908d4b5897467e41"
]


def reader_identity(reference, reader, navigation):
    """Match both retained observations to the installed bias paper before registration."""
    if reader.get("pdf_sha256") != reference or navigation.get("pdf_sha256") != reference:
        raise ValueError("bias reader input identity differs")
    fields("bias navigation", {
        "schema": "pid-rs/prefix-mgw-bias-pdf-navigation-v4", "pages": 14,
        "heading_count": 30, "numeric_tolerance_pt": 0.00001,
    }, navigation)
    fields("bias extraction", {"reader": "pypdf 7.4.2"}, reader)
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
    if [sha256(t.encode()).hexdigest() for t in pages] != BIAS_TEXT:
        raise ValueError("wrong bias page text")


def bias_controls():
    raw = read("audit/formal/latex/" + PROFILES[0][0])
    profile = json.loads(raw, object_pairs_hook=distinct)
    reference = sha256(read("output/pdf/prefix-mgw-bias.pdf")).hexdigest()
    keys = [BASE + name for name in (
        "controls/full-reader-v5.json", "navigation-v4.json",
        "controls/full-v4.layout.txt", "controls/full-v4.words.xhtml.txt",
    )]
    if any(key not in profile["files"] for key in keys):
        raise ValueError("missing bias reader input")
    reader, nav = (json.loads(read(key), object_pairs_hook=distinct) for key in keys[:2])
    reader_identity(reference, reader, nav)
    if profile["outputs"]["full"]["observation"]["pypdf_text_sha256"] != BIAS_TEXT:
        raise ValueError("bias page references differ")
    reject("wrong bias page text", reader_identity, reference,
           {**reader, "pages": ["one unrelated word", *reader["pages"][1:]]}, nav)
    old = json.loads(read(BASE + "controls/full-reader-v4.json"), object_pairs_hook=distinct)
    reject("incorrect reader in bias extraction", reader_identity, reference, old, nav)
    reject("wrong bias page text", reader_identity, reference, {**old, "reader": reader["reader"]}, nav)
    # Each old pair is internally consistent. Neither describes the selected PDF.
    obsolete = 0
    for revision in ("-v2.", "-v3."):
        old_reader, old_nav = (json.loads(read(key.replace("-v4.", revision).replace("-v5.", revision)), object_pairs_hook=distinct)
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
          " Rejected 17 incorrect combinations.")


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
        "audit/formal/latex/prefix-mgw-bias/publication-inputs-v4.json",
    ),
    "audit/formal/lean-mgw-fixed-world/PUBLICATION.md": (
        "output/pdf/mgw-fixed-world-added-information.pdf",
        "audit/formal/latex/mgw-fixed-world/publication-inputs-v19.json",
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
