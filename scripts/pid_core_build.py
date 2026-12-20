"""Link a standalone check to the library from one isolated locked Cargo build."""

import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "crates/pid-core"
FEATURES = {
    "default": ([], ["default"]),
    "geometry": (["--no-default-features"], []),
    "sketch": (["--no-default-features", "--features", "experimental-heuristics"],
               ["experimental-continuous", "experimental-heuristics"]),
}


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def unique(items):
    result = {}
    for key, value in items:
        need(key not in result, "duplicate build message field")
        result[key] = value
    return result


def arguments(output, target, mode):
    """Use Cargo's artifact messages. An intermediate directory has no fixed layout."""
    records = [json.loads(line, object_pairs_hook=unique) for line in output.splitlines()]
    need(records and records[-1] == {"reason": "build-finished", "success": True}
         and records[-1]["success"] is True
         and all(r.get("reason") != "build-finished" for r in records[:-1]), "incomplete build")
    libraries = []
    directories = set()
    for message in records:
        if message["reason"] != "compiler-artifact":
            continue
        info = message["target"]
        if info["kind"] == ["custom-build"]:
            continue
        files = [Path(name) for name in message["filenames"]]
        need(files and all(p.is_absolute() and p.is_file() and not p.is_symlink()
                           and p.resolve().is_relative_to(target) for p in files),
             "expected fresh artifacts in the selected directory")
        directories.update(p.parent for p in files)
        if info["name"] == "pid_core":
            need(info["kind"] == ["lib"] and info["edition"] == "2021"
                 and Path(info["src_path"]).resolve(strict=True) == CORE / "src/lib.rs"
                 and Path(message["manifest_path"]).resolve(strict=True) == CORE / "Cargo.toml"
                 and message["profile"]["test"] is False and message["fresh"] is False
                 and sorted(message["features"]) == FEATURES[mode][1], "wrong pid-core build")
            candidates = [p for p in files if p.suffix == ".rlib" and p.name.startswith("libpid_core")]
            need(len(candidates) == 1, "expected one pid-core rlib")
            libraries.extend(candidates)
    need(len(libraries) == 1, "expected one pid-core build")
    return ["--edition=2021", "--extern", f"pid_core={libraries[0]}",
            *(f"-Ldependency={d}" for d in sorted(directories))]


def build(target, env, mode, *, release=False, offline=False):
    """Fail before linking on a failed build or stale output. Keep stderr visible."""
    target = target.resolve()
    target.mkdir(mode=0o700, exist_ok=False)
    command = ["cargo", "build", "--locked", "-p", "pid-core", "--lib",
               "--message-format=json-render-diagnostics", "--target-dir", str(target),
               *FEATURES[mode][0]]
    if offline:
        command.append("--offline")
    if release:
        command.append("--release")
    output = subprocess.check_output(command, cwd=ROOT, env=env, text=True)
    return arguments(output, target, mode), output
