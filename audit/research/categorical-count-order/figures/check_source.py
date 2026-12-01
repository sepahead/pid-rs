"""Reproduce the chart on its selected word and test a different admissible count file."""

import argparse
from contextlib import nullcontext
from hashlib import sha256
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def require(condition, message):
    if not condition:
        raise ValueError(message)


def hash_bytes(data):
    return sha256(data).hexdigest()


def change_one_source(rows):
    old_key = (("0",), ("1",), ("0",), ("3",))
    new_key = (("0",), ("1",), ("1",), ("3",))
    counts = dict(rows)
    require(counts.get(old_key) == 1 and new_key not in counts, "registered positive input change")
    counts[new_key] = counts.pop(old_key)
    return tuple(sorted(counts.items()))


def compare_rules(rows, families):
    decisions = [[any(branch & pattern == branch for branch in family) for pattern in range(8)]
                 for family in families]
    counts = [[0, 0, 0] for _ in families]
    for key, weight in rows:
        pattern = sum((1 << position) for position in range(3) if key[position] == ("0",))
        target = int(key[3][0]) - 1
        for values, accepts in zip(counts, decisions, strict=True):
            if accepts[pattern]:
                values[target] += weight
    wrong = []
    for left in range(len(families)):
        for right in range(len(families)):
            inclusion = all(not first or second for first, second in zip(decisions[left], decisions[right], strict=True))
            observed = all(first <= second for first, second in zip(counts[left], counts[right], strict=True))
            if observed != inclusion:
                wrong.append([left, right])
    return {"conjunction": counts[families.index((3,))], "source_one": counts[families.index((1,))],
            "wrong_ordered_pairs": wrong}


def actual_chart(generator, word, work, must_refuse=False):
    fixture = work / "finite/words/combined.json"
    fixture.parent.mkdir(parents=True)
    fixture.write_bytes(word)
    script = work / "figures/generate.py"
    script.parent.mkdir()
    shutil.copyfile(generator, script)
    flags = ["-I", "-S", "-B"] + (["-O"] if sys.flags.optimize else [])
    output = work / "chart"
    run = subprocess.run([sys.executable, *flags, str(script), "--output-dir", str(output)], capture_output=True)
    if must_refuse:
        require(run.returncode == 1 and not run.stdout and b"ValueError: the chart requires its selected count file" in run.stderr,
                "the actual current generator must refuse the altered source")
        require(not (output / "count-order-chains.svg").exists() and not (output / "count-order-chains.pdf").exists(),
                "a refused source must not leave a derived chart")
        return "selected count file required"
    require(run.returncode == 0 and not run.stdout and not run.stderr, "complete actual chart: " + repr(run.stderr[-400:]))
    svg = (output / "count-order-chains.svg").read_bytes()
    require(b"recover all 324 ordered comparisons" in svg, "scope of the actual chart's description")
    return {"svg": hash_bytes(svg), "pdf": hash_bytes((output / "count-order-chains.pdf").read_bytes())}


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study", type=Path, default=here.parent)
    parser.add_argument("--original-generator", type=Path, default=here / "history/generate-before-source-check.py.source")
    parser.add_argument("--baseline-only", action="store_true", help="exercise the earlier generator without a successor")
    parser.add_argument("--collect-native-charts", type=Path,
                        help="keep all observed SVGs and PDFs for the separate cross-toolchain comparison")
    args = parser.parse_args()
    study = args.study.resolve()
    wire_file = study / "finite/contract/source/wire.py"
    require(hash_bytes(wire_file.read_bytes()) == "de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608", "original wire definitions")
    require(hash_bytes(args.original_generator.read_bytes()) == "58f93253926b3f6c1938d1bde7a36afc72b1778a81e04d3833441ac60367097e", "original figure source")
    wire = runpy.run_path(str(wire_file))
    original = (study / "finite/words/combined.json").read_bytes()
    require(hash_bytes(original) == "56078de1c0d8a693c2e109e4df342e2110f235e361078d513edba8a393144849", "selected canonical file")
    table_bytes = (study / "finite/observed.json").read_bytes()
    require(hash_bytes(table_bytes) == "6cf0fc42736f35418f78abc978441226ac6f1f28712c7d055bbce2f61d2de344", "original 18 labelled rules")
    supplied = json.loads(table_bytes)
    families = [tuple(mask for mask in range(1, 8) if code & (1 << (mask - 1))) for code in supplied["original_literal_family_codes"]]
    rows = wire["decode"](original)
    modified = change_one_source(rows)
    altered = wire["encode"](modified)
    require(wire["decode"](altered) == modified and len(original) == len(altered) == 807, "both words admitted")
    require(len(rows) == len(modified) == 9 and sum(n for _, n in modified) == 9, "nine occupied unit keys")
    before = compare_rules(rows, families)
    after = compare_rules(modified, families)
    for case in (before, after):
        require(case["conjunction"] == [2, 1, 1] and case["source_one"] == [3, 1, 2], "the two plotted series")
    require(not before["wrong_ordered_pairs"] and bool(after["wrong_ordered_pairs"]), "selected succeeds and changed file loses an order decision")
    if args.collect_native_charts is None:
        directory_context = TemporaryDirectory(prefix="count-order-figure-source-")
    else:
        args.collect_native_charts.mkdir()
        directory_context = nullcontext(args.collect_native_charts)
    with directory_context as directory:
        work = Path(directory)
        true_plot = actual_chart(args.original_generator, original, work / "old-selected")
        false_plot = actual_chart(args.original_generator, altered, work / "old-altered")
        formats = ("svg", "pdf") if args.collect_native_charts is None else ("svg",)
        require(false_plot != true_plot and all(
            true_plot[fmt] == hash_bytes((study / ("figures/count-order-chains." + fmt)).read_bytes())
            for fmt in formats), "original correct chart and distinct, misleading altered chart")
        output = {"selected_word": hash_bytes(original), "altered_word": hash_bytes(altered), "observations_per_word": 9,
                  "bytes_per_word": 807, "comparisons_per_word": 324, "selected": before, "altered": after,
                  "original_chart_on_selected": true_plot, "original_chart_on_altered": false_plot}
        if not args.baseline_only:
            require((study / "figures/history/altered-word.json").read_bytes() == altered, "retained actual canonical contrast")
            current = study / "figures/generate.py"
            require(actual_chart(current, original, work / "new-selected") == true_plot, "both correct printed chart files unchanged")
            output["current_altered_source"] = actual_chart(current, altered, work / "new-altered", must_refuse=True)
        print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
