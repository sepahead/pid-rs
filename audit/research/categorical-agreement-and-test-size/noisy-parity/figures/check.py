"""Verify the selected drawing and observably reject two plausible inputs before writing any chart."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
FLAGS = ["-I", "-S", "-B"] + (["-O"] if sys.flags.optimize else [])


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cross-toolchain", action="store_true", help="compare exact SVGs and local PDF renders")
    args = parser.parse_args()
    expected = json.loads((STUDY/"expected.json").read_bytes())
    with tempfile.TemporaryDirectory(prefix="categorical-parity-chart-") as directory:
        work = Path(directory)
        prefix = [sys.executable,*FLAGS,str(HERE/"draw.py")]
        correct = work/"valid"
        actual = subprocess.run([*prefix,"--output",str(correct)],capture_output=True,timeout=40)
        require(actual.returncode == 0 and not actual.stderr, "valid chart return")
        if args.cross_toolchain:
            check = runpy.run_path(str(HERE.parents[4] / "scripts/categorical_figure_pdf.py"))
            vector = "counts-and-implications.svg"
            pdf = "counts-and-implications.pdf"
            check["verify_render"](correct / vector, correct / pdf, sha256((HERE / vector).read_bytes()).hexdigest(),
                                   HERE / pdf)
        else:
            for name in ("counts-and-implications.svg", "counts-and-implications.pdf"):
                require((correct/name).read_bytes() == (HERE/name).read_bytes(), "selected artwork identity")
        expected["false_acceptances"].pop()
        altered = work/"missing-nondisplayed-pair.json"
        altered.write_text(json.dumps(expected))
        codec = runpy.run_path(str(STUDY/"check.py"))["original_codec"]()
        rows = list(codec.decode((STUDY/"parity-counts.json").read_bytes()))
        # Vector 111 is accepted by neither displayed rule. Its altered multiplicity
        # leaves the four displayed joint counts and both example rows unchanged.
        key, weight = rows[-1]
        require(key[:3] == (("1",),)*3, "control source identity")
        rows[-1]=(key,weight+1)
        word=work/"different-nondisplayed-cell.json"
        word.write_bytes(codec.encode(tuple(rows)))
        for flag,path,error in (("--result",altered,"exact profiles"),("--word",word,"complete canonical input")):
            missing=work/("no-chart-"+path.stem)
            case=subprocess.run([*prefix,flag,str(path),"--output",str(missing)],capture_output=True,timeout=40)
            require(case.returncode==1 and error in case.stderr.decode() and not missing.exists(),
                    "input must refuse before creating any drawing")
    print("Both selected vector files reproduced; both altered inputs refused before any chart output.")


if __name__=="__main__":
    main()
