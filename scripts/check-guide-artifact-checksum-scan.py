#!/usr/bin/env python3
"""Test public checksums, a recorded command field and the secret scanner's policy."""
import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile


ORIGIN = "45c4ef6f037f4b826230a065aab563119a744df1"
IMAGE_ORIGIN = "747e606f4e3ec79d933b9b99bb3b660fb181808e"
WRIST_ORIGIN = "9b0b0269043b024f4a73739ca228d959afe2556a"
BEFORE_REPAIR = "8f1f9b6cabe0cedb91f87b94c231eed55461ffc3"
DEFAULT = "generic-api-key"
EXTRA = "indented-credential"
GUIDE = "audit/formal/latex/mathematical-results-guide-current/"
APPLICATION_PROFILE = GUIDE + "edition-2026-11-26-categorical-applications-and-measured-force-copy.json"
PROFILES = (
    GUIDE + "edition.json",
    GUIDE + "edition-2026-11-25-categorical-inputs-angular-decisions-and-neighbour-counts.json",
    GUIDE + "edition-2026-11-25-nested-categorical-and-signed-logarithm-bounds.json",
    GUIDE + "edition-2026-11-25-logarithm-library-and-numerical-checks.json",
    APPLICATION_PROFILE,
)
FIGURES = "audit/research/categorical-state-token/figures/"
# The first review commit contains these three published files and their first guide profile.
FILE_ROWS = (
    (FIGURES + "quoted-token-boundaries.pdf", 110),
    (FIGURES + "quoted-token-boundaries.svg", 111),
    ("output/pdf/categorical-state-token.pdf", 171),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "repeated key in a publication profile")
        result[key] = value
    return result


def git(repository, *words):
    return subprocess.check_output(["git", "-C", repository, *words])


def original_blob(repository, path, revision=ORIGIN):
    tree = git(repository, "ls-tree", "-z", revision, "--", path)
    mode, kind, rest = tree.split(b" ", 2)
    oid, returned_path = rest.split(b"\t", 1)
    require((mode, kind, returned_path) == (b"100644", b"blob", path.encode() + b"\0"),
            "original public regular file " + path)
    return git(repository, "cat-file", "blob", oid.decode())


def line_for(key, value):
    return "    " + json.dumps(key) + ": " + json.dumps(value) + ",\n"


def read_published_fields(repository):
    profile = original_blob(repository, PROFILES[0])
    originals = json.loads(profile, object_pairs_hook=unique_fields)["inputs"]
    result = {}
    for key, line_number in FILE_ROWS:
        value = hashlib.sha256(original_blob(repository, key)).hexdigest()
        require(originals[key] == value, "original guide value differs from the public file")
        require(profile.splitlines(keepends=True)[line_number - 1] == line_for(key, value).encode(),
                "original alert moved from its reviewed complete field")
        result[key] = value
    return result


def check_profiles(repository, originals):
    available = 0
    for name in PROFILES:
        path = repository / name
        if not path.exists() and name != PROFILES[0]:
            continue
        require(path.is_file() and not path.is_symlink(), "guide profile must be a regular file")
        if name == APPLICATION_PROFILE:
            original = git(repository, "show",
                           "7c300aa2d5c09227e24f311f2b7fae8777467f18:" + PROFILES[0])
            require(path.read_bytes() == original, "dated application guide changed")
        inputs = json.loads(path.read_bytes(), object_pairs_hook=unique_fields)["inputs"]
        for key, value in originals.items():
            if name == PROFILES[0] and key in inputs:
                item = repository / key
                require(item.is_file() and not item.is_symlink(), "current guide input: " + key)
                require(hashlib.sha256(item.read_bytes()).hexdigest() == inputs[key],
                        "current guide checksum differs from the file: " + key)
            if inputs.get(key) == value:
                available += 1
    return available


def native(binary, policy, root, report):
    report.unlink(missing_ok=True)
    run = subprocess.run(
        [binary, "dir", ".", "--config", policy, "--gitleaks-ignore-path", "/dev/null",
         "--redact", "--no-banner", "--report-format", "json", "--report-path", report],
        cwd=root, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, check=False, timeout=30,
    )
    require(run.returncode in (0, 1) and report.is_file(), "native scanner did not return a report")
    rows = json.loads(report.read_bytes())
    require(isinstance(rows, list) and (run.returncode == 1) == bool(rows),
            "native status disagrees with its redacted report")
    require(all(isinstance(row, dict) and row["RuleID"] in (DEFAULT, EXTRA) for row in rows),
            "unexpected scanner rule in the public checksum control")
    return Counter((row["File"], row["StartLine"], row["EndLine"], row["RuleID"]) for row in rows)


@dataclass(frozen=True)
class Case:
    label: str
    path: str
    content: str
    before: tuple
    after: tuple


def cases(key, value, replacement):
    original = line_for(key, value)
    altered = ("0" if value[0] != "0" else "1") + value[1:]
    other = line_for("test_access_" + "token", "fixture" + "0123456789abcdef" * 3)
    for name in PROFILES:
        yield Case("exact", name, original, (1,), ())
        yield Case("altered value", name, line_for(key, altered), (1,), (1,))
        yield Case("other published file value", name, line_for(key, replacement), (1,), (1,))
        yield Case("different full key", name, line_for("other/" + key, value), (1,), (1,))
        yield Case("other field before", name, other + original, (1, 2), (1,))
        yield Case("other field after", name, original + other, (1, 2), (2,))
        yield Case("other field on same line", name, original.rstrip() + other, (1, 1), (1, 1))
        yield Case("separate unknown extended value", name, original + line_for(key, value + "af"),
                   (1, 2), (2,))
    yield Case("other profile", GUIDE + "edition-other.json", original, (1,), (1,))
    yield Case("other directory", "other/" + PROFILES[0], original, (1,), (1,))


def trace_public_lines(repository):
    """Recover the two exact lines without depending on current line numbers."""
    image = "assets/figures/quoted-token-boundaries.png"
    value = hashlib.sha256(original_blob(repository, image, IMAGE_ORIGIN)).hexdigest()
    profile = original_blob(repository, PROFILES[0], IMAGE_ORIGIN)
    inputs = json.loads(profile, object_pairs_hook=unique_fields)["inputs"]
    require(inputs[image] == value, "original PNG checksum")
    entry = line_for(image, value)
    require(profile.splitlines(keepends=True)[103] == entry.encode(), "original PNG line")
    field = "actuator_intent_acceleration_mps2"
    wrist = "audit/research/wrist-command/"
    reader = wrist + "record_returns.py"
    source = original_blob(repository, reader, WRIST_ORIGIN).decode()
    assignment = " " * 12 + "key = " + json.dumps(field) + "\n"
    require(source.splitlines(keepends=True)[109] == assignment, "original command field")
    require('message["body"][key]' in source and 'frame["frame"][key]' in source,
            "original request and frame lookup")
    other = original_blob(repository, wrist + "runs.py", WRIST_ORIGIN).decode()
    require('message["body"][' + json.dumps(field) + ']' in other, "second command field lookup")
    return ((reader, assignment, "key", field), (PROFILES[0], entry, image, value))


def new_cases(path, original, key, value):
    """The two new exceptions accept one exact line each."""
    adjacent = line_for("test_access_" + "token", "fixture" + "0123456789abcdef" * 3)
    altered = ("7" if value[0] != "7" else "8") + value[1:]
    yield Case("exact", path, original, (1,), ())
    yield Case("preceding context", path, "before\n" + original, (2,), ())
    yield Case("changed value", path, original.replace(value, altered), (1,), (1,))
    yield Case("extended value", path, original.replace(value, value + "af"), (1,), (1,))
    yield Case("other name", path, original.replace(key, "access_" + key), (1,), (1,))
    yield Case("wrong path", "other/" + path, original, (1,), (1,))
    yield Case("path suffix", path + ".txt", original, (1,), (1,))
    yield Case("other indentation", path, " " + original, (1,), (1,))
    yield Case("other field before", path, adjacent + original, (1, 2), (1,))
    yield Case("other field after", path, original + adjacent, (1, 2), (2,))
    yield Case("same line left", path, adjacent.rstrip() + original, (1, 1), (1, 1))
    yield Case("same line right", path, original.rstrip() + adjacent, (1, 1), (1, 1))
    extended = original.replace(value, value + "ab")
    yield Case("extension before", path, extended + original, (1, 2), (1,))
    yield Case("extension after", path, original + extended, (1, 2), (2,))
    # Compare both sides of the original scanner's detection limit.
    for width in (0, 3, 4, 8, 12):
        split = adjacent.replace('": "', '":\n' + " " * width + '"')
        if width < 4:
            yield Case("split before", path, split + original, ((1, 2), 3), ((1, 2),))
            yield Case("split after", path, original + split, (1, (2, 3)), ((2, 3),))
        else:
            yield Case("indented before", path, split + original, (3,), ((1, 2, EXTRA),))
            yield Case("indented after", path, original + split, (1,), ((2, 3, EXTRA),))


def expected_rows(case, expectations):
    result = Counter()
    for entry in expectations:
        if isinstance(entry, int):
            entry = (entry, entry)
        start, end, *rule = entry
        result[case.path, start, end, rule[0] if rule else DEFAULT] += 1
    return result


def compare_cases(candidates, previous, policy, binary, root, report, size):
    seen = set()
    for case in candidates:
        require((case.path, case.content) not in seen, "repeated native case")
        seen.add((case.path, case.content))
        item = root / case.path
        item.parent.mkdir(parents=True, exist_ok=True)
        item.write_text(case.content, encoding="utf-8")
        for rules, expected in ((previous, case.before), (policy, case.after)):
            got = native(binary, rules, root, report)
            require(got == expected_rows(case, expected),
                    f"native result differs for {case.label} at {case.path} with {rules.name}")
        item.unlink()
    require(len(seen) == size, "native case count")
    return len(seen)


def check_policy_text(policy, binary, root, report):
    # The tool can skip its own configuration name. Read identical bytes as ordinary text.
    name = "policy-copy.toml"
    item = root / name
    data = policy.read_bytes()
    require(data and data.endswith(b"\n"), "empty or truncated policy")
    item.write_bytes(data)
    require(not native(binary, policy, root, report), "policy text produced a finding")
    marker = line_for("test_access_" + "token", "fixture" + "0123456789abcdef" * 3).encode()
    for contents, number in ((marker + data, 1), (data + marker, len(data.splitlines()) + 1)):
        item.write_bytes(contents)
        require(native(binary, policy, root, report) == Counter({(name, number, number, DEFAULT): 1}),
                "missing or unexpected finding in policy text control")
    item.unlink()


def run_checks(repository, binary, policy):
    version = subprocess.check_output([binary, "version"], text=True).strip()
    require(version == "8.30.1", "these finite checks require Gitleaks 8.30.1")
    originals = read_published_fields(repository)
    present = check_profiles(repository, originals)
    with tempfile.TemporaryDirectory(prefix="pid-rs-guide-checksums-") as tmp:
        base = Path(tmp)
        root = base / "source"
        root.mkdir()
        former = base / "original.toml"
        former.write_bytes(original_blob(repository, ".gitleaks.toml"))
        previous = base / "previous.toml"
        previous.write_bytes(original_blob(repository, ".gitleaks.toml", BEFORE_REPAIR))
        count = 0
        fields = list(originals)
        public = trace_public_lines(repository)
        require(len(fields) == 3 and len(public) == 2, "public field count")
        report = base / "findings.json"
        for index, key in enumerate(fields):
            replacement = originals[fields[(index + 1) % len(fields)]]
            count += compare_cases(cases(key, originals[key], replacement), former, policy,
                                   binary, root, report, 42)
        for row in public:
            count += compare_cases(new_cases(*row), previous, policy, binary, root, report, 24)
        require(count == 174, "total native case count")
        check_policy_text(policy, binary, root, report)
    print(f"Verified 3 original files, {present} matching entries, the PNG and the command field.")
    print(f"{count} paired native cases and three policy text controls.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scanner", type=Path, required=True)
    parser.add_argument("--repository", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--config", type=Path)
    args = parser.parse_args()
    repository = args.repository.resolve()
    policy = args.config.resolve() if args.config else repository / ".gitleaks.toml"
    run_checks(repository, args.scanner.resolve(), policy)


if __name__ == "__main__":
    main()
