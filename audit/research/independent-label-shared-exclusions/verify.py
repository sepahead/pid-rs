"""Exercise the real count-record, drawing and native PDF-version refusals."""

import argparse
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent


def load_build():
    spec = importlib.util.spec_from_file_location("study_build", HERE / "build.py")
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def require(flag, message):
    if not flag:
        raise ValueError(message)


def checked(command, expected, marker):
    proc = subprocess.run(command, capture_output=True)
    require(proc.returncode == expected and marker in proc.stdout + proc.stderr,
            f"unexpected outcome for {command[-2:]}: {proc.returncode}")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    flags = (["-O"] if sys.flags.optimize else []) + ["-I", "-S", "-B"]
    python = [sys.executable, *flags]
    original = json.loads((HERE / "results.json").read_bytes())
    refusals = []
    with tempfile.TemporaryDirectory(prefix="independent-label-controls-") as tmp:
        test = Path(tmp)
        for name in ("check.py", "draw.py", "results.json"):
            shutil.copyfile(HERE / name, test / name)
        checked(python + [str(test / "check.py"), "--self-test"], 0, b"pairwise-only label")
        for name in ("wrong coefficient", "unit in place of positive product",
                     "missing case", "altered nested split", "pairwise claim"):
            obj = deepcopy(original)
            case = next(x for x in obj["cases"] if x["table"] == [[1, 0], [0, 1]])
            if name == "wrong coefficient":
                case["coefficients"]["lower_s2"] = "0"
            elif name == "unit in place of positive product":
                case["products"]["unique_r"] = "1"
            elif name == "missing case":
                obj["cases"].pop()
            elif name == "altered nested split":
                obj["nested"][-1]["label_weights"][0] += 1
            else:
                obj["xor"]["joint_independence"] = True
            (test / "results.json").write_bytes(
                (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode())
            checked(python + [str(test / "check.py")], 1, b"scientific record differs")
            refusals.append(name)
        checked(python + [str(test / "draw.py"), str(test / "altered-figure")], 1,
                b"stored scientific record differs")
        require(not (test / "altered-figure").exists(), "figure was emitted after altered input")
        refusals.append("figure with changed scientific record")
    native = load_build()
    native.require_supported_inclusion("", b"%PDF-1.7\n", b"%PDF-1.7\n")
    for name, log, vector, paper in (
            ("wrapped native warning", "PDF inclus\nion: found PDF ver\nsion 1.7 at most version 1.5",
             b"%PDF-1.7\n", b"%PDF-1.7\n"),
            ("figure newer than report", "", b"%PDF-1.7\n", b"%PDF-1.5\n"),
            ("malformed figure header", "", b"no header", b"%PDF-1.7\n")):
        try:
            native.require_supported_inclusion(log, vector, paper)
        except ValueError:
            refusals.append(name)
        else:
            raise ValueError("accepted " + name)
    print(json.dumps({"ordinary_or_optimized": "same scientific controls",
                      "refused": refusals}, sort_keys=True))


if __name__ == "__main__":
    main()
