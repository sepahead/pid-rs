"""Check six original count files and the signed comparison of every pair of distinct rules."""

import argparse
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def file_hash(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", type=Path,
                        default=STUDY.parent / "categorical-counted-events/stock/contract",
                        help="distributed original source files for categorical counted events")
    parser.add_argument("--self-test", action="store_true",
                        help="also run the two retained falsely specified file sets")
    opts = parser.parse_args()
    prefix = [sys.executable, "-I", "-S", "-B"]
    if sys.flags.optimize:
        prefix.append("-O")
    judge = [*prefix, str(HERE / "protected/judge.py"), str(opts.contract.resolve())]
    originals = HERE / "candidate"
    expected = HERE / "RESULT.json"
    require(file_hash(expected) == "0bb51b0ee21a3a5f84c51ccf380ccbe4e48734b92f4730f65c88ad328a267fa3", "original scientific record")
    require(file_hash(HERE / "protected/judge.py") == "e753403bcb9db6f20f2d80b2eed1276595236ac534cfc726df354a26ac4c6495", "original scientific checker")
    require(file_hash(HERE / "generate.py") == "f4b7c61897094826db861ce4326cef3b87b49275b1bcbc0a0e2570868a2961d7", "original file constructor")
    current = subprocess.run([*judge, str(originals)], capture_output=True, check=True)
    require(not current.stderr and current.stdout == expected.read_bytes(), "original signed-pair outcome changed")
    with TemporaryDirectory(prefix="signed-rule-comparison-") as temporary:
        root = Path(temporary)
        generated = root / "generated"
        generated.mkdir()
        generated_files = subprocess.run([*prefix, str(HERE / "generate.py"), str(generated)], capture_output=True, check=True)
        require(not generated_files.stdout and not generated_files.stderr, "unexpected generator output")
        files = {item.name: file_hash(item) for item in generated.iterdir() if item.is_file()}
        require(len(files) == 6 and files == {item.name: file_hash(item) for item in originals.iterdir()},
                "six generated input files differ from the original ones")
        if opts.self_test:
            for label, message in (("missing", b"six registered inputs"), ("substituted", b"separating pattern")):
                altered = root / label
                shutil.copytree(originals, altered)
                if label == "missing":
                    (altered / "pattern-4.json").unlink()
                else:
                    shutil.copyfile(altered / "pattern-3.json", altered / "pattern-4.json")
                result = subprocess.run([*judge, str(altered)], capture_output=True)
                require(result.returncode == 1 and not result.stdout and
                        result.stderr.rstrip().endswith(b"ValueError: " + message),
                        "the altered " + label + " input failed to produce the required original refusal")
    sys.stdout.buffer.write(current.stdout)


if __name__ == "__main__":
    main()
