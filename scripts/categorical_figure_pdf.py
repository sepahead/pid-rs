"""Check a categorical figure against its exact SVG and a fresh native render."""
from hashlib import sha256
import os
import re
import subprocess
import unicodedata


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(data):
    return sha256(data).hexdigest()


def page_properties(path):
    metadata = subprocess.check_output(["pdfinfo", path], text=True, env={**os.environ, "LC_ALL": "C"})
    fields = dict(line.split(":", 1) for line in metadata.splitlines() if ":" in line)
    require(fields["Pages"].strip() == "1" and fields["Encrypted"].strip() == "no" and
            fields["JavaScript"].strip() == "no", "expected one readable chart page")
    size = re.fullmatch(r"\s*([0-9.]+) x ([0-9.]+) pts(?: \(.*\))?\s*", fields["Page size"])
    require(size is not None, "page dimensions in points")
    raw = subprocess.check_output(["pdftotext", "-raw", path, "-"], text=True)
    words = "".join(unicodedata.normalize("NFKC", raw).split())
    require(bool(words), "chart has no searchable labels")
    return (float(size[1]), float(size[2]), int(fields["Page rot"].strip())), words


def verify_render(svg, pdf, expected_svg, published_pdf=None):
    """Verify exact vector source and an independent render using this host's renderer."""
    vector = svg.read_bytes()
    require(digest(vector) == expected_svg, "unexpected SVG contents")
    env = {**os.environ, "SOURCE_DATE_EPOCH": "1795651200", "LC_ALL": "C", "TZ": "UTC"}
    repeated = subprocess.check_output(["rsvg-convert", "--format", "pdf"], input=vector, env=env)
    actual = pdf.read_bytes()
    require(actual == repeated, "PDF differs from a fresh render of the checked SVG")
    properties = page_properties(pdf)
    if published_pdf is not None:
        require(page_properties(published_pdf) == properties, "published and native chart labels or page differ")
    return digest(actual)
