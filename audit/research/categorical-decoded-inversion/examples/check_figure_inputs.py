"""Test the four-input figure against altered count bytes, a changed numerator and a stale output."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile


STUDY = Path(__file__).resolve().parents[1]
FLAGS = ["-I", "-S", "-B"] + (["-O"] if sys.flags.optimize else [])


def check(condition, message):
    if not condition:
        raise ValueError(message)


def refuse(command, reason):
    out = subprocess.run(command, capture_output=True, check=False)
    check(out.returncode != 0 and reason.encode() in out.stderr, reason)
    return reason


def main():
    rows = []
    with tempfile.TemporaryDirectory(prefix="count-product-controls-") as directory:
        root = Path(directory)
        example = root / "examples"
        shutil.copytree(STUDY / "examples", example)
        prerequisite = root / "stock" / "prerequisite"
        prerequisite.mkdir(parents=True)
        shutil.copyfile(STUDY / "stock/prerequisite/RegistryData.lean", prerequisite / "RegistryData.lean")
        cli = [sys.executable, *FLAGS, str(STUDY / "figures/generate.py"), "--study", str(root),
               "--output", str(root / "output")]
        source = example / "uneven.json"
        original = source.read_bytes()
        altered = original.replace(b'"count":"2"', b'"count":"3"')
        decode = runpy.run_path(str(example / "wire.py"))["decode"]
        check(sum(n for _, n in decode(altered)) == 4, "changed file is still a canonical four-observation file")
        source.write_bytes(altered)
        rows.append({"change": "2 observations at 000 become 3", "changed_file": sha256(altered).hexdigest(),
                     "native_reader_count": 4, "refusal": refuse(cli, "wrong selected input uneven")})
        source.write_bytes(original)
        checked = example / "checked.json"
        before = checked.read_bytes()
        obj = json.loads(before)
        check(Fraction(obj["negative"]["products"][100]) == Fraction(9, 16), "named signed negative atom")
        obj["negative"]["products"][100] = "16/9"
        checked.write_text(json.dumps(obj, sort_keys=True, indent=2) + "\n")
        rows.append({"change": "reciprocal at the unplotted signed atom", "refusal": refuse(
            cli, "the 432 checked, source-labeled products have changed")})
        checked.write_bytes(before)
        process = subprocess.run(cli, capture_output=True)
        check(process.returncode == 0, process.stderr)
        for path in (root / "output").glob("count-products.*"):
            check(path.read_bytes() == (STUDY / "figures" / path.name).read_bytes(), path.name)
        check({p.name for p in (root / "output").iterdir()} == {"count-products.svg", "count-products.pdf"},
              "both source-selected vector streams")
        print(json.dumps({"controls": rows, "selected_plot_recovered": True}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
