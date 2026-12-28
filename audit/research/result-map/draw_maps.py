"""Reproduce the two outlined maps from the text drawings and the statement register."""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from xml.etree import ElementTree as ET

BASE = Path(__file__).resolve().parent
SVG = "{http://www.w3.org/2000/svg}"
ET.register_namespace("", SVG[1:-1])
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
FONTS = BASE.parents[1] / "formal/latex/source-coupling-compression/fonts"
REGULAR = "7134d229b15cdd0827376d8a24f6f531f616eb1b3fecd16e1cf8a86d0bf6bc51"
BOLD = "daccddbe3dd60fe10f6e8a785eda187925da6b611141024dffa43626998dfc7c"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def counts(original, entries):
    """Use column positions in the text source only after checking each topic name."""
    elements = list(ET.fromstring(original).iter(SVG + "text"))
    titles = [node.text for node in elements]
    need(list(entries) == list("ABCDEFGHIJ"), "groups")
    result = original
    total = 0
    for letter, topic in entries.items():
        name = letter + "    " + topic["topic"]
        need(titles.count(name) == 1, name)
        node = elements[titles.index(name) + 1]
        n = len(topic["statements"])
        need(n > 0 and node.text.isdecimal() and node.get("text-anchor") == "end", "count " + name)
        before = f' x="{node.get("x")}" y="{node.get("y")}"'
        lines = [line for line in result.splitlines() if before in line]
        need(len(lines) == 1 and lines[0].endswith(">" + node.text + "</text>"), "placement " + name)
        result = result.replace(lines[0], lines[0].replace(">" + node.text + "<", f">{n}<"))
        total += n
    result, changes = re.subn(r"(?<=>)\d+ named statements", f"{total} named statements", result)
    need(changes == 1, "total")
    return result


def outline(text, folder, executable, config):
    source = ET.fromstring(text)
    need(source.get("viewBox") == "0 0 431 502", "canvas")
    source.set("width", "1150")
    source.set("height", f"{1150*502/431:.2f}")
    source.insert(0, ET.Element(SVG + "rect", x="0", y="0", width="431", height="502", fill="#FFFFFF"))
    request = folder / "plain.svg"
    ET.ElementTree(source).write(request, encoding="unicode")
    env = dict(os.environ, FONTCONFIG_FILE=str(config), PANGOCAIRO_BACKEND="fc")
    run = subprocess.run([executable, "-f", "svg", request], env=env, check=True,
                         capture_output=True, timeout=60)
    need(run.stdout and not run.stderr, "drawing process")
    doc = ET.fromstring(run.stdout)
    doc.set("viewBox", doc.get("viewBox") or f"0 0 {doc.get('width')} {doc.get('height')}")
    for key in ("width", "height", "role", "aria-labelledby"):
        doc.set(key, source.attrib[key])
    for key in ("desc", "title"):
        node = source.find(SVG + key)
        need(node is not None and node.text, "description")
        doc.insert(0, node)
    body = ET.tostring(doc, encoding="unicode")
    result = "<!-- exported figure; regenerate from its source, do not edit by hand -->\n" + body
    return ("\n".join(line.rstrip() for line in result.splitlines()) + "\n").encode()


def generate(bold, entries):
    binary = shutil.which("rsvg-convert")
    need(binary is not None, "rsvg-convert")
    with tempfile.TemporaryDirectory() as work:
        folder = Path(work).resolve()
        target = folder / "fonts"
        target.mkdir()
        for role, path, digest in [("Regular", FONTS / "SourceSansPro-Regular.otf", REGULAR),
                                   ("Bold", bold, BOLD)]:
            data = path.read_bytes()
            need(sha256(data).hexdigest() == digest, role)
            (target / ("SourceSansPro-" + role + ".otf")).write_bytes(data)
        fontconfig = ET.Element("fontconfig")
        ET.SubElement(fontconfig, "dir").text = str(target)
        ET.SubElement(fontconfig, "cachedir").text = str(folder / "cache")
        config = folder / "fonts.conf"
        ET.ElementTree(fontconfig).write(config, encoding="utf-8")
        files = {}
        for stem in ("research-routes", "research-decisions"):
            name = stem + "-source.svg"
            source = (BASE / name).read_text(encoding="utf-8")
            if stem == "research-routes":
                source = counts(source, entries)
            files[name] = source.encode()
            files[stem + ".svg"] = outline(source, folder, binary, config)
        return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bold", type=Path, help="SourceSansPro-Bold.otf from the specified TeX Live installation")
    parser.add_argument("--out", type=Path, help="write the four files to a new directory instead of comparing")
    args = parser.parse_args()
    entries = json.loads((BASE / "topics.json").read_bytes())
    files = generate(args.bold, entries)
    if args.out:
        args.out.mkdir()
    for name, data in files.items():
        if args.out:
            (args.out / name).write_bytes(data)
        else:
            need(data == (BASE / name).read_bytes(), "changed " + name)
        print(sha256(data).hexdigest(), name)


if __name__ == "__main__":
    main()
