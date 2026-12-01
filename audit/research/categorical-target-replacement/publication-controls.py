"""Reject four changes to the actual data, figure and printed input before typesetting."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

STUDY = Path(__file__).resolve().parent
TEX = Path("audit/formal/latex/categorical-target-replacement")
REL = Path("audit/research/categorical-target-replacement")

def check(case, assets, root):
    site = root / case
    science = site / REL
    shutil.copytree(STUDY, science)
    shutil.copytree(STUDY.parents[2] / TEX, site / TEX)
    figures = science / "figures"
    flags = ["-I", "-S", "-B", *(["-O"] if sys.flags.optimize else [])]
    figure = [sys.executable, *flags, str(figures / "generate.py"),
              "--assets-root", str(assets), "--output-dir", str(site / "figure")]
    build = [sys.executable, *flags, str(science / "build.py"),
             "--assets-root", str(assets), "--output", str(site / "report.pdf")]
    if case == "wrong-result":
        shutil.copyfile(science / "adverse/delay-equality.json", science / "profiles.json")
        args, message = figure, "complete selected result"
    elif case == "wrong-data":
        shutil.copyfile(science / "adverse/different-row.json", science / "nine-rows.json")
        args, message = figure, "different input table"
    elif case == "wrong-svg":
        path = figures / "replacement-thresholds.svg"
        original = path.read_text(encoding="utf-8")
        if "60" not in original:
            raise ValueError("missing original diagram label")
        path.write_text(original.replace(">60<", ">59<"), encoding="utf-8")
        args, message = build, "data-derived source: replacement-thresholds.svg"
    elif case == "wrong-printed-figure":
        (figures / "replacement-thresholds.pdf").write_bytes(
            (assets / "output/pdf/mathematical-results-guide-current.pdf").read_bytes()
        )
        args, message = build, "data-derived source: replacement-thresholds.pdf"
    else:
        raise ValueError(case)
    run = subprocess.run(args, capture_output=True, timeout=60)
    if run.returncode == 0 or message not in run.stderr.decode(errors="replace") or (site / "report.pdf").exists():
        raise ValueError(f"expected a refusal for {case}: {run.returncode}")
    print(case, message)

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--assets-root", type=Path, default=STUDY.parents[2])
    args = cli.parse_args()
    with TemporaryDirectory(prefix="categorical-replacement-controls-") as temporary:
        for case in ("wrong-result", "wrong-data", "wrong-svg", "wrong-printed-figure"):
            check(case, args.assets_root.resolve(), Path(temporary))

if __name__ == "__main__":
    main()
