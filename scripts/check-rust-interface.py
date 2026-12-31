"""Run an active Rust interface comparison and exercise the old empty result."""

from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import tomllib

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = "297c11caeacc7db3aade55a33490f6b16e630a44"
RELEASE = "a9a275157237999c8da6ab813130d74f6113dec9"
# Sorted "required_update id\n" lines from the 0.49.0 rules, omitting Allow.
RULES = "274f0464692a26ac60ef9f6645b77fd15c7e2fb781730e98366f52eda6807766"
MIGRATION = {"struct_missing", "struct_pub_field_missing"}
PROFILES = (("pid-core", "default"), ("pid-core", "all"), ("pid-runlog", "default"))


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, timeout=60).decode().strip()


def version(source):
    return tomllib.loads(source)["workspace"]["package"]["version"]


def compare(env, package, features, revision, policy="patch"):
    result = subprocess.run(
        ["cargo", "semver-checks", "check-release", "-p", package,
         "--baseline-rev", revision, "--release-type", policy,
         f"--{features}-features", "--verbose"],
        cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, timeout=600,
    )
    return result.returncode, result.stdout


def verify(result, package, revision, old, current, *, migration=False):
    code, text = result
    expected = MIGRATION if migration else set()
    require(code == (100 if migration else 0), f"unexpected tool exit {code}")

    def one(pattern):
        require(len(re.findall("^ *" + pattern + "$", text, re.M)) == 1,
                f"expected one row matching {pattern}")

    one("Cloning " + revision)
    for side, v in (("current", current), ("baseline", old)):
        for phase in ("Building", "Parsing"):
            one(rf"{phase} {package} v{re.escape(v)} \({side}\)")
    one(rf"Checking {package} v{re.escape(old)} -> v{re.escape(current)} \(assume patch change\)")
    one(r"Starting 223 checks, 30 unnecessary on [1-9]\d* threads?")
    require(len(re.findall(r"^ +(Starting|Summary|Cloning) ", text, re.M)) == 3
            and not re.search(r"^(?:error:|fatal:)", text, re.M), "conflicting output")
    rows = re.findall(r"^ +([A-Z]+) +\[[ \d.]+s\] +(\w+) +(\w+)$", text, re.M)
    roster = sorted((level, rule) for _, level, rule in rows)
    data = "".join(f"{level} {rule}\n" for level, rule in roster).encode()
    require(len(rows) == 223 and hashlib.sha256(data).hexdigest() == RULES, "changed rule list")
    require(all(status == ("FAIL" if rule in expected else "PASS") for status, _, rule in rows),
            "unexpected rule outcome")
    diagnostics = re.findall(r"^--- (\w+) (\w+):", text, re.M)
    require(Counter(diagnostics) == Counter(("failure", rule) for rule in expected),
            "unexpected diagnostics")
    require(len(re.findall(r"^ +Checked +\[", text, re.M)) == 1, "wrong number of summaries")
    if migration:
        one(r"Checked +\[[ \d.]+s\] 223 checks: 221 pass, 2 fail, 0 warn, 30 skip")
        one(r"Summary semver requires new major version: 2 major and 0 minor checks failed")
        paths = re.findall(r"^  (.+?), previously in file .+$", text, re.M)
        names = ["struct pid_core::stable::categorical::SxAtom"]
        names.extend(f"field prob of struct SxPointwise{suffix}" for suffix in ("2", "3", "N"))
        require(Counter(paths) == Counter(names), "changed v0.9.0 migration")
    else:
        one(r"Checked +\[[ \d.]+s\] 223 checks: 223 pass, 30 skip")
        one("Summary no semver update required")
    one(rf"Finished +\[[ \d.]+s\] {package}")


def previous_release(current):
    """Check a prior stable 1.x tag only on its own release line."""
    if not current.startswith("1."):
        return None
    now = tuple(map(int, current.split(".")))
    earlier = {}
    for tag in git("tag", "--list", "v1.*").splitlines():
        if not re.fullmatch(r"v1\.(0|[1-9]\d*)\.(0|[1-9]\d*)", tag):
            continue
        key = tuple(map(int, tag[1:].split(".")))
        if key < now or (key == now and git("rev-parse", tag + "^{}") != git("rev-parse", "HEAD")):
            earlier[key] = tag
    if not earlier:
        return None
    tag = earlier[max(earlier)]
    revision = git("rev-parse", tag + "^{commit}")
    git("merge-base", "--is-ancestor", revision, "HEAD")
    require(version(git("show", revision + ":Cargo.toml")) == tag[1:], "tag and version differ")
    return revision, tag[1:]


def rejection(result, reason, *args):
    try:
        verify(result, *args)
    except ValueError as error:
        require(reason in str(error), f"unrelated failure {error}")
        return
    raise ValueError("the altered result was accepted")


def check_clients(env, revision, profiles):
    """Read the actual dependency selections made by cargo-semver-checks."""
    root = Path(env["CARGO_TARGET_DIR"]) / "semver-checks"
    extracted = root / ("git-" + revision)
    for clients, source in ((root, ROOT), (extracted, extracted / git("rev-parse", revision + "^{tree}"))):
        observed = []
        for manifest in clients.glob("local-*/Cargo.toml"):
            deps = tomllib.loads(manifest.read_text())["dependencies"]
            require(len(deps) == 1, "wrong dependency count")
            package, selected = next(iter(deps.items()))
            directory = (source / "crates" / package).resolve(strict=True)
            require(Path(selected["path"]).resolve(strict=True) == directory, "wrong source directory")
            if "features" in selected:
                spec = tomllib.loads((directory / "Cargo.toml").read_text())
                require(set(selected) == {"path", "features"} and len(spec["features"]) > 1
                        and sorted(selected["features"]) == sorted(spec["features"]),
                        "incomplete feature selection")
                observed.append((package, "all"))
            else:
                require(set(selected) == {"path"}, "wrong default features")
                observed.append((package, "default"))
        expected = PROFILES if clients == root else profiles
        require(Counter(observed) == Counter(expected), "wrong package profiles")


def challenge(result, package, revision, old, current):
    args = (package, revision, old, current)
    text = result[1]
    require(text.count("attribute_proc_macro_missing") == 1, "missing control rule")
    for before, after, reason in (
        ("attribute_proc_macro_missing", "auto_trait_impl_removed", "changed rule list"),
        ("223 checks: 223 pass", "0 checks: 0 pass", "Checked"),
        ("Summary no semver", "Summary wrong semver", "Summary"),
        ("Cloning " + revision, "Cloning " + RELEASE, "Cloning"),
        ("PASS", "FAIL", "unexpected rule outcome"),
        ("Parsing " + package, "Parsing other", "Parsing"),
        ("Finished [", "Interrupted [", "Finished"),
    ):
        require(before in text, "missing test input")
        rejection((0, text.replace(before, after, 1)), reason, *args)
    rejection((101, text), "unexpected tool exit 101", *args)
    rejection((0, ""), "Cloning", *args)
    rejection((0, text + text), "Cloning", *args)


def check(env):
    source = json.loads((ROOT / "release-scope-1.0.json").read_bytes())["api_snapshot_source"]
    require(source["commit_sha"] == REFERENCE and
            git("rev-parse", REFERENCE + "^{tree}") == source["tree_sha"], "wrong API reference")
    for revision in (REFERENCE, RELEASE):
        git("merge-base", "--is-ancestor", revision, "HEAD")
        require(version(git("show", revision + ":Cargo.toml")) == "0.9.0", "wrong baseline")
    current = version((ROOT / "Cargo.toml").read_text())
    baselines = [(REFERENCE, "0.9.0")]
    if previous := previous_release(current):
        baselines.append(previous)

    completed = []
    for revision, old in baselines:
        for package, features in PROFILES:
            result = compare(env, package, features, revision)
            try:
                verify(result, package, revision, old, current)
            except ValueError:
                print(result[1], flush=True)
                raise
            print(f"{revision} to current {current}, {package} {features}, 223 passed and 30 skipped",
                  flush=True)
            challenge(result, package, revision, old, current)
            completed.append((revision, package, features))
        check_clients(env, revision, PROFILES)
    require(completed[:3] == [(REFERENCE, "pid-core", "default"), (REFERENCE, "pid-core", "all"),
                              (REFERENCE, "pid-runlog", "default")]
            and len(completed) == 3 * len(baselines), "incomplete comparisons")

    # The tagged release has a real, documented incompatibility. Require every name.
    args = ("pid-core", RELEASE, "0.9.0", current)
    tagged = compare(env, "pid-core", "default", RELEASE)
    try:
        verify(tagged, *args, migration=True)
    except ValueError:
        print(tagged[1], flush=True)
        raise
    check_clients(env, RELEASE, [("pid-core", "default")])
    rejection(tagged, "unexpected tool exit 100", *args)
    # Reproduce the old false success on the same pair of source trees.
    empty = compare(env, "pid-core", "default", RELEASE, "major")
    require(empty[0] == 0 and "0 checks: 0 pass, 253 skip" in empty[1]
            and "assume major change" in empty[1] and "Starting 0 checks," in empty[1],
            "the prior failure did not reproduce")
    rejection(empty, "Checking pid-core", *args)
    print("Checked the generated package selections and rejected ten transcript changes per profile.")
    print("Found the removed SxAtom and three prob fields. Rejected the empty major comparison.")


def main():
    env = dict(os.environ, CARGO_TERM_COLOR="never")
    for command, version_text in (
        (["cargo", "semver-checks", "--version"], "cargo-semver-checks 0.49.0"),
        (["rustc", "--version"], "rustc 1.98.0 (88d9e12ae 2026-08-18)"),
    ):
        require(subprocess.check_output(command, cwd=ROOT, env=env, text=True, timeout=30).strip()
                == version_text, f"expected {version_text}")
    with TemporaryDirectory(prefix="pid-semver-") as target:
        check(dict(env, CARGO_TARGET_DIR=target))


if __name__ == "__main__":
    main()
