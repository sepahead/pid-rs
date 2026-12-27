#!/usr/bin/env python3
"""Compare installed PDFs with reader records before registering a native build.

This uses the producers' readers. It does not run TeX or make a claim about a
fresh build, scientific interpretation or an independent PDF implementation.
"""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BAD_BOX = {
    "full": "3f189c2537933b89af978051ca1d4c825eebd7fba0760f41a25571d546f33e27",
    "overview": "2e50b752979fdeacf48eba134c3c9f3c7ec54a9fa3ed5242975dffc71f2794ff",
}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def read_script(name):
    return runpy.run_path(str(HERE / (name + ".py")))


def compare(actual, expected, label):
    # The parser rejects duplicate keys and nonfinite numbers. The result
    # reader compares JSON types as well as values, including boolean vs int.
    results["equal"](actual, expected, label)


def reject(actual, expected, label):
    try:
        compare(actual, expected, label)
    except ValueError as exc:
        if str(exc) != label:
            raise
    else:
        raise ValueError("missed alteration in " + label)


def extract(program, tools, pdf, *args):
    leaf = shutil.which(program)
    require(leaf, "missing " + program)
    exe = Path(leaf).resolve(strict=True)
    spec = tools[program]
    require(exe.name == spec["expected_target_leaf"], "wrong tool " + program)
    inputs["compare"](program, {k: spec[k] for k in ("bytes", "sha256")}, exe.read_bytes())
    # Give all readers the same bytes. Capture stdout without rewriting text.
    streams = ["-", "-"] if program == "pdftotext" else ["-"]
    proc = subprocess.run([str(exe), *args, *streams], input=pdf, capture_output=True,
                          timeout=60, check=True)
    require(proc.stdout.strip() and not proc.stderr, "empty or noisy " + program)
    return proc.stdout


def notes(pypdf):
    counts = [0, 0, 0]
    for name in ("mgw-derivative-notes-pdf", "embodied-sensor-pdfs"):
        m = read_script("build-" + name)
        native = inputs["read"](m["NATIVE"])
        require(sha256(native).hexdigest() == m["NATIVE_SHA256"], "tool list")
        tools = results["parse"](native)["tools"]
        records = results["parse"](inputs["read"](m["MANIFEST"]))["outputs"]
        require(m["OUTPUTS"].keys() == records.keys(), "report names")
        for kind, stem in m["OUTPUTS"].items():
            pdf = inputs["read"]("output/pdf/" + stem + ".pdf")
            inputs["compare"](stem, records[kind]["pdf"], pdf)
            layout = extract("pdftotext", tools, pdf, "-layout")
            boxes = extract("pdftotext", tools, pdf, "-bbox")
            fonts = extract("pdffonts", tools, pdf).decode("utf-8")
            observed = m["observe_pdf"](pypdf, pdf, layout, boxes, fonts)
            reference = records[kind]["observation"]
            compare(observed, reference, stem)
            counts[0] += 1
            counts[1] += observed["pages"]
            for field, value in (("pages", float(reference["pages"])),
                                 ("poppler_layout_sha256", ""),
                                 ("poppler_bbox_sha256", BAD_BOX.get(kind, "0" * 64))):
                reject(observed, {**reference, field: value}, stem)
                counts[2] += 1
            reject(observed, {k: v for k, v in reference.items() if k != "headings"}, stem)
            counts[2] += 1
    require(counts == [4, 52, 16], "incomplete sensor or derivative checks")


def bias(pypdf):
    m = read_script("build-prefix-mgw-bias-pdf")
    profile = results["parse"](inputs["read"](m["NATIVE_PROFILE"]))
    nav = results["parse"](inputs["read"](m["ASSETS"] + "navigation-v4.json"))
    retained = results["parse"](inputs["read"](m["ASSETS"] + "controls/full-reader-v5.json"))
    outputs = results["parse"](inputs["read"](m["MANIFEST"]))["outputs"]
    require(set(outputs) == {"full", "summary"}, "incomplete bias edition list")
    pages, checks = 0, 0
    for kind, expected in outputs.items():
        name = "bias " + kind
        pdf = inputs["read"](expected["path"])
        m["check_entry"](pdf, expected, name)
        layout = extract("pdftotext", profile["tools"], pdf, "-layout")
        box = extract("pdftotext", profile["tools"], pdf, "-bbox")
        if kind == "full":
            for suffix, raw in (("layout.txt", layout), ("words.xhtml.txt", box)):
                require(raw == inputs["read"](m["ASSETS"] + "controls/full-v4." + suffix),
                        "changed Poppler " + suffix)
        actual = m["pdf_observation"](pypdf, pdf, kind, expected, nav, box, layout.decode())
        reference = expected["observation"]
        compare(actual, reference, name)
        pages += actual["pages"]
        if kind == "full":
            m["retained_text"](retained["pages"], expected)
            inputs["reader_identity"](sha256(pdf).hexdigest(), retained, nav)
        for key in ("first_page_fit", "pages", "headings", "objects_observed", "https_uris",
                    "pypdf_text_sha256", "poppler_bbox_sha256", "poppler_layout_sha256"):
            reject(actual, {**reference, key: None}, name)
            checks += 1
    require(pages == 15 and checks == 16, "incomplete bias coverage")


def coupling(m, pypdf):
    raw = inputs["read"](m["PDF"])
    inputs["compare"](m["PDF"], m["PDF_PIN"], raw)
    writer = pypdf.PdfWriter(clone_from=BytesIO(raw))
    writer.pdf_header = "%PDF-1.7"
    output = BytesIO()
    writer.write(output)
    cases = results["profile"]()["controls"]["source_coupling"]
    for title, payload, old in (
        ("real selected PDF semantics", raw, 3759),
        ("clean writer round trip", output.getvalue(), 3751),
    ):
        (expected,) = [data for label, status, data in cases if label == title and status == "positive"]
        actual = m["validate_pdf"](payload)
        compare(actual, expected, title)
        for nodes in (old, float(expected["nodes"]), True):
            reject(actual, {**expected, "nodes": nodes}, title)


if __name__ == "__main__":
    require(len(sys.argv) == 1, "no arguments expected")
    inputs = read_script("check-native-report-inputs")
    results = read_script("check-native-report-results")
    inputs["check"]()
    inputs["publication_tables"]()
    inputs["bindings"]()
    producer = read_script("build-source-coupling-compression-pdf")
    admitted = producer["parser_identity"]()
    import pypdf

    notes(pypdf)
    bias(pypdf)
    coupling(producer, pypdf)
    producer["recheck_parser"](admitted)
    print("Read six reports (67 pages) and the source-coupling PDF before and after a writer copy."
          " Rejected 38 alterations. No native build ran.")
