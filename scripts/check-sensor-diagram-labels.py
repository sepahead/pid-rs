#!/usr/bin/env python3
"""Compare the ordered diagram text with each embedded page of the sensor guide."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import unicodedata
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
GUIDE = "pid-sensor-placement-and-galadriel-guide"
ASSETS = ROOT / "audit/formal/latex/figures" / GUIDE
EXPORTER = ROOT / "scripts/render-sensor-diagrams.py"
DIAGRAMS = (
    (4, "current-versus-proposed", 30),
    (17, "placement-evidence-funnel", 43),
    (22, "measurement-to-estimand", 37),
)
MANIFEST = "4f9d9a1ff059fe60a7a28dfb0b9ff7ed3505b56e780d5ff99c676bb8a364fb58"


def require(condition, fact):
    if not condition:
        raise ValueError(fact)


def read(path):
    require(path.is_file() and not path.is_symlink(), f"expected direct file {path.name}")
    return path.read_bytes()


def normalize(text):
    return re.sub(r"\s|[\xad\u200b]", "", unicodedata.normalize("NFKC", text))


def extract(path, count):
    require(path.is_file() and not path.is_symlink(), f"expected direct PDF {path.name}")
    cmd = ["pdftotext", "-enc", "UTF-8", "-raw", str(path.resolve()), "-"]
    result = subprocess.run(cmd, check=True, capture_output=True)
    require(not result.stderr, f"extraction diagnostic for {path.name}: {result.stderr!r}")
    pages = result.stdout.decode("utf-8").split("\f")
    require(len(pages) == count + 1 and not pages[-1], f"page count changed in {path.name}")
    return [normalize(page) for page in pages[:-1]]


def check_exporter(data, expected):
    require(hashlib.sha256(data).hexdigest() == expected, "diagram exporter differs")


def match(words, count, diagram, page):
    require(len(words) == count and all(words), "SVG label count differs")
    text = "".join(words)
    require(text == diagram, "diagram text differs from SVG")
    require(page.count(text) == 1, "report must contain the diagram text once on its page")


def statements(pages):
    passages = (
        (7, "theacousticgainis(ln2)/4nats."),
        (7, "0.562335145−(ln2)/2≃0.215762nats"),
        (14, "crossoverstudyatdifferenttimescanmissthedependence."),
        (14, "samesingle-devicetableswiththeirexclusiveORastargetaswithanindependentfairtarget."),
        (16, "Greedystillobtainsbothbitswithbudgettwo."),
        (16, "independentflipofprobability3/8."),
        (16, "AllsixgreedyordersstartingwithX4"),
        (16, "12falsealarmsand12missesin64cases."),
        (23, "7.Rustimplementationandcomputationalcost"),
        (24, "Williams-BeerIminPID2comparatorn=128,cardinalityparameter462.266-62.650microseconds"),
        (24, "CategoricalMGWSxPID2averagedn=128,cardinalityparameter4,31jointstates86.329-87.060microseconds"),
        (24, "CategoricalMGWSxPID3averagedn=64,cardinalityparameter2,15jointstates175.488-176.789microseconds"),
        (24, "CategoricalMGWSxPID4averagedn=32,cardinalityparameter2,17jointstates5.5694-5.6064milliseconds"),
        (26, "Thisdoesnotseparatelyminimizeredundancy."),
        (29, "alwaysbuyingloses(ln2)/4.BuyingonlyatH=1gains(ln2)/8"),
        (38, "Measurejointlyorjustifythejointlaw"),
        (40, "SinglereadingsneednotidentifythejointlawMeasuresetstogetherorjustifythemodel"),
    )
    require(len(passages) == 17, "statement inventory")
    for number, passage in passages:
        require(pages[number - 1].count(passage) == 1, f"printed statement differs on page {number}")
    return passages


def rejects(reason, function, *args):
    try:
        function(*args)
    except ValueError as error:
        if str(error) == reason:
            return 1
        raise
    raise ValueError(f"accepted a change that should fail: {reason}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    raw = read(ASSETS / "figure-assets.json")
    require(hashlib.sha256(raw).hexdigest() == MANIFEST, "diagram manifest differs")
    # The builder separately requires exact types, unique fields and the reviewed bytes.
    expected = json.loads(raw)["renderer_observation"]["exporter_sha256"]
    source = read(EXPORTER)
    check_exporter(source, expected)
    pages = extract(args.report, 49)
    rejected = 0
    if args.self_test:
        rejected += rejects("diagram exporter differs", check_exporter, source + b"\n", expected)
    visited = []
    for number, stem, count in DIAGRAMS:
        svg = ET.fromstring(read(ASSETS / f"{stem}.svg"))
        words = [normalize("".join(node.itertext()))
                 for node in svg.iter("{http://www.w3.org/2000/svg}text")]
        diagram, = extract(ASSETS / f"{stem}.pdf", 1)
        page = pages[number - 1]
        match(words, count, diagram, page)
        visited.append((number, len(words)))
        if args.self_test:
            rejected += rejects("SVG label count differs", match, words[1:], count, diagram, page)
            rejected += rejects("diagram text differs from SVG", match, list(reversed(words)), count, diagram, page)
            rejected += rejects("diagram text differs from SVG", match, words, count, diagram[1:], page)
            reason = "report must contain the diagram text once on its page"
            for altered in (page.replace(diagram, diagram[1:]), page + diagram, pages[number]):
                rejected += rejects(reason, match, words, count, diagram, altered)
    require(visited == [(4, 30), (17, 43), (22, 37)], "incomplete diagram comparison")
    passages = statements(pages)
    if args.self_test:
        for number, passage in passages:
            altered = pages.copy()
            altered[number - 1] = altered[number - 1].replace(passage, "", 1)
            rejected += rejects(f"printed statement differs on page {number}", statements, altered)
        for index in (6, 13, 15, 22, 23, 25, 28, 37, 39):
            altered = pages.copy()
            altered[index] = pages[index - 1]
            rejected += rejects(f"printed statement differs on page {index + 1}", statements, altered)
        require(rejected == 45, "incomplete negative controls")
    print(f"Ordered labels in SVG, diagram and report: {visited}, {len(passages)} statements, negative cases: "
          f"{rejected}")


if __name__ == "__main__":
    main()
