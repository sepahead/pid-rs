"""Run the three reviewed Markdown examples against a fresh pid-core build."""

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pid_core_build import ROOT, arguments, build, need

# Bind each complete executable, including its inputs and assertions. On edits
# check the new mathematical example before replacing that example's digest.
EXPECTED = (
    "98a4a6b0ff01e00212911dcdf1c0f4109b13718c66cf3163b78b077064301bbb",
    "bb3896c462b1a953290ccee2bcb97b0813ed16802ec8d05619b7fa830642bd55",
    "c3663bd3fc86897351c8cfa5458696615ec4299c835c346f7ad2151f70a6e4a6",
)
SUCCESS = "test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out;"
FAILED = "test result: FAILED. 2 passed; 1 failed; 0 ignored; 0 measured; 0 filtered out;"


def examples(source):
    matches = list(re.finditer(r"^```rust\n(.*?)^```$", source, re.M | re.S))
    need(tuple(hashlib.sha256(m[1].encode()).hexdigest() for m in matches) == EXPECTED,
         "unexpected example bodies or order")
    return [source.count("\n", 0, m.start()) + 1 for m in matches]


def run(path, links, env):
    command = ["rustdoc", "--test", *links, str(path)]
    return subprocess.run(command, cwd=ROOT, env=env, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, timeout=180)


def locations(output):
    return sorted((int(number), status) for number, status in re.findall(
        r"^test .*README\.md - [^\n]*\(line ([0-9]+)\) \.\.\. (\w+)$", output, re.M))


def reject(reason, call, *args):
    try:
        call(*args)
    except ValueError as exc:
        need(str(exc) == reason, f"unexpected reason {exc}")
        return
    raise RuntimeError(f"accepted negative control for {reason}")


def test_build_reader(messages, target):
    records = list(map(json.loads, messages.splitlines()))
    core, = [r for r in records if r["reason"] == "compiler-artifact"
             and r["target"]["name"] == "pid_core"]
    checks = [
        ("incomplete build", records[:-1]),
        ("incomplete build", records[:-1] + [dict(reason="build-finished", success=1)]),
        ("expected one pid-core build", [r for r in records if r != core]),
        ("expected one pid-core build", [core, *records]),
    ]
    for reason, changes in checks:
        reject(reason, arguments, "\n".join(map(json.dumps, changes)), target, "default")
    reject("duplicate build message field", arguments,
           messages.replace('"reason":', '"reason":"success","reason":', 1), target, "default")
    invalid = "expected fresh artifacts in the selected directory"
    library, = [p for p in core["filenames"] if p.endswith(".rlib")]
    stale = target.parent / "libpid_core.rlib"
    stale.write_bytes(Path(library).read_bytes())
    for reason, changes in (
            ("wrong pid-core build", dict(fresh=True)),
            ("wrong pid-core build", dict(features=["experimental-continuous"])),
            ("wrong pid-core build", dict(manifest_path=str(ROOT / "Cargo.toml"))),
            ("wrong pid-core build", dict(target=core["target"] | dict(src_path=str(ROOT / "README.md")))),
            ("expected one pid-core rlib", dict(filenames=[library, library])),
            (invalid, dict(filenames=[str(target / "absent.rlib")])),
            (invalid, dict(filenames=[str(stale)]))):
        altered = [core | changes if r == core else r for r in records]
        reject(reason, arguments, "\n".join(map(json.dumps, altered)), target, "default")
    print("Rejected twelve incomplete, ambiguous or incorrect Cargo message streams.")


def test_examples(source, lines, work, links, env):
    blocks = re.findall(r"^```rust\n(.*?)^```$", source, re.M | re.S)
    for replacement in ("", "fn main() {}\n", blocks[0]):
        reject("unexpected example bodies or order", examples, source.replace(blocks[1], replacement))
    for flag in (",ignore", ",no_run"):
        reject("unexpected example bodies or order", examples, source.replace("```rust\n", "```rust"+flag+"\n", 1))
    print("Rejected five changed, duplicated or disabled examples.")
    # Exercise rustdoc directly, past the identity check, so a failed hash
    # or compiler invocation cannot stand in for a runtime failure.
    path = work / "README.md"
    for index, (block, line) in enumerate(zip(blocks, lines, strict=True)):
        marker = f"expected-failure-{index}"
        new, count = re.subn(r"    assert!\(.+\);", f'    assert!(false, "{marker}");', block, count=1)
        need(count == 1 and source.count(block) == 1, "assertion identity")
        path.write_text(source.replace(block, new), encoding="utf-8")
        trial = run(path, links, env)
        expected = [(n, "FAILED" if line == n else "ok") for n in lines]
        need(trial.returncode > 0 and FAILED in trial.stdout and marker in trial.stdout
             and "panicked at" in trial.stdout and locations(trial.stdout) == expected,
             "expected one runtime assertion failure\n" + trial.stdout)
        print(f"Observed {marker} at example line {line}.")
    path.write_text(source.replace("use pid_core::", "use absent_library::", 1), encoding="utf-8")
    trial = run(path, links, env)
    need(trial.returncode > 0 and FAILED in trial.stdout and "absent_library" in trial.stdout
         and re.search(r"error\[E04(?:32|33|63)\]", trial.stdout)
         and locations(trial.stdout) == [(lines[0], "FAILED"), (lines[1], "ok"), (lines[2], "ok")],
         "expected a failed import\n" + trial.stdout)
    print("Observed the intended missing import in the first example.")


def main():
    readme = ROOT / "README.md"

    def snapshot():
        raw = subprocess.check_output(["git", "show", ":README.md"], cwd=ROOT)
        need(not readme.is_symlink() and readme.read_bytes() == raw, "stage the working README")
        return raw.decode("utf-8")

    original = snapshot()
    lines = examples(original)
    print("Root README lines", lines)
    subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=True)
    env = dict(os.environ, CARGO_INCREMENTAL="0")
    for key in ("RUST_TEST_NOCAPTURE", "RUST_TEST_SHUFFLE", "RUST_TEST_THREADS"):
        env.pop(key, None)
    for tool in ("cargo", "rustc", "rustdoc"):
        subprocess.run([tool, "--version"], env=env, check=True)
    with tempfile.TemporaryDirectory(prefix="pid reader ") as tmp:
        work = Path(tmp).resolve()
        target = work / "private target"
        links, messages = build(target, env, "default")
        print("rustdoc arguments", json.dumps(links))
        trial = run(readme, links, env)
        print(trial.stdout, end="")
        need(trial.returncode == 0 and SUCCESS in trial.stdout
             and locations(trial.stdout) == [(n, "ok") for n in lines], "expected all three examples")
        test_build_reader(messages, target)
        test_examples(original, lines, work, links, env)
    need(original == snapshot(), "README changed during verification")


if __name__ == "__main__":
    main()
