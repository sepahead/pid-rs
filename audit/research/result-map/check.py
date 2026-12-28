"""Check the two public reading maps. No proof or ranking is inferred."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
STEMS = ("research-routes", "research-decisions")
ASSETS = {"topics.json"} | {
    stem + suffix for stem in STEMS for suffix in ("-source.svg", ".svg")
}
KINDS = dict(theorem=37, proposition=50, lemma=5, corollary=11)
CODES = "ABCDEFGHIJ"


def check(value, context):
    if not value:
        raise ValueError(context)


def unique(pairs):
    result = {}
    for key, value in pairs:
        check(key not in result, "duplicate key")
        result[key] = value
    return result


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def validate(manifest, files):
    entries = {}
    for line in manifest.splitlines():
        match = re.fullmatch(r"([a-f0-9]{64})  ([a-z.-]+)", line)
        check(match is not None, "digest syntax")
        value, name = match.groups()
        check(name not in entries, "repeated digest")
        entries[name] = value
    check(set(entries) == set(files) == ASSETS, "asset roster")
    for name in ASSETS:
        check(entries[name] == digest(files[name]), "digest mismatch for " + name)
    records = json.loads(files["topics.json"], object_pairs_hook=unique)
    check(type(records) is dict and list(records) == list(CODES), "topics")
    text = {}
    for stem in STEMS:
        source, image = (ET.fromstring(files[stem + suffix])
                         for suffix in ("-source.svg", ".svg"))
        check(source.attrib.get("role") == image.attrib.get("role") == "img", stem)
        for tag in ("title", "desc"):
            words = source.findtext("{*}" + tag)
            check(words and words.strip() and words == image.findtext("{*}" + tag), tag)
        check(image.findall(".//{*}path"), "missing outlines")
        text[stem] = ["".join(el.itertext()) for el in source.findall(".//{*}text")]
    labels = text["research-routes"]
    kinds, names = Counter(), set()
    for code, topic in records.items():
        check(type(topic) is dict and set(topic) == {"topic", "statements"}, "topic fields")
        title, rows = topic["topic"], topic["statements"]
        check(type(title) is str and title.strip() and type(rows) is list and rows,
              "topic values")
        label = code + "    " + title
        check(labels.count(label) == 1, "topic label " + code)
        pos = labels.index(label) + 1
        check(labels[pos:pos + 1] == [str(len(rows))], "topic count " + code)
        for row in rows:
            check(type(row) is list and len(row) == 3 and
                  all(type(v) is str and v.strip() == v and v for v in row), "row")
            kind, title, evidence = row
            check(title not in names, "repeated title")
            names.add(title)
            kinds[kind] += 1
            flags = evidence.split(",")
            check(len(set(flags)) == len(flags) and set(flags) <= set("PRXBEOLT"), "evidence")
    check(kinds == KINDS, "statement kinds")
    check([v.split()[0] for v in labels if "named statements" in v] == [str(len(names))],
          "statement total")
    letters = [v.split() for v in text["research-decisions"]
               if re.fullmatch(r"[A-Z](?:   [A-Z])*", v)]
    check(letters == [list(s) for s in ("DGH", "ACEG", "DFG", "BEJ", "DEGJ", "I")],
          "application topics")
    return len(names), dict(kinds)


def self_test(manifest, files):
    cases = 0

    def reject(expected, *, hashes=manifest, **items):
        nonlocal cases
        # Recompute file digests for semantic cases to get past the byte checks.
        mutants = files.copy()
        for name, value in items.items():
            check(value != files[name], "inactive mutation")
            hashes = hashes.replace(digest(files[name]), digest(value))
            mutants[name] = value
        try:
            validate(hashes, mutants)
        except ValueError as exc:
            if str(exc) != expected:
                raise
            cases += 1
        else:
            raise RuntimeError("accepted " + expected)

    reject("asset roster", hashes="")
    reject("asset roster", hashes="\n".join(manifest.splitlines()[:-1]))
    reject("repeated digest", hashes=manifest + manifest.splitlines()[0])
    reject("digest mismatch for topics.json",
           hashes=manifest.replace(digest(files["topics.json"]), "0" * 64))
    raw = files["topics.json"]
    reject("duplicate key", **{"topics.json": b'{"A": "other",' + raw[1:]})
    data = json.loads(raw)
    for expected, value in (("row", False), ("row", 1.0), ("repeated title",
                            data["A"]["statements"][1][1])):
        data["A"]["statements"][0][1] = value
        reject(expected, **{"topics.json": json.dumps(data).encode()})
    for name, before, after, problem in (
        ("research-routes", b"103 named", b"98 named", "statement total"),
        ("research-routes", b"F    Grouping", b"F    Other", "topic label F"),
        ("research-decisions", b"D   F   G", b"D   F   Z", "application topics"),
    ):
        src = name + "-source.svg"
        reject(problem, **{src: files[src].replace(before, after)})
    check(cases == 11, "control roster")
    print(cases, "map changes rejected for the expected reasons")


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("use no argument or --self-test")
    manifest = (ROOT / "figures.sha256").read_text()
    files = {name: (ROOT / name).read_bytes() for name in ASSETS}
    total, kinds = validate(manifest, files)
    print(total, "statements grouped once", kinds)
    if sys.argv[1:]:
        self_test(manifest, files)


if __name__ == "__main__":
    main()
