"""Build the two paper clients against the fixed pid-core source, using a fresh target.
Pass the path to a pid-rs Git repository containing the pinned revision and a new directory.
The Rust toolchain and vendor/cache stay trusted local inputs. No network fetch by Cargo.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import os

HOME = Path(__file__).resolve().parent
REVISION = "9ccb3580bcafa63f6982a08f8669efddb6b0585a"
SOURCE = "92bcedf6c205c207bfbafb33f8c20798c140bdff95a6a9c46f50943dd403eb35"
LOCK = "ff973ec4209d35419b6d65de20b78c8c5ca01c5ef9954300d4dbfa9c186562d4"
CLIENTS = ("partition-agreement", "recorded-imaging")


def need(ok, message):
    if not ok:
        raise ValueError(message)


def stamp(path):
    h = sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def unique(fields):
    result = {}
    for key, value in fields:
        need(key not in result, "duplicate build field")
        result[key] = value
    return result


def select(lines, dest, mode, src):
    """Check Cargo's observed build, separately for the archive and current source."""
    need(mode in ("debug", "release"), "profile")
    src = src.resolve(strict=True)
    root = src / "crates/pid-core"
    dest = dest.resolve(strict=True)
    items = [json.loads(line, object_pairs_hook=unique) for line in lines.splitlines()]
    need(
        items
        and items[-1].get("reason") == "build-finished"
        and items[-1].get("success") is True
        and all(row["reason"] != "build-finished" for row in items[:-1]),
        "unfinished",
    )
    dirs = set()
    candidates = []
    for item in items:
        if item["reason"] != "compiler-artifact":
            continue
        paths = [Path(p) for p in item["filenames"]]
        for p in paths:
            need(
                p.is_absolute()
                and p.is_file()
                and not p.is_symlink()
                and p.resolve(strict=True).is_relative_to(dest),
                "external target",
            )
            if p.suffix in (".rlib", ".rmeta", ".dylib", ".so", ".dll"):
                dirs.add(p.parent)
        if item["target"]["name"] == "pid_core":
            info = item["target"]
            need(
                info["kind"] == ["lib"]
                and info["edition"] == "2021"
                and Path(info["src_path"]) == root / "src/lib.rs"
                and Path(item["manifest_path"]) == root / "Cargo.toml",
                "library source",
            )
            need(item["fresh"] is False, "reused library")
            profile = item["profile"]
            need(
                item["features"] == ["default"]
                and profile["opt_level"] == ("0" if mode == "debug" else "3")
                and profile["test"] is False
                and profile["debug_assertions"] is (mode == "debug")
                and profile["overflow_checks"] is (mode == "debug"),
                "library profile",
            )
            files = [
                p
                for p in paths
                if p.suffix == ".rlib" and p.name.startswith("libpid_core")
            ]
            need(len(files) == 1, "library object")
            candidates += files
    need(len(candidates) == 1 and dirs, "exactly one library")
    return candidates[0], sorted(dirs)


def controlled_env():
    env = dict(os.environ, CARGO_INCREMENTAL="0")
    for key in (
        "RUSTFLAGS",
        "CARGO_ENCODED_RUSTFLAGS",
        "RUSTC_WRAPPER",
        "RUSTC_WORKSPACE_WRAPPER",
        "RUSTC",
        "CARGO_BUILD_TARGET",
    ):
        env.pop(key, None)
    return env


def main(repo, work):
    src = work / "src"
    archive = work / "source.tar"
    work.mkdir()
    src.mkdir()

    def run(*cmd, **kw):
        kw.setdefault("env", controlled_env())
        return subprocess.run(
            cmd, cwd=src, stdin=subprocess.DEVNULL, check=True, timeout=900, **kw
        )

    run("git", "-C", repo, "archive", "--format=tar", "--output", archive, REVISION)
    need(stamp(archive) == SOURCE, "source archive")
    run("tar", "-xf", archive)
    need(stamp(src / "Cargo.lock") == LOCK, "Cargo.lock")
    for tool, version in (("rustc", "rustc 1.99.1 "), ("cargo", "cargo 1.99.1 ")):
        s = run(tool, "-Vv", stdout=subprocess.PIPE).stdout.decode()
        print(s.strip())
        need(s.startswith(version), "toolchain")
        if tool == "rustc":
            need(
                "commit-hash: 58cf8f9c35b355199727627d07ae34a4e2846d67\n" in s,
                "compiler revision",
            )
    for mode, cargo, rustc in (
        ("debug", [], ["-g"]),
        ("release", ["--release"], ["-O", "-C", "lto=thin"]),
    ):
        dest = work / ("target-" + mode)
        dest.mkdir()
        lines = run(
            "cargo",
            "build",
            "--locked",
            "--offline",
            "-p",
            "pid-core",
            "--message-format=json",
            *cargo,
            env={**controlled_env(), "CARGO_TARGET_DIR": str(dest)},
            stdout=subprocess.PIPE,
        ).stdout
        (work / (mode + ".jsonl")).write_bytes(lines)
        lib, dirs = select(lines, dest, mode, src)
        print(mode, "rlib", stamp(lib))
        deps = [s for p in dirs for s in ("-L", "dependency=" + str(p))]
        for study in CLIENTS:
            source = HOME.parent / study / "read.rs"
            out = work / (study + "-" + mode)
            run(
                "rustc",
                "--edition=2021",
                "-Dwarnings",
                "--extern",
                "pid_core=" + str(lib),
                *deps,
                *rustc,
                source,
                "-o",
                out,
            )
            print(study, mode, "source", stamp(source), "binary", stamp(out))
    need(stamp(src / "Cargo.lock") == LOCK, "lock changed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    main(args.repository.resolve(strict=True), args.destination.resolve())
