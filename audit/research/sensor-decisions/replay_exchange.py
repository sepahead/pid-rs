"""Rebuild the public caller and require both streams to match the reviewed bytes."""

import argparse
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from pid_core_build import build, need


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="new directory outside the checkout")
    args = parser.parse_args()
    work = args.work.resolve()
    need(not work.is_relative_to(ROOT), "use a directory outside the checkout")
    work.mkdir(mode=0o700, exist_ok=False)
    reference = (HERE / "exchange-records.txt").read_bytes()
    need(len(reference.splitlines()) == 257, "missing reference cases")
    for profile in ("debug", "release"):
        out = work / profile
        out.mkdir()
        release = profile == "release"
        flags = ["-O", "-C", "lto=thin"] if release else []
        env = dict(os.environ, CARGO_INCREMENTAL="0")
        links, messages = build(out / "target", env, "default", release=release)
        (out / "build.jsonl").write_text(messages, encoding="utf-8")
        binary = out / ("emit.exe" if os.name == "nt" else "emit")
        subprocess.run(["rustc", "-D", "warnings", *flags, *links, str(HERE / "exchange.rs"),
                        "-o", str(binary)], cwd=ROOT, env=env, check=True)
        data = subprocess.check_output([str(binary)], cwd=out)
        (out / "records.txt").write_bytes(data)
        need(data == reference, f"{profile} numerical records differ")
        print(profile, "matches all 257 records", out)


if __name__ == "__main__":
    main()
