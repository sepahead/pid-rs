"""Check three current input lists and six installed PDFs without running TeX.

An exact publication run still needs the registered producer, tools and controls.
The byte check also runs where that native toolchain is unavailable.
"""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Each pair is the builder's kind and the corresponding installed file stem.
PROFILES = (
    ("prefix-mgw-bias/publication-inputs-v3.json", 28,
     "d128a51389dc090e7742b8af47406c9c25009593245603c8e1b85c3238a44865",
     {"full": "prefix-mgw-bias", "summary": "prefix-mgw-bias-summary"}),
    ("mgw-derivative-notes/publication-inputs-v4.json", 11,
     "0d057fcd4d4a8db4d62b5a443f6ddc57f3d9e0ec3e6d07c6b62f6d5b6e831b44",
     {"gradient": "finite-prefix-mgw-gradient", "cusp": "support-change-mi-cusp"}),
    ("embodied-sensor-utility/publication-inputs-v2.json", 23,
     "c8e3e14dd3dad816f05c103048bdc9c99b5bf3bd74b576cc434aaa8bd96457e1",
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
BUILD_SHA = "327b682a7b8934b1135af5b7b60c460bd05bc86b912bbe85aecf5b28eb2dd457"
TEST_SHA = "6d9da7d2a903cfff4baf2a50f37eae3310da7241fcf90494f0efc5f52581ae79"
ROSTER_SHA = "ebfdda4f9af219604e2090ca7a2638f24e6f41c96b6686c61eb330a6ecb15e4d"
REGISTRATIONS = (
    (BASE + "controls/registration-v3.template.json",
     "164d19be53c9765ef5854330e64fdecac566169257e988cc17942315e0b9ca76",
     {"builder_sha256": BUILD_SHA, "self_test_sha256": TEST_SHA,
      "roster_sha256": ROSTER_SHA, "maximum_cases": 168}),
    (BASE + "execution-full-v3.template.json",
     "2b7a65e4f686c778d3713aecc9d249ac99c2c33ef0062cd6143209a19f28abb0",
     {"kind": "full", "builder_sha256": BUILD_SHA, "manifest_sha256": PROFILES[0][2],
      "maximum_builds": 2, "maximum_commands": 44}),
    (BASE + "execution-summary-v3.template.json",
     "ee6e4dde75bd0130a613856e3bf978f38598f3af0c6de62d7e9d964d7fcf1afd",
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
    bindings()
    negative_controls()
    binding_controls()
