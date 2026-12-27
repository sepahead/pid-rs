"""Check the exact five compiled modules and the absent-module controls in RECHECK.md."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
MODULES = {
    "Positions": ("29d81c510bd04fcdd49394e50a24cf47e3bb3e7807c3712eb3387bfcad1a1e62",
                  "5b9fd48efe88bf61e1d182de789b189b87183f230e5c0899693f66d7c224e5e8"),
    "revealing": ("590cf0f41716b807aac9a8e287c6f0e17e2fcc892cbe0aec55bdfdcb4a0d5a2e",
                  "8cc9ab24d0ea5c65e0a39d7dc2bccb76b086b81fa86cc52093c4eb799b3347a7"),
    "negative": ("770713fd8cd2f3042a024117f9825de69cf26a22171422de211ea91ce27cac0b",
                 "e5823d68b19e2b652f1f1d2f453c96c08aa50235e4fd65e6f7e33781f4b26657"),
    "copy": ("e649382026743c7b21e8c2a9b32844d63a1877d7493fc94a38635ff7ef9dbfe9",
             "c6be8bebcdd16859992f88a02965e5146875b2c577f483d71e250a7bb2e13b6b"),
    "uneven": ("2f7043e642407c5c35edcb691605c70aa1139d522b206ce2f35139c395768256",
               "b32ffa8c1ffbe56bd9108714ac4c31bc87fd6cc3905ffb17a9863d6037288dd4"),
}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def pinned(file, identity):
    data = file.read_bytes()
    need(sha256(data).hexdigest() == identity, file)
    return data


def main(binaries, positions, whole, out):
    pinned(HERE / "RECHECK.md", "c093bf698a87bbdca64b079ed5c01f044443c03b7a03db1a05b62169f04e6c2e")
    checker = binaries / "leanchecker"
    pinned(checker, "cfde41cb11dde58c84e9c60c551fd104bb2fc1104ad44dca932a923120272a35")
    deps = json.loads(pinned(HERE.parent / "stock/contract/PRIOR-OBJECTS.json",
        "c4bc9ef651b1316d5f88cdb44f16d3038bdce0cad954380649b4220e043d6fd4"))
    need(len(deps) == 24 and len(MODULES) == 5, "module count")
    out.mkdir()
    results = {}
    for key, (src, compiled) in MODULES.items():
        name, first = "FileCheck", whole / key
        tests = ["readSuccess", "extraByte"]
        if key == "revealing":
            tests.append("swappedLabels")
        if key == "Positions":
            name, first = key, positions
            tests = ["test37", "test38", "test91", "test92", "test100", "unequal91", "unequal92"]
        pinned(first / (name + ".lean"), src)
        filename = name + ".olean"
        obj = pinned(first / filename, compiled)
        axioms = "".join(f"'{label}' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
                         for label in tests)
        need((first / (name + ".stdout")).read_bytes() == axioms.encode("ascii"), "axioms")
        for present in (False, True):
            label = key + ("-present" if present else "-absent")
            folder = out / label
            folder.mkdir()
            for dep, tag in deps.items():
                (folder / dep).write_bytes(pinned(first / dep, tag))
            if present:
                (folder / filename).write_bytes(obj)
            env = {"HOME": str(folder), "PATH": str(binaries) + ":/usr/bin:/bin",
                   "LEAN_PATH": str(folder), "LC_ALL": "C", "TZ": "UTC", "LEAN_NUM_THREADS": "1"}
            p = subprocess.run([checker, "--verbose", "--fresh", name], cwd=folder, env=env,
                               timeout=300, capture_output=True)
            (folder / "stdout").write_bytes(p.stdout)
            (folder / "stderr").write_bytes(p.stderr)
            (folder / "exit").write_text(str(p.returncode) + "\n")
            if present:
                need(p.returncode == 0 and not p.stderr and
                     p.stdout == f"replaying {name} with --fresh\n".encode(), label)
            else:
                need(p.returncode == 1 and not p.stdout and
                     p.stderr == f"uncaught exception: Could not find any oleans for: {name}\n".encode(), label)
            results[label] = [p.returncode, p.stdout.decode(), p.stderr.decode()]
    need(len(results) == 10, "missing checks")
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main(*(Path(x).resolve() for x in sys.argv[1:]))
