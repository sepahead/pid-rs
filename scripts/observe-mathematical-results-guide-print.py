#!/usr/bin/env python3
"""Record the two original builds of the November foundation guide."""
from __future__ import annotations

import argparse
from contextlib import ExitStack
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
JOB = "mathematical-results-guide"
CANONICAL = ROOT / "output/pdf" / (JOB + ".pdf")
BUILD = SCRIPTS / ("build-" + JOB + "-pdf.sh")
STRUCTURE = SCRIPTS / ("check-" + JOB + "-pdf-structure-v6.py")
IDS = SCRIPTS / ("check-" + JOB + "-pdf-id-variance.py")
STAGED = {
    "pandoc.tex": "repository/" + JOB + ".raw.tex",
    "projected.tex": "repository/" + JOB + ".projected.tex",
    "normalized.tex": "repository/" + JOB + ".tex",
    "pass-4.log": "build/pass-4.log",
    "diagnostics.json": "build/diagnostics.json",
    "native.pdf": "build/" + JOB + ".pdf",
}
MAX_MEMBER = 16 * 1024 * 1024

def require(condition, message):
    if not condition:
        raise ValueError(message)

def checksum(data):
    return sha256(data).hexdigest()

def write_json(path, value):
    with path.open("x", encoding="utf-8") as output:
        json.dump(value, output, indent=2, sort_keys=True)
        output.write("\n")

def module_at(path):
    name = path.stem.replace("-", "_")
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load " + path.name)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

def collect_open_files(scratch, opened, handles):
    roots = list(scratch.glob("pid-rs-mathematical-results-guide-pdf.*"))
    require(len(roots) <= 1, "Expected one original build directory")
    if not roots:
        return
    root = roots[0]
    require(root.is_dir() and root.resolve() == root, "Expected the original build directory")
    for label in ("first", "second"):
        base = root / label
        for member, rel in STAGED.items():
            key = label + "-" + member
            if key in opened:
                continue
            path = base / rel
            if member == "native.pdf" and not (base / STAGED["pass-4.log"]).is_file():
                continue
            if not path.exists():
                continue
            require(path.resolve() == path, "Noncanonical build file " + key)
            try:
                fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
            except FileNotFoundError:
                continue
            stream = handles.enter_context(os.fdopen(fd, "rb"))
            info = os.fstat(stream.fileno())
            require(stat.S_ISREG(info.st_mode), "Expected a regular build file for " + key)
            opened[key] = stream

def run_producer(out, scratch):
    opened = {}
    environment = dict(os.environ, PID_RS_PDF_TMPDIR=str(scratch))
    with ExitStack() as handles:
        standard = handles.enter_context((out / "build.stdout").open("xb"))
        diagnostic = handles.enter_context((out / "build.stderr").open("xb"))
        producer = subprocess.Popen(
            ["bash", "--noprofile", "--norc", str(BUILD), "--cross-toolchain", str(out / "published.pdf")],
            cwd=ROOT, env=environment, stdout=standard, stderr=diagnostic,
        )
        try:
            while producer.poll() is None:
                collect_open_files(scratch, opened, handles)
                time.sleep(0.015)
            collect_open_files(scratch, opened, handles)
        finally:
            if producer.poll() is None:
                producer.terminate()
                producer.wait()
        write_json(out / "producer.json", {"exit": producer.returncode})
        for key, stream in opened.items():
            size = os.fstat(stream.fileno()).st_size
            require(0 < size <= MAX_MEMBER, "Unexpected output size for " + key)
            stream.seek(0)
            body = stream.read(MAX_MEMBER + 1)
            require(len(body) == size, "Incomplete producer file " + key)
            with (out / key).open("xb") as dest:
                dest.write(body)
    require(producer.returncode == 0, "The original publication builder failed")
    require(set(opened) == {label + "-" + name for label in ("first","second") for name in STAGED},
            "Incomplete original build artifacts")

def normalized_text(pdf):
    result = subprocess.run(
        ["pdftotext", "-enc", "UTF-8", "-layout", str(pdf), "-"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
    )
    require(not result.stderr, "A layout diagnostic was emitted for " + pdf.name)
    return result.stdout

def font_rows(pdf):
    result = subprocess.run(["pdffonts", str(pdf)], capture_output=True, check=True)
    require(not result.stderr, "A font diagnostic was emitted for " + pdf.name)
    return result.stdout

def require_equal(left, right, role):
    require(left == right, "Unequal " + role)

def compare_native(first, second, normalized, print_bytes):
    require_equal(first, print_bytes, "published and first native PDF")
    n1, id1, _ = normalized(first, "first")
    n2, id2, _ = normalized(second, "second")
    require_equal(n1, n2, "strict trailer-ID projections")
    return n1, [id1, id2]

def read_structure(first, second, canonical, validate):
    reports = [validate(data, enforce_manifest_digests=True) for data in (first, second, canonical)]
    require_equal(reports[0], reports[1], "two native navigation and structure records")
    require_equal(reports[0], reports[2], "canonical and native navigation and structure records")
    return reports[0]

def check_substitution_controls(data, normalized, validate):
    # Two older real reports, a changed repeated PDF, and a lost physical page
    # must fail their respective relations.
    stale = (ROOT / "audit/evidence/mathematical-results-guide-pandoc-3.10.2-ubuntu-24.04-texlive-2023-hosted-raw-v5.pdf").read_bytes()
    simple = (ROOT / "output/pdf/categorical-state-token.pdf").read_bytes()
    controls = [
        ("stale-edition", lambda: validate(stale, enforce_manifest_digests=True)),
        ("other-publication", lambda: validate(simple, enforce_manifest_digests=True)),
        ("wrong-produced-file", lambda: compare_native(data, data, normalized, simple)),
        ("different-repeated-edition", lambda: compare_native(data, stale, normalized, data)),
        ("incomplete-print", lambda: normalized(data[:len(data)//2], "incomplete")),
    ]
    expected = {
        "stale-edition": ("PdfStructureError", "expected 1274 structure elements"),
        "other-publication": ("PdfStructureError", "catalog dictionary keys changed"),
        "wrong-produced-file": ("ValueError", "Unequal published and first native PDF"),
        "different-repeated-edition": ("ValueError", "Unequal strict trailer-ID projections"),
        "incomplete-print": ("SystemExit", "does not contain exactly one strict trailer /ID"),
    }
    rejected = []
    for label, operation in controls:
        try:
            operation()
        except (Exception, SystemExit) as error:
            kind, diagnostic = expected[label]
            require(type(error).__name__ == kind and diagnostic in str(error),
                    "Unexpected reason for " + label + ": " + str(error))
            rejected.append({"case": label, "reason": type(error).__name__, "detail": str(error)})
        else:
            raise ValueError("Unexpected acceptance: " + label)
    return rejected

def summarize(out):
    normalizer = module_at(IDS).erase_strict_id
    validate = module_at(STRUCTURE).validate_bytes
    first = (out / "first-native.pdf").read_bytes()
    second = (out / "second-native.pdf").read_bytes()
    canonical = CANONICAL.read_bytes()
    projected, ids = compare_native(first, second, normalizer, (out / "published.pdf").read_bytes())
    with (out / "strict-id-normalized.pdf").open("xb") as handle:
        handle.write(projected)
    report = read_structure(first, second, canonical, validate)
    for name, rows in (("targets.txt", report.targets), ("navigation.txt", report.navigation),
                       ("structure.txt", report.structure_manifest)):
        (out / name).write_text("\n".join(rows) + "\n", encoding="utf-8")
    texts = [normalized_text(p) for p in (out/"first-native.pdf", out/"second-native.pdf", CANONICAL)]
    require(texts[0] == texts[1] == texts[2], "The canonical or repeated page text differs")
    (out/"page-layout.txt").write_bytes(texts[0])
    fonts = [font_rows(out / (label + "-native.pdf")) for label in ("first", "second")]
    require_equal(fonts[0], fonts[1], "two native font tables")
    (out/"native-fonts.txt").write_bytes(fonts[0])
    # The two source projections and the checked, de-duplicated diagnostics
    # are deterministic. Logs retain native build paths and other provenance.
    diagnostics = []
    for label in ("first", "second"):
        diagnostic = json.loads((out / (label+"-diagnostics.json")).read_bytes())
        require_equal(diagnostic.pop("log_sha256"), checksum((out / (label+"-pass-4.log")).read_bytes()),
                      label + " diagnostic and its own final native log")
        require_equal(diagnostic["tex_sha256"], checksum((out / (label+"-normalized.tex")).read_bytes()),
                      label + " diagnostic and its normalized input")
        diagnostics.append(diagnostic)
    require_equal(diagnostics[0], diagnostics[1], "two complete reviewed warning records")
    for key in ("pandoc.tex","projected.tex","normalized.tex"):
        require_equal((out / ("first-"+key)).read_bytes(), (out / ("second-"+key)).read_bytes(), "repeated "+key)
    negative = check_substitution_controls(first, normalizer, validate)
    record = {
        "format": "mathematical-results-guide-native-measurement-v1",
        "scope": "Two original source builds and their native records.",
        "head": subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
        "source": {str(path.relative_to(ROOT)):checksum(path.read_bytes()) for path in
                   (ROOT/"MATHEMATICAL_RESULTS_GUIDE.md", BUILD, STRUCTURE, IDS, CANONICAL, Path(__file__).resolve())},
        "strict_trailer_ids": ids, "navigation":report.navigation_sha256,
        "structure":report.structure_sha256, "controls":negative,
        "members":{p.name:{"bytes":p.stat().st_size,"sha256":checksum(p.read_bytes())} for p in sorted(out.iterdir())},
    }
    write_json(out/"MEASUREMENT.json",record)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="A new directory outside the source checkout.")
    args = parser.parse_args()
    out = args.destination.absolute()
    require(not out.is_relative_to(ROOT) and out.parent.resolve() == out.parent,
            "Use a physical directory outside the checkout")
    out.mkdir(mode=0o700)
    with tempfile.TemporaryDirectory(prefix="foundation-printer-") as tmp:
        scratch = Path(tmp).resolve()
        run_producer(out, scratch)
    summarize(out)

if __name__ == "__main__":
    main()
