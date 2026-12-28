"""Recount the reader tables. No proof credit follows from these name checks."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MAP = runpy.run_path(str(HERE / "check.py"))
check, unique = MAP["check"], MAP["unique"]
PREFIX = "audit/research/result-map/"
TOPICS = PREFIX + "topics.json"
GUIDE, DETAILS = "README.md", PREFIX + "README.md"
GRAPH = "audit/formal/sxpid3-count-intervals/"
READER = runpy.run_path(str(ROOT / GRAPH / "receipt.py"))
ALPHA = "audit/research/three-source-alphabet-counts/"
LOG = "audit/research/signed-log-certificate-enclosure/"
PART = "audit/research/partition-agreement/"
MODULES = ("Model", "Cell", "Line", "Matching", "Proof", "Limit", "Checks")
PROOF = tuple("Partition" + stem + ".lean" for stem in MODULES)
ARTIFACTS = (*PROOF, "Terms.txt", "Axioms.txt")
MANIFEST = PART + "Proof.sha256"
PIN = "ee5ce0fd43ee9a1772efb2a657938e25e033ecc0b2e94b78ad6d70e2db432702"
MATCHING = "Sharp bound on disagreement after relabelling"
SOURCES = ((ALPHA + "lean/AlphabetCounts.lean", ALPHA + "declarations.txt"),
           (LOG + "formal/Proof.lean", LOG + "formal/observed/terms.txt"),
           (LOG + "grid/Proof.lean", LOG + "grid/observed/v2-r03-Observer-compile-stdout.txt"))
RECORDS = (GRAPH + "statements.json", GRAPH + "terms.json", GRAPH + "STATEMENTS.txt")
DOCS = (GUIDE, DETAILS, TOPICS, MANIFEST, *(PART + name for name in ARTIFACTS), *RECORDS, *(name for pair in SOURCES for name in pair),
        ALPHA + "observations.json", LOG + "formal/MANIFEST.json", LOG + "grid/MANIFEST.json")
LABELS = ("All selected statements, including prior work",
          "Project derivation without a prior-result label",
          "With the formal-check label L", "With the execution label E")
TITLES = ("Count and interval graph", "Three source alphabets", "Integer series", "Signed rounding",
          "Relabelling")
ORDER = ("theorem", "proposition", "lemma", "corollary")


def rows(raw):
    topics = json.loads(raw, object_pairs_hook=unique)
    check(list(topics) == list(MAP["CODES"]), "topics")
    seen = {}
    for group in topics.values():
        records = group["statements"]
        check(type(records) is list and records, "empty topic")
        for record in records:
            check(type(record) is list and len(record) == 3 and
                  all(type(v) is str and v.strip() == v and v for v in record), "row")
            kind, title, labels = record
            check(kind in ORDER and title not in seen, "kind or repeated title")
            flags = labels.split(",")
            check(len(set(flags)) == len(flags) and set(flags) <= set("PRXBEOLT"), "label")
            seen[title] = (kind, set(flags))
    return seen


def axiom_names(text):
    return re.findall(r"^'(\S+)' depends on axioms:", text, re.M)


def matching_count(data):
    files = {path: data[PART + path] for path in ARTIFACTS}
    names = [name for path in PROOF for name in
             re.findall(r"^theorem (\S+)", files[path], re.M)]
    terms = re.findall(r"^theorem PartitionAgreement\.(\S+) :", files["Terms.txt"], re.M)
    check(names == terms and len(set(names)) == len(names) == 15 and
          names[-3:] == ["bound", "limit", "unnormalised"], "matching declarations")
    expected = [f"'PartitionAgreement.{n}' depends on axioms: "
                "[propext, Classical.choice, Quot.sound]" for n in names]
    check(files["Axioms.txt"].splitlines() == expected, "matching axioms")
    combined = "\n".join(files[path] for path in PROOF)
    check(len(re.findall(r"^(?:noncomputable )?def ", combined, re.M)) == 6 and
          len(re.findall(r"^example ", combined, re.M)) == 3, "matching other declarations")
    check(sha256(data[MANIFEST].encode()).hexdigest() == PIN, "matching manifest")
    lines = data[MANIFEST].splitlines()
    for path, text in files.items():
        check(lines.count(f"{sha256(text.encode()).hexdigest()}  {path}") == 1,
              "matching source digest")
    detail = data[DETAILS]
    check(detail.count("Thirteen steps in a bound for finite probability tables and "
                       "two results on its limits. Six definitions and three unnamed checks "
                       "are separate.") == 1, "matching summary")
    return len(names)


def study_counts(data):
    roster, terms = (json.loads(data[p], object_pairs_hook=unique) for p in RECORDS[:2])
    names = axiom_names(data[RECORDS[2]])
    check(type(roster) is dict and type(terms) is dict and names and
          names == list(roster) and set(terms) == set(names), "graph names")
    READER["validate"](roster, terms)
    for path in RECORDS:
        READER["pinned"](Path(path).name, data[path].encode())
    sizes = [len(names)]
    for src, out in SOURCES:
        ns = re.findall(r"^namespace (\S+)$", data[src], re.M)
        check(len(ns) == 1, "namespace")
        names = [ns[0] + "." + n for n in re.findall(r"^theorem (\S+) ", data[src], re.M)]
        check(names and len(set(names)) == len(names), "theorem list")
        if out.endswith("declarations.txt"):
            observed = []
            for line in data[out].splitlines():
                tag, raw = line.split(" ", 1)
                check(tag in {"COUNT22_THEOREM", "COUNT22_DEFINITION", "COUNT22_HELPER"},
                      "alphabet tag")
                if tag == "COUNT22_THEOREM":
                    item = json.loads(raw, object_pairs_hook=unique)
                    check(item["status"] == "matched_exact_scoped_type" and item["kind"] == "theorem",
                          "alphabet result")
                    observed.append(item["theorem"])
            meta = json.loads(data[ALPHA + "observations.json"], object_pairs_hook=unique)
            pins = (meta["source_sha256"]["AlphabetCounts.lean"], meta["declarations_sha256"])
        else:
            observed = axiom_names(data[out])
            folder = src.removesuffix("Proof.lean")
            manifest = json.loads(data[folder + "MANIFEST.json"], object_pairs_hook=unique)
            pins = (manifest["Proof.lean"], manifest[out.removeprefix(folder)])
        check(names == observed, "source and observation")
        check(pins == tuple(sha256(data[p].encode()).hexdigest() for p in (src, out)),
              "source or observation digest")
        sizes.append(len(names))
    sizes.append(matching_count(data))
    return sizes


def formal_sources():
    # The Lean project already checks its sources, imports and ordered declarations.
    finite = runpy.run_path(str(ROOT / "scripts/check-lean-finite-convergence.py"))
    _, declarations, names = finite["check_sources"]()
    modules = finite["EXPECTED_MODULE_DECLARATIONS"]
    source_names = []
    for path in modules:
        text = (finite["PROJECT"] / path).read_text(encoding="utf-8")
        source_names.extend(re.findall(r"^(?:@\[simp\] )?theorem (\S+)", text, re.M))
    check(len(modules) == 8 and len(names) == len(set(names)) and
          Counter(source_names) == Counter(n.split(".")[-1] for n in names), "finite sources")
    sizes = [len(names), declarations]
    for study in ("pid2-algebra", "ksg-integer-harmonic"):
        solver = runpy.run_path(str(ROOT / f"scripts/check-z3-{study}.py"))
        proofs, folder = solver["PROOFS"], solver["PROOF_DIR"]
        expected = {p.filename: p.sha256 for p in proofs}
        observed = {p.name: sha256(p.read_bytes()).hexdigest() for p in folder.glob("*.smt2")}
        check(proofs and len(expected) == len(proofs) and observed == expected, "solver inputs")
        sizes.append(len(proofs))
    return sizes


def headline(guide, counts, overlap, names, declarations):
    def kinds(row):
        return (f"{row[0]} theorems, {row[1]} propositions, {row[2]} lemmas "
                f"and {row[3]} corollaries.")

    total, projects, formal, executed = counts
    summary = (
        f"- **{total[-1]} selected statements** include {kinds(total)}\n"
        f"- **{projects[-1]} have a project derivation without a prior-result label**. "
        f"They include {kinds(projects)} This count does not establish priority.\n"
        f"- **{formal[-1]} carry a formal-check label, {executed[-1]} carry an execution "
        f"label and {overlap} carry both**. The finite-alphabet Lean project separately "
        f"contains {names} named theorems among {declarations} declarations, including "
        "intermediate steps."
    )
    check(guide.count(" selected statements** include ") == 1 and
         guide.count(" have a project derivation without a prior-result label**") == 1 and
         guide.count(" carry a formal-check label, ") == 1 and
         summary in "\n".join(guide.splitlines()[:25]), "opening counts")


def check_tables(data, pdfs, verified):
    entries = rows(data[TOPICS])
    topic_groups = json.loads(data[TOPICS], object_pairs_hook=unique)
    check(topic_groups["G"]["statements"][1:2] == [["theorem", MATCHING, "R,B,L,E"]],
          "matching row")
    selected = {t: v for t, v in entries.items() if "R" in v[1] and "P" not in v[1]}
    formal, executed = ({t: v for t, v in entries.items() if flag in v[1]} for flag in "LE")
    lines, totals = [], []
    for label, group in zip(LABELS, (entries, selected, formal, executed), strict=True):
        counts = Counter(k for k, _ in group.values())
        values = [counts[k] for k in ORDER] + [len(group)]
        totals.append(values)
        lines.append("| " + label + " | " + " | ".join(map(str, values)) + " |")
    table = ("| Selection in this revision | Theorems | Propositions | Lemmas | Corollaries | Total |\n"
             "|---|---:|---:|---:|---:|---:|\n" + "\n".join(lines))
    check(data[GUIDE].count(table) == 1 and
          all(data[GUIDE].count("| " + label + " |") == 1 for label in LABELS), "selection table")
    overlap = len(formal.keys() & executed.keys())
    check(data[GUIDE].count(f"The last two rows share {overlap} statements.") == 1,
          "overlap")
    prior = {title for title, (_, labels) in entries.items() if "P" in labels}
    repeated = {title for title in prior if "R" in entries[title][1]}
    others = set(entries) - prior - set(selected)
    adverse = {title for title, (_, labels) in entries.items() if "X" in labels}
    check(data[GUIDE].count(f"Of the {len(prior)} entries marked as prior results, the project also derives {len(repeated)}.") == 1
          and others == {"Overlapping windows invalidate the independent-row bound"}
          and others <= adverse and len(adverse) == 7
          and data[GUIDE].count("One further entry records a bounded counterexample. Seven entries in all carry the counterexample label.") == 1,
          "origin and counterexample counts")
    # Each entry belongs to exactly one of four disjoint origin classes.
    classes = Counter((("R" in flags), ("P" in flags), kind) for kind, flags in entries.values())
    origin_rows = []
    for project, earlier, title in ((True, False, "R without P"), (True, True, "R and P"),
                                    (False, True, "P without R"), (False, False, "Neither")):
        values = [classes[project, earlier, k] for k in ORDER]
        origin_rows.append("| " + title + " | " + " | ".join(map(str, values + [sum(values)])) + " |")
    origin_rows.append("| Total | " + " | ".join(map(str, totals[0])) + " |")
    check(data[DETAILS].count("\n".join(origin_rows)) == 1, "disjoint origin table")
    count = len(entries)
    derived = len(selected) + len(repeated)
    check(count - derived == len(prior - repeated) + len(others) == 4 and len(prior - repeated) == 3,
          "origin partition")
    summary = (f"**Is {count} the total?** It is the entire selection. **{derived} have a project derivation**. "
               f"Of these, {len(selected)} have no prior-result label and {len(repeated)} also credit earlier work. "
               f"Of the remaining {count-derived}, three are prior results and one is a counterexample about "
               "overlapping observations. **The total of distinct results across all reports is unknown.**")
    bounds = [t for t in entries if re.search(r"\bbounds?\b", t, re.I)]
    included = [t for t in bounds if t in selected]
    excluded = [t for t in bounds if t not in selected]
    check(data[DETAILS].count(f"{len(included)} project derivations without P have") == 1 and
          excluded == ["Overlapping windows invalidate the independent-row bound"], "bound titles")
    sizes = study_counts(data)
    for title, size in zip(TITLES, sizes, strict=True):
        matches = re.findall(r"^\| \[" + re.escape(title) + r"\]\([^)]+\) \| (\d+) \|", data[DETAILS], re.M)
        check(matches == [str(size)], "study table")
    nested = {p for p in pdfs if p.count("/") > 2}
    check(nested == {"output/pdf/angular-relative-bound-20261005/relative-error.pdf",
                     "output/pdf/research-reader-contract-v2-draft/FAILED_UNQUALIFIED_DRAFT.pdf"},
          "nested files")
    check(data[DETAILS].count(f"each of {len(pdfs - nested)} top-level PDF files") == 1 and
          data[DETAILS].count(f"bring the file count to {len(pdfs)}.") == 1, "document count")
    names, declarations, algebra, harmonic = verified
    check(data[GUIDE].count(f"**{names} named theorems** in eight modules") == 1 and
          data[DETAILS].count(f"| {names} | Named theorems among {declarations} declarations in eight modules") == 1,
          "finite count")
    check(data[DETAILS].count(f"solver checks {algebra} [PID algebra obligations]") == 1 and
          data[DETAILS].count(f"and {harmonic} [conditional arithmetic obligations]") == 1,
          "solver counts")
    headline(data[GUIDE], totals, overlap, names, declarations)
    check(data[GUIDE].count(summary) == 1 and summary in "\n".join(data[GUIDE].splitlines()[:30])
          and data[DETAILS].count(f"Thus {derived} entries have project derivations.") == 1,
          "scope of total")
    return lines, sizes, included, excluded


def controls(data, pdfs, verified):
    cases = 0

    def reject(expected, path=None, before=None, after=None, *, files=pdfs):
        nonlocal cases
        other = data.copy()
        if path is not None:
            check(before in data[path] and before != after, "inactive case")
            other[path] = data[path].replace(before, after, 1)
        else:
            check(files != pdfs, "inactive file case")
        try:
            check_tables(other, files, verified)
        except ValueError as exc:
            if str(exc) != expected:
                raise
            cases += 1
        else:
            raise RuntimeError("accepted " + expected)

    reject("matching row", TOPICS, MATCHING, MATCHING + " again")
    reject("matching row", TOPICS, '"R,B,L,E"', '"R,L,E"')
    reject("matching declarations", PART + "PartitionProof.lean", "theorem bound", "theorem other")
    reject("matching declarations", PART + "Terms.txt", "theorem PartitionAgreement.limit",
           "theorem PartitionAgreement.fake")
    reject("matching axioms", PART + "Axioms.txt", "propext", "sorryAx")
    reject("matching other declarations", PART + "PartitionModel.lean", "def means", "abbrev means")
    reject("matching other declarations", PART + "PartitionChecks.lean", "example ", "exampleX ")
    reject("matching manifest", MANIFEST, "PartitionProof.lean", "PartitionOther.lean")
    for path in ARTIFACTS:
        reject("matching source digest", PART + path, "\n", "\r\n")
    reject("matching summary", DETAILS, "Six definitions", "Sixteen definitions")
    reject("study table", DETAILS, "| 15 | Thirteen", "| 14 | Thirteen")
    reject("selection table", GUIDE, "29 | 44", "29 | 39")
    reject("selection table", GUIDE, "Lemmas | Corollaries", "Corollaries | Lemmas")
    reject("selection table", TOPICS, '"P,R"', '"R"')
    reject("overlap", GUIDE, "share 16 statements", "share 7 statements")
    reject("origin and counterexample counts", GUIDE, "derives 12.", "derives 15.")
    reject("origin and counterexample counts", GUIDE, "Seven entries in all", "Six entries in all")
    reject("bound titles", TOPICS, "Averaged atom bounds", "Averaged atom estimates")
    reject("duplicate key", TOPICS, "{", '{"A":0,')
    reject("label", TOPICS, '"P,R"', '"R,R"')
    reject("kind or repeated title", TOPICS, "Target chain rule", "Gibbs inequality")
    reject("graph names", RECORDS[0], "PIDRealTail.sharp", "Unrelated")
    reject("dependencies", RECORDS[1], "PIDRealTail.sharp", "Unrelated")
    reject("graph names", RECORDS[1], '"PIDRealTail.sharp":', '"Unrelated":')
    reject("node count", RECORDS[1], '"nodes": 852,', '"nodes": 852.0,')
    reject("graph names", RECORDS[2], "'PIDRealTail.sharp'", "'Unrelated'")
    reject("alphabet result", SOURCES[0][1], "matched_exact_scoped_type", "wrong_type")
    for src, out in SOURCES:
        reject("source and observation", src, "\ntheorem ", "\ntheorem wrong_")
    for _, out in SOURCES[1:]:
        reject("source and observation", out, "depends on axioms:", "unobserved:")
    for src, out in SOURCES:
        for path in (src, out):
            reject("source or observation digest", path, "\n", " \n")
    reject("study table", DETAILS, "| 22 |", "| 32 |")
    reject("document count", DETAILS, "top-level PDF files", "top-level proofs")
    reject("document count", files=pdfs | {"output/pdf/extra.pdf"})
    reject("nested files", files=pdfs | {"output/pdf/other/extra.pdf"})
    reject("finite count", GUIDE, "**246 named theorems**", "**339 named theorems**")
    reject("finite count", DETAILS, "339 declarations", "338 declarations")
    reject("solver counts", DETAILS, "5 [PID algebra", "6 [PID algebra")
    reject("solver counts", DETAILS, "4 [conditional arithmetic", "3 [conditional arithmetic")
    for old, new in (("103 selected statements**", "94 selected statements**"),
                     ("37 theorems, 50", "34 theorems, 45"),
                     ("87 have a project", "78 have a project"),
                     ("29 theorems, 44", "26 theorems, 39"),
                     ("37 carry a formal", "9 carry a formal"),
                     ("37 carry an execution", "29 carry an execution"),
                     ("16 carry both**", "7 carry both**"),
                     ("contains 246 named", "contains 247 named"),
                     ("among 339 declarations", "among 338 declarations"),
                     ("- **103 selected", "\n"*26 + "- **103 selected")):
        reject("opening counts", GUIDE, old, new)
    reject("disjoint origin table", DETAILS, "| R and P | 8 | 3 |", "| R and P | 7 | 4 |")
    reject("disjoint origin table", DETAILS, "P without R | 0", "P without R | 1")
    reject("scope of total", GUIDE, "99 have a project", "98 have a project")
    reject("scope of total", GUIDE, "is unknown.**", "is 98.**")
    reject("scope of total", DETAILS, "Thus 99 entries", "Thus 93 entries")
    check(cases == 69, "control roster")
    print(cases, "incorrect counts or inputs rejected for their stated reasons")


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("use no argument or --self-test")
    READER["reference"]()
    data = {p: (ROOT / p).read_bytes().decode("utf-8") for p in DOCS}
    pdfs = {p.relative_to(ROOT).as_posix() for p in (ROOT / "output/pdf").rglob("*")
            if p.is_file() and p.suffix.lower() == ".pdf"}
    verified = formal_sources()
    lines, sizes, included, excluded = check_tables(data, pdfs, verified)
    print("Finite-alphabet theorems, declarations and two solver inventories", *verified)
    print(*lines, sep="\n")
    for title, size in zip(TITLES, sizes, strict=True):
        print(size, title)
    print("Selected project titles containing bound or bounds", *included, sep="\n  ")
    print("Other such titles", *excluded, sep="\n  ")
    if sys.argv[1:]:
        controls(data, pdfs, verified)
    runpy.run_path(str(HERE / "scope.py"))["run"](controls=bool(sys.argv[1:]))


if __name__ == "__main__":
    main()
