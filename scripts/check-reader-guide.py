#!/usr/bin/env python3
"""Check discovery and report pairing from the index. Run after staging the guides."""
from collections import Counter, defaultdict
from hashlib import sha256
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
        if parts[0] == "output" and p.suffix.lower() in {".md", ".markdown"}:
            result.add(name)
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
            if parts[1] == "research" and p.name == "RESULTS.md":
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


def labelled_links(node, labels, headings, line=1, table=False):
    if isinstance(node, dict):
        line = PARSER["node_line"](node, line)
        kind = node.get("t")
        if kind == "Link":
            text = PARSER["inline_text"](node["c"][1]).strip()
            require(text, "empty link label")
            labels[line].append((text, node["c"][2][0], table))
        if kind == "Header":
            headings[line] = PARSER["inline_text"](node["c"][2])
        for value in node.values():
            labelled_links(value, labels, headings, line, table or kind == "Table")
    elif isinstance(node, list):
        for value in node:
            labelled_links(value, labels, headings, line, table)


def extract(pandoc, name, text):
    src = PurePosixPath(name)
    doc = PARSER["parse_markdown"](pandoc, src, text.encode())
    labels, headings = defaultdict(list), {}
    labelled_links(doc, labels, headings)
    return PARSER["extract_markdown"](src, doc)[0], labels, headings, doc


APPLICATIONS = MAP + "applications.json"
ROUTES = "9fbca94f934c60bc00fb28f2710eac63533f3cd0af724a431effe830f234d1c8"


CREDITS = ("PID", "MGW", "pid-rs")
CREDIT_HEADING = "How did PID, MGW and pid-rs contribute?"


def rendered_rows(doc):
    """Index the third cells of visible application tables by source line."""
    found = {}
    for table in doc["blocks"]:
        if table["t"] != "Table":
            continue
        _, _, columns, header, bodies, _ = table["c"]
        if not PARSER["inline_text"](header).endswith(CREDIT_HEADING):
            continue
        require(len(columns) == 3 and len(header[1]) == 1 and
                PARSER["inline_text"](header[1][0][1][2]) == CREDIT_HEADING,
                "application table columns")
        for _, _, _, rows in bodies:
            for _, cells in rows:
                require(len(cells) == 3 and len(cells[0][4]) == 1, "application table cells")
                first = cells[0][4][0]
                require(first["t"] == "Plain" and first["c"], "application question")
                line = PARSER["node_line"](first["c"][0], 0)
                require(line and line not in found, "application row position")
                found[line] = cells[2][4]
    return found


def check_answers(blocks, title, answers):
    """Check all three visible labels and their own text, including link labels."""
    message = "application role " + title
    require(set(answers) == set(CREDITS) and len(blocks) == 1 and blocks[0]["t"] == "Plain", message)

    def unwrap(nodes):
        for node in nodes:
            if node["t"] == "Span":
                yield from unwrap(node["c"][1])
            else:
                yield node

    parts = [[]]
    for node in unwrap(blocks[0]["c"]):
        if node["t"] == "RawInline":
            require(node["c"] == ["html", "<br>"], message)
            parts.append([])
        else:
            parts[-1].append(node)
    require(len(parts) == len(CREDITS), message)
    for name, part in zip(CREDITS, parts, strict=True):
        require(len(part) >= 3 and part[0]["t"] == "Strong" and
                PARSER["inline_text"](part[0]) == name + "." and part[1]["t"] == "Space" and
                all(x["t"] in {"Link", "Str", "Space"} for x in part[2:]), message)
        answer = PARSER["inline_text"](part[2:])
        require(answer.strip() and answer == answers[name], message + " / " + name)


def check_applications(raw, topics, source, visible, headings, doc):
    require(sha256(raw.encode()).hexdigest() == ROUTES, "application register changed")
    routes = json.loads(raw)
    titles = {group + str(i): statement[1] for group, topic in topics.items()
              for i, statement in enumerate(topic["statements"], 1)}
    uses, links, order = routes["applications"], routes["links"], routes["order"]
    require(len(uses) == 21 and set(routes["table_sha256"]) == set(uses) and
            Counter(routes["table_order"]) == Counter(uses.keys()) and set(uses) == set(routes["contribution"]) and
            set(routes["explain"]) == set(order) and len(set(order)) == len(order) == 10 and
            set(routes["return"]) == set(order) <= set(links) <= titles.keys() and
            set(uses) == set(routes["decisions"]) == set(routes["answers"]) and
            {code for row in uses.values() for code in row} == set(links), "application coverage")
    lines = [""] + source.splitlines()

    def heading(title):
        require(lines.count(title) == 1, "application heading " + title)
        number = lines.index(title)
        require(headings.get(number) == title.lstrip("# "), "hidden heading " + title)
        return number

    start = heading("## What worked in applications?")
    table = heading("## Ten mathematical results and the decisions they support")
    evidence = heading("### How to read the evidence")
    end = heading("## Two shorter decision examples")
    require(end < heading("## What pid-rs adds to shared exclusions"), "decision examples")
    require(start < table < evidence < end, "application order")
    seen, material = [], []
    section = None
    for i in range(start + 1, table):
        if lines[i].startswith("### "):
            name = heading(lines[i])
            section = "#" + PARSER["github_slug"](headings[name])
        if not (lines[i].startswith("| ") and "](" in lines[i]):
            continue
        row = visible.get(i, [])
        require(row and all(cell[2] for cell in row), "hidden application row")
        title, target, _ = row[0]
        require(title in uses and [target, section] == routes["decisions"][title],
                "application evidence " + title)
        seen.append(title)
        material.append(lines[i])
        got = [(match[1], url) for label, url, _ in row
               if (match := re.match(r"^([A-J][1-9]\d*)\b", label))]
        require(got == [(code, links[code]) for code in uses[title]], "application results " + title)
    require(Counter(seen) == Counter(uses.keys()), "application rows")
    require(seen == routes["table_order"], "application order in table")
    cells = rendered_rows(doc)
    positions = [i for i in range(start + 1, table) if lines[i] in material]
    require(set(cells) == set(positions), "application table header")
    for pos, (title, line, index) in enumerate(zip(seen, material, positions, strict=True), 1):
        lead = f"| **{pos}. [" if pos <= 10 else "| ["
        require(line.startswith(lead + title + "]("), "application rank " + title)
        check_answers(cells[index], title, routes["answers"][title])
        # Bind the reviewed conclusions as well as the decision and links.
        # This detects drift. The numerical studies must be checked separately.
        require(sha256(line.encode()).hexdigest() == routes["table_sha256"][title],
                "application wording " + title)

    first_ten = seen[:10]
    require(set(routes["cases"]) == set(first_ten) and
            set(routes["basis_sha256"]) == set(order), "ranked context keys")
    issues = [routes["cases"][title] for title in first_ten]
    place = [heading("### " + item["heading"]) for item in issues]
    tail = heading("### Why add mathematics, statistics and software?")
    app = heading("### Ten applications in order of practical importance")
    other = heading("### Other recorded data and simulations")
    row_numbers = positions
    require(len(row_numbers) == 21 and start < app < row_numbers[0] and
            row_numbers[9] < min(place) and place == sorted(set(place)) and
            place[-1] < tail < other < row_numbers[10], "ranked case order")

    def block(lo, hi):
        return sha256(("\n".join(lines[lo:hi]) + "\n").encode()).hexdigest()

    # Each link at the top and each link in the table has to survive rendering.
    for j, (item, a, b) in enumerate(zip(issues, place, place[1:] + [tail], strict=True)):
        url = "#" + PARSER["github_slug"](headings[a])
        require(visible[row_numbers[j]].count(("How it works", url, True)) == 1,
                "ranked example link " + str(j + 1))
        if j < 3:
            require(sum(to == url and not cell for i in range(1, start)
                        for _, to, cell in visible.get(i, [])) == 1, "opening route " + str(j + 1))
        require(block(a, b) == item["sha256"], "ranked example text " + str(j + 1))
    first_count = [i for i in range(1, start) if lines[i].startswith("- **") and
                   " selected statements** include " in lines[i]]
    require(len(first_count) == 1 and block(1, first_count[0]) == routes["entry_sha256"],
            "opening examples")
    require(block(app, row_numbers[0]) == routes["intro_sha256"], "methods and software scope")
    compare = [i for i in range(tail, other) if lines[i].startswith("**When other summaries")]
    require(len(compare) == 1 and block(tail, compare[0]) == routes["tools_sha256"],
            "purpose of the extensions")

    ranks = [i for i in range(table + 1, evidence) if lines[i].startswith("| ") and "](" in lines[i]]
    starts = [i for i in range(evidence + 1, end) if lines[i].startswith("### ")]
    require(len(ranks) == len(starts) == len(order), "rank count")
    for pos, (code, row, a, b) in enumerate(zip(order, ranks, starts, starts[1:] + [end], strict=True), 1):
        heading(lines[a])
        prefix = f"{pos}. "
        question = headings[a].removeprefix(prefix)
        require(lines[row].startswith(f"| {pos} | [") and headings[a].startswith(prefix) and
                visible.get(row) == [(code + ". " + question, links[code], True)] and
                links[code] == "#" + PARSER["github_slug"](headings[a]), "rank route " + code)
        basis = [i for i in range(a + 1, b) if lines[i].startswith("**Starting point and gap.** ")]
        require(basis == [a + 2] and
                sha256(lines[basis[0]].encode()).hexdigest() == routes["basis_sha256"][code],
                "statement basis " + code)
        section_text = " ".join(" ".join(lines[a + 1:b]).split())
        require(section_text.count(f"**{code}. {titles[code]}.**") == 1, "rank statement " + code)
        first = [i for i in range(a + 1, b) if lines[i].startswith("**Explain first.**")]
        require(len(first) == 1, "prerequisite paragraph " + code)
        left = first[0]
        right = next((i for i in range(left, b) if not lines[i].strip()), b)
        actual = [link for i in range(left, right) for link in visible.get(i, [])]
        expected = [(k, links[k] if k in order else MAP + "SCOPE.md#" + k.lower(), False)
                    for k in routes["explain"][code]]
        require(actual == expected, "prerequisite links " + code)
        returns = [i for i in range(a + 1, b) if lines[i].startswith("**Application.**")]
        require(len(returns) == 1 and len(visible.get(returns[0], [])) == 1 and
                visible[returns[0]][0][1] == routes["return"][code] and
                any(code in uses[key] and routes["decisions"][key][1] == routes["return"][code]
                    for key in uses), "application return " + code)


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

    root, visible, headings, doc = extract(pandoc, README, data[README])
    index, index_labels, _, _ = extract(pandoc, INDEX, data[INDEX])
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
    for old in (True, False):
        name = "Earlier" if old else "Current"
        pdf = "output/pdf/mathematical-results-guide" + ("" if old else "-current") + ".pdf"
        expected = f"| {name} mathematical results guide | [Source]({reports[pdf]}) | [PDF]({pdf}) |"
        require(any(h == expected and (i > historical if old else i < historical)
                    and lines[i] == [reports[pdf], pdf] for i, h in enumerate(history, 1)), "guide edition")
    old_print = [(i, label) for i, entries in index_labels.items()
                 for label, url, _ in entries if url == EARLIER]
    require(len(old_print) == 1 and old_print[0][0] > historical and
            old_print[0][1] == "earlier print, later rebuilt", "print edition")
    needed |= set(reports.values()) | set(reports)
    require(not needed - paths, "missing file " + str(sorted(needed - paths)))
    require(not needed - set(links), "missing route " + str(sorted(needed - set(links))))
    map_check = runpy.run_path(str(ROOT / MAP / "check.py"))
    topics = json.loads(data[MAP + "topics.json"], object_pairs_hook=map_check["unique"])
    total = sum(len(t["statements"]) for t in topics.values())
    require(data[README].count(f"map groups {total} selected") == 1 and
            data[MAP + README].count(f"each of {total} selected") == 1, "map totals")
    check_applications(data[APPLICATIONS], topics, data[README], visible, headings, doc)
    for part in (
        "identifies twelve other entries used at the first step of these ten",
        "14 of the 103 entries. The two rankings together name 20 entries.",
        "Including the suggested reading, first steps and comparisons gives 42.",
        "The answer applies to a simulator\nonly if its possible states, exports and faults satisfy that model.",
        "Lean checks the\n[strict inequalities](audit/research/component-bounds/Nested.lean#L59)",
    ):
        require(data[README].count(part) == 1, "range of the review")
    for section in ("How do the tests know the right answer?", "Which checks support the numbers?"):
        require(list(headings.values()).count(section) == 1, "visible review " + section)
    for label, suffix in (("proof map", ""), ("ten applications and their checks", "#what-supports-each-application")):
        expected = (label, MAP + "DEPENDENCIES.md" + suffix, False)
        require(sum(row.count(expected) for row in visible.values()) == 1, "visible map " + label)
    # A source match cannot distinguish an assertion from a hidden comment.
    paragraphs = [PARSER["inline_text"](item["c"]) for block in doc["blocks"]
                  if block["t"] == "Div" for item in block["c"][1] if item["t"] == "Para"]
    for phrase in ("identifies twelve other entries used at the first step of these ten",
                   "14 of the 103 entries. The two rankings together name 20 entries.",
                   "Including the suggested reading, first steps and comparisons gives 42.",
                   "The answer applies to a simulator only if its possible states, exports and faults satisfy that model.",
                   "Lean checks the strict inequalities for a positive component with at least two widths."):
        require(sum(p.count(phrase) for p in paragraphs) == 1, "hidden range of the review")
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
    reject("missing route", add="output/new-result.md")
    reject("missing route", add="output/unpublished/study.MARKDOWN")
    reject("guide edition", INDEX, "Earlier mathematical results guide", "Current mathematical results guide")
    reject("guide edition", INDEX, "Current mathematical results guide", "Earlier mathematical results guide")
    reject("print edition", INDEX, "earlier print, later rebuilt", "current formal proof")
    reject("application register", APPLICATIONS, '"G13"', '"G2"')
    reject("application evidence", README, "[What must a sensor send?]", "[What can a sensor predict?]")
    app, = [v for v in data[README].splitlines() if v.startswith("| **5. [Did a simulator")]
    reject("application rows", README, app + "\n", "")
    reject("application rows", README, app, app + "\n" + app)
    target = "[G2 limits errors after renaming](#1-can-a-reader-recover-the-labels)"
    for hidden in ("", "`" + target + "`", "<!-- " + target + " -->",
                   target.replace("G2 ", "G1 "), target.replace("#1-can-a-reader-recover-the-labels",
                                                                 "#2-what-must-a-controller-retain")):
        reject("application results", README, target, hidden)
    reject("rank route", README, "| 1 | [G2. Can a reader recover", "| 1 | [G1. Can a reader recover")
    reject("rank count", README, "### 2. What must a controller retain?", "## 2. What must a controller retain?")
    reject("rank statement", README, "**G2. Sharp bound", "**G2. Loose bound")
    reject("application return", README, "[simulation of spike delivery](#ten-applications-in-order-of-practical-importance)",
           "[simulation of spike delivery](#which-checks-support-the-numbers)")
    reject("application role", README, app, app.replace("**pid-rs.**", "**Proof of failure.**"))
    reject("prerequisite paragraph", README, "**Explain first.** Show an example",
           "**To understand.** Show an example")
    needed = "[A8](audit/research/result-map/SCOPE.md#a8)"
    for hidden in ("", "`" + needed + "`", "<!-- " + needed + " -->",
                   needed.replace("[A8]", "[A9]"), needed.replace("#a8", "#a9")):
        reject("prerequisite links", README, needed, hidden)
    route = "[C5](#4-can-a-reader-check-a-reported-sign)"
    wrong = "[C5](#2-what-must-a-controller-retain)"
    for reason, line in (("prerequisite links", " supplies a check for three inputs."),
                         ("application results", " proves the file case.")):
        require(data[README].count(route + line) == 1, "specific C5 link")
        reject(reason, README, route + line, wrong + line)
    for part, changed in (
        ("twelve other entries used", "ten other entries used"),
        ("rankings together name 20 entries.", "rankings together name 40 entries."),
        ("first steps and comparisons gives 42.", "first steps and comparisons gives 41."),
        ("only if its possible states", "even if its possible states"),
        ("[strict inequalities](audit/research/component-bounds/Nested.lean#L59)",
         "[weak inequalities](audit/research/component-bounds/Nested.lean#L59)"),
    ):
        reject("range of the review", README, part, changed)
    reject("visible map proof map", README, "[proof map](" + MAP + "DEPENDENCIES.md)",
           "[proof map](" + MAP + "SCOPE.md)")
    mri, = [v for v in data[README].splitlines() if v.startswith("| [Can a brain scan retain")]
    reject("application rows", README, mri + "\n", "")
    reject("application role", README, mri, mri.replace("**pid-rs.**", "**Found a better scanner.**"))
    reject("application results", README, "[G2 bounds the best error]",
           "[G1 bounds the best error]")
    reject("application evidence", README, mri, mri.replace("quantitative/README.md", "README.md"))
    first, second = [next(line for line in data[README].splitlines()
                          if line.startswith(f"| **{i}. [")) for i in (1, 2)]
    reject("application rank", README, first, first.replace("**1.", "**7."))
    reject("application order in table", README, first + "\n" + second, second + "\n" + first)
    reject("application wording", README, "Better in 39 of 40", "Better in 40 of 40")
    reject("application wording", README, "refused 1,062 cases", "refused 1,061 cases")
    reject("application wording", README, "2.561 versus 2.472", "2.472 versus 2.561")
    reject("application wording", README, "in 1 of 5 people", "in 4 of 5 people")
    reject("opening route 1", README, "[Keep the original command record.](#recovering-a-flight-command)",
           "[Keep the original command record.](#teaching-a-drone-to-hold-position)")
    reject("opening examples", README, "The study introduced the faults after recording.", "The study observed the faults during recording.")
    reject("methods and software scope", README, "and may contain bugs.", "and are error-free.")
    reject("methods and software scope", README, "categorical shared-exclusions method",
           "continuous shared-exclusions method")
    reject("purpose of the extensions", README, "Neither checks an unstated premise.",
           "Both verify all implementation choices.")
    reject("ranked example text 1", README, "Both changes copy values", "The logs always copy values")
    reject("ranked example text 2", README, "the same 270 available steps", "the same 300 available steps")
    reject("ranked example text 3", README, "27/58 and 104/201", "27/58 and 104/301")
    reject("ranked example text 5", README, "70.23% of active intervals", "70.23% of all intervals")
    reject("ranked example text 6", README, "The first rule keeps 31 cases.", "The first rule keeps 36 cases.")
    reject("ranked example text 9", README, "Add half a count for each possible number",
           "Add one count for each possible number")
    reject("ranked example text 7", README, "C5 for decoded counts", "C5 for all estimates")
    reject("ranked example text 8", README, "31 gave that response", "32 gave that response")
    reject("ranked example text 10", README, "0.148113 to 0.188528", "0.188528 to 0.148113")
    reject("statement basis G2", README, "No separate target is needed.", "A continuous target is needed.")
    reject("statement basis G1", README, "two distinct definitions.", "two identical definitions.")
    reject("statement basis D6", README, "bounds the change in the average", "proves the local value")
    card = "### Recovering a flight command"
    reject("hidden heading ### Recovering a flight command", README, card, "<!--\n" + card + "\n-->")
    early, middle, late = [data[README].index("### " + t) for t in
                           ("Teaching a drone", "Rounding a forecast", "Allowing faulty office")]
    reject("ranked case order", README, data[README][early:late],
           data[README][middle:late] + data[README][early:middle])
    reject("application wording", README, "[How it works](#recovering-a-flight-command)",
           "[How it works](#teaching-a-drone-to-hold-position)")
    reject("ranked example text 1", README, "114 of 640 steps", "141 of 640 steps")
    reject("ranked example text 1", README, "the minimum to 10.", "the minimum to 9.")
    reject("ranked example text 1", README, "every local MGW synergy is zero", "one average is zero")
    reject("missing route", add="audit/research/partition-agreement/new/RESULTS.md")
    # Verify a different contribution in each part of the rendered row.
    # Losing a heading, break or answer must not leave the other two as cover.
    for original, wrong in (
        ("**PID.**", "**MGW.**"),
        ("**MGW.**", "**PID.**"),
        ("**pid-rs.**", "**MGW.**"),
        ("**MGW.**", "~~**MGW.**~~"),
        ("**PID.**", "<!-- **PID.** -->"),
        ("<br>**pid-rs.**", " **pid-rs.**"),
        ("<br>**MGW.**", "<br><br>**MGW.**"),
        ("**pid-rs.**", "`**pid-rs.**`"),
    ):
        reject("application role", README, first, first.replace(original, wrong))
    for original, wrong in (
        ("When do readings give the whole answer?", "Which neuron causes flight?"),
        ("Pool records matching any one group of fields.", "Match every field."),
        ("tests refusal.", "guarantees flight safety."),
    ):
        reject("application role " + first.split("[", 1)[1].split("]", 1)[0] + " / ",
               README, first, first.replace(original, wrong))
    reject("application table header", README, CREDIT_HEADING, "What did the library invent?")
    reject("methods and software scope", README, "Those parts need no separate target.",
           "Every informative term needs a target.")
    reject("ranked example text 1", README, "each of 63 steps", "each of 64 steps")
    reject("ranked example text 4", README, "earlier test with 20 draws", "complete enumeration with 20 draws")
    reject("ranked example text 9", README, "−0.178691 nats", "+0.178691 nats")
    reject("ranked example text 10", README, "only three more bytes", "only three more bits")
    question = "### How do the tests know the right answer?"
    reject("visible review How do", README, question, "<!--\n" + question + "\n-->")
    other_map = "[ten applications and their checks](" + MAP + "DEPENDENCIES.md#what-supports-each-application)"
    reject("visible map ten applications", README, other_map, other_map.replace("DEPENDENCIES", "SCOPE"))
    for phrase in ("Including the suggested reading, first steps and comparisons gives 42.",
                   "The answer applies to a simulator\nonly if its possible states, exports and faults satisfy that model."):
        reject("hidden range of the review", README, phrase, "<!-- " + phrase + " -->")
    require(tests == 110, f"wrong control total {tests}")
    print(tests, "guide changes rejected for the expected reasons")


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("use no argument or --self-test")
    require(PARSER["repository_root"]() == ROOT, "repository root")
    pandoc = PARSER["pandoc_executable"](ROOT)
    entries = PARSER["read_index"](ROOT)
    paths = {str(p) for p in entries}
    data = {}
    for key in (README, INDEX, REGISTER, APPLICATIONS, "Cargo.toml", MAP + README, MAP + "topics.json"):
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
