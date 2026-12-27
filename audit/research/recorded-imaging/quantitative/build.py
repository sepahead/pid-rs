"""Build the additional offline reader after ../../partition-agreement/build-readers.py.

Use the same trusted local environment and fresh build directory. Check compiler, lock
and archive again. The helper selects the recorded Cargo product and dependency paths.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import runpy
import subprocess


ROOT = Path(__file__).resolve().parent
HELPER = ROOT.parents[1] / "partition-agreement" / "build-readers.py"
PIN = "2ff02b026f989f214a0c676973c10a7d3e580a5219eeb8648ab3b878da62b43c"


def main(work):
    if sha256(HELPER.read_bytes()).hexdigest() != PIN:
        raise ValueError("build helper revision")
    helpers = runpy.run_path(str(HELPER))
    stamp, need = helpers["stamp"], helpers["need"]
    src = work / "src"
    env = helpers["controlled_env"]()
    need(stamp(work / "source.tar") == helpers["SOURCE"], "archive")
    need(stamp(src / "Cargo.lock") == helpers["LOCK"], "lock")
    info = subprocess.run(["rustc", "-Vv"], cwd=src, env=env, check=True,
                          capture_output=True, timeout=30).stdout.decode()
    need(info.startswith("rustc 1.99.1 ") and
         "commit-hash: 58cf8f9c35b355199727627d07ae34a4e2846d67\n" in info,
         "toolchain")
    print(info.strip(), flush=True)
    reader = ROOT / "read.rs"
    print("client", stamp(reader))
    for mode, flags in (("debug", ["-g"]), ("release", ["-O", "-C", "lto=thin"])):
        dest = work / ("target-" + mode)
        lines = (work / (mode + ".jsonl")).read_bytes()
        lib, dirs = helpers["select"](lines, dest, mode, src)
        deps = [s for p in dirs for s in ("-L", "dependency=" + str(p))]
        print(mode, "rlib", stamp(lib), flush=True)
        args = ["--edition=2021", "-Dwarnings", "--extern", "pid_core=" + str(lib),
                *deps, *flags, str(reader)]
        out = work / ("maps-" + mode)
        need(not out.exists(), "destination exists")
        subprocess.run(["clippy-driver", *args, "--emit=metadata", "-o", str(out)+".rmeta"],
                       cwd=src, env=env, check=True, timeout=300)
        subprocess.run(["rustc", *args, "-o", str(out)],
                       cwd=src, env=env, check=True, timeout=300)
        print(mode, "client binary", stamp(out), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    main(parser.parse_args().work.resolve(strict=True))
