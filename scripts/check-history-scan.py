"""Test the history command with public checksums, then scan fetched refs on request."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / ".gitleaks.toml"
IGNORE = ROOT / ".gitleaksignore"
PRIOR = "7ae321a745231fbf180e1499b194edaafad41d73"
CHANGES = {
    "6a9f087be84bc21a89ff51e7da8e626e6883d73e": 2,
    "287a2857269102eac6b17b0a7d752d7b2b67b4cd": 1,
    "6c56afc5b692c0b16623b045b5cb7f0332666482": 1,
}
PARENTS = "--full-history --diff-merges=separate --no-renames"
FETCHED = f"--all {PARENTS}"
FILES = [
    f"audit/research/{study}/stock/contract/RUNTIME.json"
    for study in ("categorical-counted-events", "categorical-state-arrays",
                  "categorical-whole-count-input", "nested-categorical-sources")
] + [
    f"audit/research/signed-log-certificate-enclosure/{part}/fixed/RUNTIME.json"
    for part in ("formal", "grid")
]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def git(repo, *args, data=b""):
    return subprocess.run(
        ["git", *args], cwd=repo, input=data, stdout=subprocess.PIPE,
        timeout=120, check=True,
    ).stdout


def pinned(data, digest):
    require(hashlib.sha256(data).hexdigest() == digest, "review the changed reference file")
    return data


def scan(exe, repo, config, options, expected, minimum):
    """Report counts only. Avoid copying any real match to the job log."""
    with TemporaryDirectory() as directory:
        report = Path(directory) / "observations.json"
        run = subprocess.run(
            [exe, "git", "--redact=100", "--no-banner", "--no-color",
             "--config", config, "--gitleaks-ignore-path", IGNORE,
             "--report-format", "json", "--report-path", report,
             f"--log-opts={options}", "."],
            cwd=repo, capture_output=True, timeout=220,
        )
        log = run.stderr + run.stdout
        counts = re.findall(rb"\b([0-9]+) commits? scanned\.", log)
        require(len(counts) == 1 and int(counts[0]) >= minimum and
                re.search(rb"\bscanned ~[1-9]\d* bytes\b", log) and
                not re.search(rb"\b(ERR|FTL|error:|fatal:)", log, re.I),
                f"missing or incomplete scan for {options}, exit {run.returncode}")
        observations = json.loads(report.read_bytes())
        require(type(observations) is list and run.returncode == int(bool(expected))
                and len(observations) == sum(expected.values()),
                f"unexpected status or findings for {options}, inspect locally with redaction")
        found = Counter()
        for row in observations:
            require(row["RuleID"] == "generic-api-key" and row["Secret"] == "REDACTED"
                    and type(row["StartLine"]) is int and row["StartLine"] == row["EndLine"],
                    "unexpected diagnostic")
            found[row["Commit"], row["File"], row["StartLine"]] += 1
        require(found == expected, f"wrong locations or counts for {options}")
        return int(counts[0])


def fixture(repo, exe, before, lines):
    git(repo, "init", "--quiet", "--initial-branch=main", "--template=")
    git(repo, "config", "user.name", "Local scanner fixture")
    git(repo, "config", "user.email", "fixture@example.invalid")

    def commit(files, *parents):
        git(repo, "read-tree", "--empty")
        for path, data in files.items():
            obj = git(repo, "hash-object", "-w", "--stdin", data=data).decode().strip()
            git(repo, "update-index", "--add", "--cacheinfo", "100644", obj, path)
        tree = git(repo, "write-tree").decode().strip()
        args = [item for parent in parents for item in ("-p", parent)]
        return git(repo, "commit-tree", tree, *args, "-m", "Test").decode().strip()

    public = b"".join(lines.values())
    clean = dict.fromkeys(FILES, public)
    root = commit(clean)
    git(repo, "update-ref", "refs/heads/main", root)
    control = Counter((root, f, n) for f in FILES[3:] for n in range(1, 21))
    scan(exe, repo, before, FETCHED, control, 1)
    scan(exe, repo, POLICY, FETCHED, Counter(), 1)

    # All three parents have a change. The merge itself introduces another file.
    # The final tree is identical to the clean root.
    changed = re.sub(rb'([0-9a-f])",\n', lambda m: (b"1" if m[1] == b"0" else b'0') + b'",\n', public)
    require(sum(a != b for a, b in zip(public, changed, strict=True)) == 20,
            "each altered checksum must differ in one digit")
    first = commit(dict.fromkeys(FILES, changed), root)
    marker = next(iter(lines.values()))
    second = commit({**clean, "other.json": marker}, root)
    third = commit({**clean, FILES[-1]: public + b"x " + marker}, root)
    merged = commit({**clean, "merge.json": public}, first, second, third)
    tip = commit(clean, merged)
    git(repo, "update-ref", "refs/heads/main", tip, root)
    branches = Counter((first, f, n) for f in FILES for n in range(1, 21))
    branches[second, "other.json", 1] += 1
    branches[third, FILES[-1], 21] += 1
    extra = Counter((merged, "merge.json", n) for n in range(1, 21))
    scan(exe, repo, POLICY, "--all", branches, 4)
    scan(exe, repo, POLICY, "--all --full-history --diff-merges=first-parent",
         branches + extra, 5)
    scan(exe, repo, POLICY, FETCHED, branches + extra + extra + extra, 5)
    print("Gitleaks controls passed for 60 reference hits, 0 clean hits and 122/142/182 history hits")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scanner", type=Path, required=True)
    parser.add_argument("--scan", action="store_true", help="Also test prior history and scan this checkout")
    args = parser.parse_args()
    exe = args.scanner.resolve(strict=True)
    require(subprocess.check_output([exe, "version"], timeout=10).strip() == b"8.30.1",
            "use the reviewed Gitleaks version")
    require(git(ROOT, "rev-parse", "--is-shallow-repository") == b"false\n",
            "fetch the full history first")
    git(ROOT, "merge-base", "--is-ancestor", PRIOR, "HEAD")
    pinned(IGNORE.read_bytes(), "511e3fcac4442c2833651afa498b74678f36a5600dc1ffeebdbfb45c2c795f53")
    original = pinned(git(ROOT, "show", PRIOR + ":.gitleaks.toml"),
                      "563c7049aa3575f62b10e9b56e955b5e0a51ca243411b27ebd72f4864bf35f58")
    inventory = pinned((ROOT / FILES[0]).read_bytes(),
                       "b8853d653bfade354875ac96e1f3be09a0a5953d215a03efc6fac5e08de42e05")
    require(all((ROOT / f).read_bytes() == inventory for f in FILES), "changed Lean inventory")
    lines = {n: b for n, b in enumerate(inventory.splitlines(keepends=True), 1)
             if re.search(rb"/(?:Consumers/(?:Monadic/)?Access|System/CancelToken)\.", b)}
    require(len(lines) == 20, "expected 20 public digests")
    with TemporaryDirectory() as directory:
        before = Path(directory) / "previous.toml"
        before.write_bytes(original)
        repo = Path(directory) / "test"
        repo.mkdir()
        fixture(repo, exe, before, lines)
        if args.scan:
            # Positive control on the actual historical merges with the former policy.
            expected = Counter()
            for commit, copies in CHANGES.items():
                for path in FILES[3:]:
                    require(git(ROOT, "show", f"{commit}:{path}") == inventory,
                            "nonmatching historical file")
                    for n in lines:
                        expected[commit, path, n] = copies
            require(sum(expected.values()) == 240, "wrong historical comparison")
            scan(exe, ROOT, before, f"{PARENTS} {PRIOR}", expected, 471)
            print("Prior policy reproduced 240 matches on the three reviewed merges")
            total = scan(exe, ROOT, POLICY, FETCHED, Counter(), 471)
            print(f"Gitleaks scanned {total} commits on fetched refs and reported no matches")


if __name__ == "__main__":
    main()
