"""Materialize one pinned test export and run its observers. See PLAN.md."""

from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys
import tarfile


HERE = Path(__file__).resolve().parent
REVISION = "9ccb3580bcafa63f6982a08f8669efddb6b0585a"
TOOLCHAIN = "1.99.1"
LIMIT = 4 * 60 * 60
FILES = {
    "Cargo.lock": "ff973ec4209d35419b6d65de20b78c8c5ca01c5ef9954300d4dbfa9c186562d4",
    "crates/pid-core/src/discrete_pid.rs": "fa6a0e11145b64af473b7910c604f5451facb42353b73dbc3abbb770ce7f7550",
    "crates/pid-core/src/sxpid.rs": "cc50978bac52e15c1895e69bf9a2ac471b3aefb5b7edcbe4459f33c1cded9a22",
}
OBSERVER = {
    "PLAN.md": "efe699af037ca65c71936b9f667b319067fe3a1848927b921c785d39800e367a",
    "observe.rs": "98d5bf0fd08b9cfc8d8bb05b1d8bd05634ff2b42fba748a4a83c46905a34192a",
    "probe.rs": "a5ab5c68a956610dfa441876608245198f7cbd61e4c0ea777b9dd6535a268693",
}


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def verify(directory, entries):
    for k, expected in entries.items():
        need(sha256((directory / k).read_bytes()).hexdigest() == expected, k)


def digest(path):
    h = sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1048576), b""):
            h.update(chunk)
    return h.hexdigest()


def run(work):
    verify(HERE, OBSERVER)
    work.mkdir()
    source = work / "source"
    source.mkdir()
    # Only the named Git tree can supply production code. Keep the export for inspection.
    tar = work / "source.tar"
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE, check=True,
                         text=True, capture_output=True, timeout=30).stdout.rstrip("\n")
    subprocess.run(["git", "archive", "-o", str(tar), REVISION], cwd=top, check=True, timeout=600)
    print("archive", REVISION, digest(tar), flush=True)
    with tarfile.open(tar, "r:") as archive:
        archive.extractall(source, filter="data")
    verify(source, FILES)
    changed = {}
    code = source / "crates/pid-core/src"
    for dest, test in (("sxpid", "observe"), ("discrete_pid", "probe")):
        (code / dest).mkdir(exist_ok=True)
        extra = code / dest / (test + ".rs")
        with extra.open("xb") as f:
            f.write((HERE / extra.name).read_bytes())
        changed[extra] = OBSERVER[extra.name]
        old = code / (dest + ".rs")
        original = old.read_bytes()
        addition = f"\n#[cfg(test)]\npub(crate) mod {test};\n".encode()
        with old.open("ab") as f:
            f.write(addition)
        changed[old] = sha256(original + addition).hexdigest()
    verify(source, changed)
    for k, v in changed.items():
        print(k.relative_to(source), v, flush=True)
    env = {k: os.environ[k] for k in ("PATH", "HOME", "TMPDIR", "CARGO_HOME",
                                     "RUSTUP_HOME", "SDKROOT", "DEVELOPER_DIR") if k in os.environ}
    env["CARGO_TARGET_DIR"] = str(work / "target")
    for tool in ("cargo", "rustc"):
        version = subprocess.run([tool, "+" + TOOLCHAIN, "-Vv"], cwd=source, env=env,
                                 capture_output=True, check=True, text=True, timeout=60)
        need(version.stdout.startswith(tool + " " + TOOLCHAIN + " "), "tool version")
        print(version.stdout, flush=True)
    for profile in ("release", "debug"):
        trace = work / (profile + ".txt")
        env["PID_COORDINATE_TRACE"] = str(trace)
        command = ["cargo", "+" + TOOLCHAIN, "test", "--offline", "--locked", "-j", "2",
                   "-p", "pid-core", "--lib"]
        if profile == "release":
            command.append("--release")
        command += ["--", "--exact", "sxpid::observe::report", "--test-threads=1"]
        print(" ".join(command), flush=True)
        result = subprocess.run(command, cwd=source, env=env, timeout=LIMIT,
                                stdout=subprocess.PIPE, text=True)
        print(result.stdout, flush=True)
        result.check_returncode()
        need("test sxpid::observe::report ... ok" in result.stdout and
             "test result: ok. 1 passed; 0 failed" in result.stdout, "test did not run")
        verify(source, changed)
        verify(source, {"Cargo.lock": FILES["Cargo.lock"]})
        print(profile, trace.stat().st_size, digest(trace), flush=True)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("use a new work directory outside the checkout")
    run(Path(sys.argv[1]).resolve())
