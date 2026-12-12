"""Verify the publication counts, page pairings and local dependencies."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent


def check(value, context):
    if not value:
        raise ValueError(context)


def main():
    for line in (ROOT / "figures.sha256").read_text().splitlines():
        digest, name = line.split()
        check(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
    records = json.loads((ROOT / "topics.json").read_text())
    check(list(records) == list("ABCDEFGHIJ"), "topics")
    labels = []
    for name in ("research-routes", "research-decisions"):
        source, image = (ET.parse(ROOT / (name+suffix)).getroot()
                         for suffix in ("-source.svg", ".svg"))
        check(source.attrib["role"] == image.attrib["role"] == "img", name)
        for tag in ("title", "desc"):
            check(source.find("{*}"+tag).text == image.find("{*}"+tag).text, tag)
        check(len(image.findall(".//{*}path")) > 0, "missing outlines")
        if name == "research-routes":
            labels = ["".join(el.itertext()) for el in source.findall(".//{*}text")]
    kinds, names = Counter(), set()
    for code, topic in records.items():
        rows = topic["statements"]
        index = labels.index(code+"    "+topic["topic"])
        check(labels[index+1] == str(len(rows)), code)
        for kind, title, evidence in rows:
            check(title not in names and bool(title.strip()), title)
            names.add(title)
            kinds[kind] += 1
            flags = evidence.split(",")
            check(len(set(flags)) == len(flags) and set(flags) <= set("PRXBEOL"), evidence)
    check(kinds == dict(theorem=30, proposition=41, lemma=5, corollary=10), kinds)
    check(sum(v.startswith(f"{len(names)} named statements ") for v in labels) == 1, "total")
    print(len(names), "statements grouped once", dict(kinds))


if __name__ == "__main__":
    main()
