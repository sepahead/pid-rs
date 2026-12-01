"""Restore five exact original count-reader inputs and verify the published nine-row result."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
INPUTS = {
    "original/specification/conventions.md": "2d14bea9d6f0a2d07493ddaf7d89a130f4ad62680319cb9efba465590c2250c7",
    "original/wire.py": "de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608",
    "original/arithmetic.py": "b8e01525e86297b370b845c0d63be5a21b1bcccc702c9d172a9af3664cc9f6e2",
    "EventModel.lean": "ec9a10a545bdb56fe1c7d5cadd227fe5501903ca3906808a47b22b003f2fa7e7",
    "reference.py": "d5cba9a8686562669e64a13196e4613f26dc43cab39d4c275ba367c3270b2a3f",
}
WANTED = {
    "check_order_file.py": "6bfb0b4e768f1d456c6fbfd1853968d91a71aac00fdadc692fa48bf93bf5a74d",
    "NINE-ROW.json": "31ba4252bac54b050abd5f2ec845e9256059b4c7b2e1e193f6218fcf2bb38508",
    "SINGLE-FILE-ORDER.json": "55359d8c184a6f95d8cc1919e70734902e6dac46c782318af376aacbe3b6bfad",
}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def projected_name(name):
    if name == "original/specification/conventions.md":
        return name + ".source"
    return name


def restore(holder, output):
    for name, expected in INPUTS.items():
        original = holder / projected_name(name)
        content = original.read_bytes()
        require(sha256(content).hexdigest() == expected, "incorrect original input " + name)
        destination = output / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)


def run(holder, self_test):
    for name, expected in WANTED.items():
        require(sha256((HERE / name).read_bytes()).hexdigest() == expected, "incorrect independent artifact " + name)
    with TemporaryDirectory(prefix="categorical-order-replay-") as scratch:
        root = Path(scratch)
        actual = root / "original-layout"
        restore(holder, actual)
        if self_test:
            altered = root / "changed-projection"
            for name in INPUTS:
                target = altered / projected_name(name)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((actual / name).read_bytes())
            bad = altered / projected_name("original/specification/conventions.md")
            bad.write_bytes(bad.read_bytes() + b" ")
            try:
                restore(altered, root / "rejected")
            except ValueError as exc:
                require(str(exc) == "incorrect original input original/specification/conventions.md", str(exc))
            else:
                raise ValueError("modified conventions were accepted")
        command = [sys.executable, "-I", "-S", "-B"]
        if sys.flags.optimize:
            command.append("-O")
        result = subprocess.run([*command, str(HERE / "check_order_file.py"), str(actual),
                                 "--word", str(HERE / "NINE-ROW.json")], capture_output=True, check=True)
    require(not result.stderr and result.stdout == (HERE / "SINGLE-FILE-ORDER.json").read_bytes(),
            "complete original result differs")
    sys.stdout.buffer.write(result.stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", type=Path, default=HERE.parents[1] / "categorical-counted-events/stock/contract")
    parser.add_argument("--self-test", action="store_true", help="also reject a changed conventions file")
    args = parser.parse_args()
    run(args.contract.resolve(), args.self_test)


if __name__ == "__main__":
    main()
