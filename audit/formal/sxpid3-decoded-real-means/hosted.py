"""Rebuild the original inputs and require complete evidence for the selected six declarations."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ORIGIN = HERE.parent / "decoded-real-log-import"
sys.path.insert(0, str(HERE))
import evidence


def checkout():
    commit, tree = subprocess.check_output(
        ["git", "-C", str(HERE), "rev-parse", "HEAD", "HEAD^{tree}"], text=True).splitlines()
    event = {k: os.environ.get(k) for k in ("GITHUB_SHA", "GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT", "GITHUB_REF")}
    if os.environ.get("GITHUB_ACTIONS") or any(event.values()):
        evidence.require(all(event.values()) and event["GITHUB_SHA"] == commit, "incomplete or wrong hosted event")
    return commit, tree, event


def run(root):
    # Check the immutable modules before letting Python load the original observer.
    reference = evidence.Reference()
    sys.path.insert(0, str(ORIGIN))
    from bounded import Run, save
    import probe

    commit, tree, event = checkout()
    folder = root / "evidence"
    folder.mkdir(exist_ok=True)
    evidence.require(root.is_dir() and set(root.iterdir()) == {folder}
                     and not folder.is_symlink() and not list(folder.iterdir()), "new evidence directory")
    (folder / "event.txt").write_text(commit + "\n" + tree + "\n")
    evidence.require(probe.main(root), "original imports, negative controls and fresh checks")
    local_event = event["GITHUB_SHA"] is None
    reference.live_inputs(root, event, tree, commit=commit, finished=False)
    work = root / "work"
    environment = {"PATH": "/usr/local/bin:/usr/bin:/bin", "TZ": "UTC", "LC_ALL": "C.UTF-8",
                   "LEAN_NUM_THREADS": "1", "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                   "GIT_TERMINAL_PROMPT": "0"}
    operations = folder / "real-verifier"
    operations.mkdir()
    system = Run(operations, work, {})
    for mode in evidence.MODES:
        args = [sys.executable, "-I", *(["-O"] if mode == "real-optimized" else []),
                "-S", "-B", HERE / "verify.py", "--toolchain", work / "lean-4.34.1-linux",
                "--library", work / "mathlib", "--objects", work / "stock-objects", "--origin", ORIGIN,
                "--candidate", HERE / "CoordinateProof.lean", "--output", root / mode]
        system.command(mode, args, work, environment, secs=1500)
    evidence.require(checkout() == (commit, tree, event), "checkout changed")
    result = reference.complete(root, event, tree, sys.executable, commit=commit)
    result.update(reader="selected-real-means-v1", checkout=commit, tree=tree, hosted=not local_event,
                  objects=evidence.OBJECTS)
    save(folder / "REAL-VALUES.json", result)
    print("Both complete verifier observations match the six selected declarations and the reversed-sign control.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    run(parser.parse_args().root.resolve(strict=True))
