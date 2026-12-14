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
    ("prefix-mgw-bias/publication-inputs-v3.json", 27,
     "540a1410b3cb92104fe732bc8316bd671c0638ff60ebe4d8d38a9c79596e791c",
     {"full": "prefix-mgw-bias", "summary": "prefix-mgw-bias-summary"}),
    ("mgw-derivative-notes/publication-inputs-v4.json", 11,
     "68e75ee70115616db0973cefcd204ae4116d84903a308ec761d7d03ead73628d",
     {"gradient": "finite-prefix-mgw-gradient", "cusp": "support-change-mi-cusp"}),
    ("embodied-sensor-utility/publication-inputs-v2.json", 23,
     "7410ac5a083a56b5188f1ad54da5a3371eace83018392479de467d6a77f4a469",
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
    if inputs != 61 or len(installed) != 6:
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
    negative_controls()
