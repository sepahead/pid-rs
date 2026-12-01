#!/usr/bin/env python3
"""Reproduce the original and updated column heading with the reviewed open-font renderer."""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import importlib.util
import sys
from pathlib import Path


def main() -> int:
    tools = Path(__file__).resolve().parent
    program = tools / "regenerate-mathematical-results-guide-open-font-figures.py"
    if hashlib.sha256(program.read_bytes()).hexdigest() != "8c45cc8c490db81f84084054549a7654a272abcdaecd897cf7fc80a0439d6d6a":
        raise SystemExit("The original open-font renderer has changed.")
    spec = importlib.util.spec_from_file_location("guide_open_fonts", program)
    if spec is None or spec.loader is None:
        raise SystemExit("Cannot load the original renderer.")
    renderer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(renderer)
    original, = [entry for entry in renderer.FIGURE_SPECS if entry["output"] == "result-evidence-map.pdf"]
    source = tools.parent / original["source"]
    revised = source.with_name("result-evidence-map-readable.svg")
    old_heading = b"FOUNDATIONAL AND FINITE-LAW RESULTS"
    new_heading = b"FOUNDATIONS AND FINITE DISTRIBUTIONS"
    initial = source.read_bytes()
    updated = revised.read_bytes()
    if initial.count(old_heading) != 1 or initial.replace(old_heading, new_heading) != updated:
        raise SystemExit("The SVG differs outside the registered column heading.")
    corrected = dict(original)
    corrected.update(
        source=revised.relative_to(tools.parent).as_posix(),
        source_sha256=hashlib.sha256(updated).hexdigest(),
        output="result-evidence-map-readable.pdf",
    )
    # This module instance belongs only to this command. Both inputs retain the
    # original font, format, two-render and provenance checks.
    renderer.FIGURE_SPECS = (original, corrected)
    args = renderer.parse_arguments(sys.argv[1:])
    with contextlib.redirect_stdout(io.StringIO()):
        result = renderer.main(sys.argv[1:])
    if result:
        return result
    output = Path(args.output_dir)
    receipt = json.loads((output / "open-font-regeneration-receipt.json").read_bytes())
    names = {figure["derivative"] for figure in receipt["figures"]}
    if names != {original["output"], corrected["output"]}:
        raise SystemExit("The returned receipt does not contain precisely the two maps.")
    if (output / original["output"]).read_bytes() != source.with_suffix(".pdf").read_bytes():
        raise SystemExit("This toolchain differs from the original map's canonical renderer.")
    print("Reproduced both maps in two independent font configurations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
