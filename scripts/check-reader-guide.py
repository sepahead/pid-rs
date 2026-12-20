#!/usr/bin/env python3
"""Check discovery and report pairing from the index. Run after staging the guides."""
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
import json
import re
import runpy
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
PARSER = runpy.run_path(str(ROOT / "scripts/check-publication-links.py"))
README = "README.md"
INDEX = "READING_INDEX.md"
REGISTER = "scripts/check-formal-pdf-set.sh"
MAP = "audit/research/result-map/"
FAILED = "output/pdf/research-reader-contract-v2-draft/FAILED_UNQUALIFIED_DRAFT.pdf"
STATUS = "output/pdf/research-reader-contract-v2-draft/STATUS.md"
EARLIER = "output/pdf/angular-relative-bound-20261005/relative-error.pdf"
EXTRAS = {
    "Cargo.toml", "CITATION.cff", "method-catalog.json", "justfile",
    "crates/pid-core/src/lib.rs", "crates/pid-core/tests/centered_moments.rs",
    "audit/evidence/assurance-registry.json", "audit/research/sensor-decisions/EXTENSION.md",
    "audit/evidence/source-partition-bounds-correction-2026-11-18.md",
    "audit/evidence/source-partition-sign-margin-2026-11-19.md",
    "claims/SX-SUPPORT-FREE-CONTINUITY-001/obligations.md",
    "claims/SX-SUPPORT-FREE-CONTINUITY-001/evidence-matrix.md",
    "claims/SX-CERTIFIED-AVERAGED-PID3-001/evidence-adjudication-index.md",
    "scripts/check-reader-guide.py", "scripts/check-reader-examples.py", INDEX, REGISTER, STATUS, EARLIER,
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def required(paths):
    result = set(EXTRAS)
    for name in paths:
        p = PurePosixPath(name)
        parts = p.parts
        if p.name == README or (len(parts) == 1 and p.suffix.lower() in {".md", ".markdown", ".pdf"}
                                and name != "CLAUDE.md"):
            result.add(name)
        if parts[0] == "crates" and ("/examples/" in name or "/src/bin/" in name
                                     or "/benches/" in name or name.endswith("/src/main.rs")):
            if p.suffix == ".rs":
                result.add(name)
        if parts[:2] in {("audit", "formal"), ("audit", "research")}:
            if len(parts) == 3 and p.suffix == ".md":
                result.add(name)
            if len(parts) == 4 and p.name in {"EXPOSITION.md", "OVERVIEW.md", "PUBLICATION.md",
                                             "SUMMARY.md", "EXPOSITION.current.md"}:
                result.add(name)
        if parts[0] == "claims" and p.name in {"revision-index.md", "evidence-adjudication-index.md"}:
            result.add(name)
    return result


def registered(text):
    """Read the three literal bash arrays. Never execute the input."""
    def array(key):
        marker = "STANDALONE_" + key + "=("
        require(text.count(marker) == 1, "missing or repeated inventory " + key)
        lines = text.split(marker)[1].split("\n)\n", 1)[0].splitlines()
        values = []
        for line in lines[1:]:
            m = re.fullmatch(r'  "([-a-zA-Z0-9._/]+)"', line)
            require(m is not None, "unknown inventory syntax")
            values.append(m[1])
        require(lines and not lines[0] and values, "empty inventory")
        return values

    latex = array("LATEX_PAPERS")
    inputs = array("MARKDOWN_SOURCES")
    papers = array("MARKDOWN_PAPERS")
    require(len(papers) == len(inputs), "unpaired source")
    pairs = list(zip(papers, inputs, strict=True))
    pairs.extend((stem, "audit/formal/latex/" + stem + ".tex") for stem in latex)
    result = {"output/pdf/" + stem + ".pdf": src for stem, src in pairs}
    require(len(result) == len(pairs), "duplicate report")
    return result


def labelled_links(node):
    if isinstance(node, dict):
        if node.get("t") == "Link":
            require(PARSER["inline_text"](node["c"][1]).strip(), "empty link label")
        for value in node.values():
            labelled_links(value)
    elif isinstance(node, list):
        for value in node:
            labelled_links(value)


def extract(pandoc, name, text):
    src = PurePosixPath(name)
    doc = PARSER["parse_markdown"](pandoc, src, text.encode())
    labelled_links(doc)
    return PARSER["extract_markdown"](src, doc)[0]


def validate(paths, data, pandoc):
    reports = registered(data[REGISTER])
    actual = {name for name in paths if name.startswith("output/pdf/") and name.lower().endswith(".pdf")}
    require(actual == set(reports) | {FAILED, EARLIER}, "report inventory differs")
    needed = required(paths)
    for group in ("claims", "audit/research"):
        prefixes = {name[len(group) + 1:].split("/")[0] for name in paths
                    if name.startswith(group + "/") and "/" in name[len(group) + 1:]}
        require(prefixes, "no families in " + group)
        for folder in prefixes:
            require(any(name.startswith(group + "/" + folder + "/") for name in needed),
                    "no entry point for " + folder)

    root = extract(pandoc, README, data[README])
    index = extract(pandoc, INDEX, data[INDEX])
    require(any(x.target == INDEX and x.kind == "markdown-link" for x in root),
            "index detached")
    require(any(x.target == "assets/logo-dark.svg" and x.kind == "html-srcset" for x in root)
            and any(x.target == "assets/logo-light.svg" and x.kind == "html-src" for x in root),
            "logo alternatives")
    links = [x.target.split("#", 1)[0] for x in root + index if x.kind == "markdown-link"]
    for item in root + index:
        local = PARSER["classify_target"](item.source, item.target)
        require(not local or str(local.path) != FAILED, "unqualified draft")
    history = data[INDEX].splitlines()
    marker = "## Earlier work and failed attempts"
    require(history.count(marker) == 1, "history heading")
    historical = history.index(marker) + 1
    draft = [item for item in index if item.target == STATUS and item.kind == "markdown-link"]
    require(len(draft) == 1 and draft[0].line > historical and
            "[failed draft and reasons for rejection](" + STATUS + ")" in history[draft[0].line - 1],
            "draft status")
    lines = defaultdict(list)
    for x in index:
        if x.kind == "markdown-link":
            lines[x.line].append(x.target)
    counts = Counter()
    for line, targets in lines.items():
        for pdf in targets:
            if pdf in reports:
                require(targets == [reports[pdf], pdf], "wrong source for " + pdf)
                require(history[line - 1].startswith("| "), "report outside table")
                if "/ksg-m1a-composite-" in pdf:
                    require(line > historical and "Historical KSG" in history[line - 1],
                            "historical status")
                counts[pdf] += 1
    require(counts == Counter(reports.keys()), "report rows differ")
    needed |= set(reports.values()) | set(reports)
    require(not needed - paths, "missing file " + str(sorted(needed - paths)))
    require(not needed - set(links), "missing route " + str(sorted(needed - set(links))))
    map_check = runpy.run_path(str(ROOT / MAP / "check.py"))
    topics = json.loads(data[MAP + "topics.json"], object_pairs_hook=map_check["unique"])
    total = sum(len(t["statements"]) for t in topics.values())
    require(data[README].count(f"map groups {total} selected") == 1 and
            data[MAP + README].count(f"each of {total} selected") == 1, "map totals")
    version = tomllib.loads(data["Cargo.toml"])["workspace"]["package"]["rust-version"]
    require(f"Rust {version} or later" in data[README] and f"(MSRV) is {version}." in data[README],
            "minimum Rust version")
    require(re.findall(r"^```rust(.*)$", data[README], re.M) == ["", "", ""],
            "runnable examples")
    return len(needed), len(reports), total


def self_test(paths, data, pandoc):
    tests = 0

    def reject(expected, name=INDEX, before="", after="", add=""):
        nonlocal tests
        require(add or (before and before in data[name] and before != after), "inactive control")
        changed = dict(data)
        if before:
            changed[name] = changed[name].replace(before, after)
        try:
            validate(paths | ({add} if add else set()), changed, pandoc)
        except ValueError as exc:
            if not str(exc).startswith(expected):
                raise
            tests += 1
        else:
            raise RuntimeError("accepted mutation " + expected)

    reject("report inventory", add="output/pdf/new.pdf")
    reject("missing route", add="audit/research/new/README.md")
    reject("no entry point", add="audit/research/hidden/run.py")
    reject("missing route", add="crates/pid-core/examples/new.rs")
    reject("index detached", README, INDEX, README)
    reject("logo alternatives", README, "logo-dark.svg", "logo-light.svg")
    reject("map totals", README, "map groups ", "map groups 1")
    reject("minimum Rust", README, "(MSRV) is ", "(MSRV) is 0")
    reject("runnable examples", README, "```rust\n", "```rust,ignore\n")
    reject("unqualified draft", INDEX, STATUS, FAILED)
    reject("unqualified draft", INDEX, STATUS, "./" + FAILED)
    reject("draft status", INDEX, "failed draft and reasons for rejection", "current contract")
    reject("historical status", INDEX, "Historical KSG", "Current KSG")
    example = "[Timing workloads](crates/pid-core/benches/estimators.rs)"
    reject("missing route", INDEX, example, "")
    reject("missing route", INDEX, example, "`" + example + "`")
    reject("missing route", INDEX, example, "<!-- " + example + " -->")
    reject("empty link label", INDEX, example, example.replace("Timing workloads", ""))
    pdf = "output/pdf/angular-unit-boundary.pdf"
    reject("wrong source", INDEX, pdf, "output/pdf/angular-quadrature-grid.pdf")
    reject("wrong source", INDEX, "angular-unit-boundary/EXPOSITION.md",
           "angular-quadrature-grid/EXPOSITION.md")
    row, = [v for v in data[INDEX].splitlines() if pdf in v]
    reject("report rows differ", INDEX, row, row + "\n" + row)
    reject("report rows differ", INDEX, row, "")
    reject("duplicate report", REGISTER, '"angular-unit-boundary"', '"angular-quadrature-grid"')
    require(tests == 22, "wrong control total")
    print(tests, "guide changes rejected for the expected reasons")


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("use no argument or --self-test")
    require(PARSER["repository_root"]() == ROOT, "repository root")
    pandoc = PARSER["pandoc_executable"](ROOT)
    entries = PARSER["read_index"](ROOT)
    paths = {str(p) for p in entries}
    data = {}
    for key in (README, INDEX, REGISTER, "Cargo.toml", MAP + README, MAP + "topics.json"):
        path = PurePosixPath(key)
        blob = PARSER["read_blob"](ROOT, entries[path])
        require(blob == PARSER["read_stable_worktree_file"](ROOT, path), "unstaged " + key)
        data[key] = blob.decode()
    n, m, total = validate(paths, data, pandoc)
    print(n, "required targets,", m, "paired reports,", total, "selected statements")
    if sys.argv[1:]:
        self_test(paths, data, pandoc)


if __name__ == "__main__":
    main()
