"""Compare numeric chart records and locally rendered PDF identities."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import runpy

render = runpy.run_path(str(Path(__file__).with_name("categorical_figure_pdf.py")))
verify_render = render["verify_render"]
require = render["require"]
digest = render["digest"]


def read_record(path):
    def unique(pairs):
        values = {}
        for key, value in pairs:
            require(key not in values, "duplicate chart-record field")
            values[key] = value
        return values

    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def check_record(kind, expected_file, observed_file, work, committed):
    expected = read_record(expected_file)
    observed = read_record(observed_file)
    # Only the named PDF byte digests vary between renderers. Each new value must match
    # a second conversion of the exact archived SVG. All other fields compare directly.
    native = deepcopy(expected)
    if kind == "source":
        cases = [(native["original_chart_on_selected"], work / "old-selected/chart", True),
                 (native["original_chart_on_altered"], work / "old-altered/chart", False)]
        svg_key, pdf_key = "svg", "pdf"
    else:
        cases = [(record["generated"], work / name / "image", name == "original")
                 for name, record in native.items() if record["generated"]]
        svg_key, pdf_key = "count-order-chains.svg", "count-order-chains.pdf"
    for pair, location, selected in cases:
        require(set(pair) == {svg_key, pdf_key}, "expected one SVG and one PDF identity")
        if selected:
            require(digest(committed.read_bytes()) == pair[pdf_key], "published PDF identity")
        pair[pdf_key] = verify_render(location / "count-order-chains.svg",
                                      location / "count-order-chains.pdf", pair[svg_key],
                                      committed if selected else None)
    if kind == "source":
        selected = native["original_chart_on_selected"]
        require(verify_render(work / "new-selected/chart/count-order-chains.svg",
                              work / "new-selected/chart/count-order-chains.pdf",
                              selected[svg_key], committed) == selected[pdf_key],
                "current and former generators differ on the selected input")
    require(json.dumps(native, sort_keys=True, allow_nan=False) == json.dumps(observed, sort_keys=True, allow_nan=False),
            "scientific values, rejections, SVGs or measured PDF digests differ")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("source", "independent"))
    parser.add_argument("expected", type=Path)
    parser.add_argument("observed", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("committed", type=Path)
    args = parser.parse_args()
    check_record(args.kind, args.expected, args.observed, args.work, args.committed)
    print("All recorded fields match. Each native PDF reproduces from its exact SVG on this host.")
