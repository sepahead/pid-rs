"""Read the reviewed bytes, author and first page of a public research report."""
import argparse
import hashlib
import sys
import os
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import current_guide
AUTHOR = "Sepehr Mahmoudian"


# Metadata title and page count, zero-based position among nonempty lines,
# and the complete printed byline in Poppler layout text.
REPORTS = {
    'independent-label-shared-exclusions': (
        'How an independent label changes shared information', '7', 4,
        'Sepehr Mahmoudian 27 November 2026'),
    'signed-motion-marginal-envelopes': (
        'What motion counts determine about information reallocation', '8', 4,
        'Sepehr Mahmoudian 27 November 2026'),
    'recorded-light-and-motion': (
        'What a recorded light level adds to a motion comparison', '6', 4,
        'Sepehr Mahmoudian 27 November 2026'),
    'mathematical-foundations-reader': (
        'Mathematical foundations of shared exclusions', '33', 4,
        'Sepehr Mahmoudian Revised 27 December 2026'),
    'categorical-agreement-noisy-parity': (
        'When two source rules give the same target distribution', '4', 4,
        'Sepehr Mahmoudian 26 November 2026'),
    'angular-four-moment-radius': (
        'Four even moments for an angular information atom', '6', 4,
        'Sepehr Mahmoudian 23 November 2026'),
    'angular-truncation-extremum': (
        'The worst direction for an angular information atom', '8', 4,
        'Sepehr Mahmoudian 24 November 2026'),
    'angular-unit-boundary': (
        'Angular information at a zero of the population density', '9', 4,
        'Sepehr Mahmoudian 24 November 2026'),
    'robot-wrist-slope-signs': (
        'Two axial trends and five robot outcomes', '9', 3,
        'Sepehr Mahmoudian 24 November 2026 Revised 26 November 2026'),
    'angular-quadrature-grid': (
        'A finite grid check for angular information', '5', 3,
        'Sepehr Mahmoudian 24 November 2026'),
    'angular-ray-monotonicity': (
        'When four angular moments suffice', '11', 3,
        'Sepehr Mahmoudian 25 November 2026'),
    'categorical-state-token': (
        'Reading quoted categorical state tokens', '5', 3,
        'Sepehr Mahmoudian 24 November 2026'),
    'strict-neighbour-count-geometry': (
        'Which strict neighbour counts can occur?', '10', 3,
        'Sepehr Mahmoudian 25 November 2026'),
    'nested-categorical-sources': (
        'Information from three nested source partitions', '10', 4,
        'Sepehr Mahmoudian 25 November 2026'),
    'signed-log-certificate-enclosure': (
        'Signed logarithm enclosures for finite categorical information', '17', 4,
        'Sepehr Mahmoudian 30 November 2026'),
    'dendritic-stimulus-resolution': (
        "Does one more recorded stimulus bit help predict a neuron's response?", '11', 4,
        'Sepehr Mahmoudian 26 November 2026'),
    'categorical-third-source-budget-sharpness': (
        'When a third-source information bound is attained', '11', 4,
        'Sepehr Mahmoudian 27 December 2026'),
    'robot-wrist-copied-target': (
        'When a robot wrist signal is also the target', '6', 3,
        'Sepehr Mahmoudian 27 December 2026'),
    'categorical-state-arrays': (
        'Where does a categorical state end?', '5', 3,
        'Sepehr Mahmoudian 25 November 2026'),
    'categorical-whole-count-input': (
        'When do two count tables have the same bytes?', '6', 4,
        'Sepehr Mahmoudian 26 November 2026'),
    'categorical-counted-events': (
        'Which observations belong to a shared source event?', '8', 4,
        'Sepehr Mahmoudian 26 November 2026'),
    'categorical-count-order': (
        'How do 18 source rules compare on one count file?', '11', 4,
        'Sepehr Mahmoudian 26 November 2026'),
    'categorical-target-replacement': (
        'When does replacing a target label change a source-rule comparison?', '8', 4,
        'Sepehr Mahmoudian 26 November 2026'),
    'independent-categorical-order': (
        'Independent distributions that test source-event inclusion', '12', 4,
        'Sepehr Mahmoudian 26 November 2026, revised 21 December 2026'),
    'categorical-decoded-inversion': (
        'Exact information products from a three-source count file', '14', 4,
        'Sepehr Mahmoudian 26 November 2026; revised 26 December 2026'),
    'categorical-decoded-product-checks': (
        'Two calculations of the three-source categorical products', '4', 4,
        'Sepehr Mahmoudian 26 November 2026'),
    'categorical-agreement-and-test-size': (
        'What a source match can identify', '7', 3,
        'Sepehr Mahmoudian 26 November 2026'),
}


def check_fields(study, fields, first_page):
    title, pages, index, line = REPORTS[study]
    expected = {"Author": AUTHOR, "Title": title, "Pages": pages,
                "Page size": "595.276 x 841.89 pts (A4)", "Encrypted": "no", "JavaScript": "no"}
    for key, value in expected.items():
        if fields.get(key) != value:
            raise ValueError(f"unexpected metadata {key}")
    lines = [" ".join(row.split()) for row in first_page.splitlines() if row.strip()]
    if len(lines) <= index or lines[index] != line or not line.startswith(AUTHOR + " "):
        raise ValueError("unexpected first-page byline")
    heading = " ".join(lines[1:index]).replace("’", "'")
    if not heading.startswith(title + " "):
        raise ValueError("unexpected first-page title")


def check(study):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", study):
        raise ValueError("a single research report name is required")
    if study not in REPORTS:
        raise ValueError("report outside this review")
    name = f"output/pdf/{study}.pdf"
    original = ROOT / name
    inputs = current_guide.read()["inputs"]
    if original.is_symlink() or not original.is_file():
        raise ValueError(f"the report must be a regular file: {name}")
    digest = hashlib.sha256(original.read_bytes()).hexdigest()
    if inputs.get(name) != digest:
        raise ValueError(f"the report differs from the reviewed edition: {name}")
    env = {**os.environ, "LC_ALL": "C"}
    metadata = subprocess.run(["pdfinfo", original], check=True, capture_output=True,
                              text=True, env=env).stdout
    fields = {}
    for line in metadata.splitlines():
        key, separator, value = line.partition(":")
        if separator:
            fields[key] = value.strip()
    page = subprocess.run(["pdftotext", "-layout", "-f", "1", "-l", "1", "-enc", "UTF-8",
                           original, "-"], check=True, capture_output=True, text=True,
                          env=env).stdout
    check_fields(study, fields, page)
    print(f"Verified committed bytes, selected metadata and extracted title and byline for {study}.")


def self_test():
    current_guide.self_test()
    if len(REPORTS) != 27:
        raise ValueError("expected 27 reviewed reports")
    study = "strict-neighbour-count-geometry"
    title, pages, _, byline = REPORTS[study]
    good = {"Author": AUTHOR, "Title": title, "Pages": pages, "Page size": "595.276 x 841.89 pts (A4)",
            "Encrypted": "no", "JavaScript": "no"}
    text = f"Series\n{title}\nScope\n{byline}\nQuestion"
    check_fields(study, good, text)

    def reject(fields, first_page, reason):
        try:
            check_fields(study, fields, first_page)
        except ValueError as exc:
            if str(exc) != reason:
                raise
            return
        raise RuntimeError(f"accepted error in {reason}")

    for key, value in (("Author", "Unknown"), ("Title", ""), ("Title", "Wrong report"),
                       ("Pages", "0"), ("Pages", "two"), ("Pages", "1"),
                       ("Page size", "1 x 1"), ("Page size", "1 x 1 (A4)"),
                       ("Encrypted", "yes"), ("JavaScript", "yes")):
        reject(good | {key: value}, text, "unexpected metadata " + key)
    for wrong in ("", AUTHOR + "son", "Acknowledgement to " + AUTHOR,
                  "Another author\nThanks to " + AUTHOR, "Other\n" + byline):
        reject(good, text.replace(byline, wrong), "unexpected first-page byline")
    reject(good, text.replace(title, "Another report"), "unexpected first-page title")
    print("Rejected 16 report metadata, byline and title changes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group(required=True)
    options.add_argument("--study")
    options.add_argument("--self-test", action="store_true")
    options.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif args.all:
        if len(REPORTS) != 27:
            raise ValueError("expected all 27 reports")
        for name in REPORTS:
            check(name)
    else:
        check(args.study)
