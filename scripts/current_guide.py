"""Read the same reviewed publication record for the guide and the individual reports.

The record includes both callers as inputs. This reader is outside that record
to avoid a circular hash. The enclosing source manifest covers all three.
"""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EDITION = ROOT / "audit/formal/latex/mathematical-results-guide-current/edition.json"
EXPECTED = "36c66fefc38ed3f2dfc4d8f8ccacf133530f0627fc411fbad95b792d128d8847"
KEYS = {"edition", "scope", "inputs", "pdf_sha256", "pdfinfo",
        "embedded_font_entries", "page_text", "uri_targets"}
FIELDS = {"Author", "Encrypted", "JavaScript", "Page size", "Pages", "Subject", "Tagged", "Title"}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique(items):
    result = {}
    for key, value in items:
        require(key not in result, "duplicate publication field")
        result[key] = value
    return result


def decode(raw):
    profile = json.loads(raw, object_pairs_hook=unique)
    require(type(profile) is dict and set(profile) == KEYS, "publication fields")
    inputs = profile["inputs"]
    require(type(inputs) is dict and len(inputs) == 3152 and all(
        type(digest) is str and re.fullmatch("[0-9a-f]{64}", digest)
        for digest in inputs.values()), "publication inputs")
    fields = profile["pdfinfo"]
    require(type(fields) is dict and set(fields) == FIELDS and fields["Pages"] == "330",
            "publication metadata")
    fonts = profile["embedded_font_entries"]
    require(type(fonts) is int and fonts == 127, "publication font count")
    pages = profile["page_text"]
    require(type(pages) is list and len(pages) == 330 and all(
        type(row) is list and row and all(type(phrase) is str and phrase.strip() for phrase in row)
        for row in pages) and sum(map(len, pages)) == 981, "publication phrases")
    urls = profile["uri_targets"]
    require(type(urls) is list and all(type(s) is str for s in urls)
            and len(urls) == len(set(urls)) == 438, "publication destinations")
    require(sha256(raw).hexdigest() == EXPECTED, "unreviewed publication record")
    return profile


def read():
    require(EDITION.is_file() and not EDITION.is_symlink(), "expected a regular publication record")
    return decode(EDITION.read_bytes())


def self_test():
    profile = read()
    raw = EDITION.read_bytes()

    def reject(data, message):
        try:
            decode(data)
        except ValueError as exc:
            require(str(exc) == message, f"expected {message}, received {exc}")
            return
        raise RuntimeError(f"accepted invalid {message}")

    reject(b'{"inputs":{},' + raw[1:], "duplicate publication field")
    reject(raw.replace(b'"Pages":', b'"Pages":false,"Pages":', 1), "duplicate publication field")
    reject(b'{"inputs":{}}', "publication fields")
    for key, value, reason in (
        ("inputs", {}, "inputs"),
        ("inputs", {k: v for k, v in profile["inputs"].items() if k != "README.md"}, "inputs"),
        ("pdfinfo", {}, "metadata"),
        ("embedded_font_entries", 127.0, "font count"),
        ("page_text", [[] for _ in range(330)], "phrases"),
        ("uri_targets", [profile["uri_targets"][0]] * 438, "destinations"),
    ):
        reject(json.dumps(profile | {key: value}).encode(), "publication " + reason)
    reject(raw.replace(profile["pdf_sha256"].encode(), b"0"*64), "unreviewed publication record")
    reject(raw.replace(b"README.md", b"UNREAD.md", 1), "unreviewed publication record")
    # The two constant ordered samples of four independent binary draws.
    p = Fraction(1, 3)
    probability = p**4 + (1 - p)**4
    guide = "audit/formal/latex/mathematical-results-guide-current/print.md.in"
    text = (ROOT / guide).read_bytes()
    correct = f"(1-p)^4+p^4={probability}".encode()
    require(text.count(correct) == 1, "sample probability in the guide")
    wrong = text.replace(correct, b"(1-p)^4+p^4=18/81", 1)
    original = profile["inputs"][guide].encode()
    require(sha256(text).hexdigest().encode() == original and raw.count(original) == 1,
            "original input digest")
    reject(raw.replace(original, sha256(wrong).hexdigest().encode()), "unreviewed publication record")
    print("Rejected twelve altered publication records after reading the complete edition.")


if __name__ == "__main__":
    self_test()
