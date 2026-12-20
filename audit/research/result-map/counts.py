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
SOURCES = ((ALPHA + "lean/AlphabetCounts.lean", ALPHA + "declarations.txt"),
           (LOG + "formal/Proof.lean", LOG + "formal/observed/terms.txt"),
           (LOG + "grid/Proof.lean", LOG + "grid/observed/v2-r03-Observer-compile-stdout.txt"))
RECORDS = (GRAPH + "statements.json", GRAPH + "terms.json", GRAPH + "STATEMENTS.txt")
DOCS = (GUIDE, DETAILS, TOPICS, *RECORDS, *(name for pair in SOURCES for name in pair),
        ALPHA + "observations.json", LOG + "formal/MANIFEST.json", LOG + "grid/MANIFEST.json")
LABELS = ("All selected statements, including prior work",
          "Project derivation without a prior-result label",
          "With a formally verified part", "With an execution record")
TITLES = ("Count and interval graph", "Three source alphabets", "Integer series", "Signed rounding")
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
        f"- **{formal[-1]} have a formal part checked, {executed[-1]} have an execution "
        f"record and {overlap} have both**. The finite-alphabet Lean project separately "
        f"contains {names} named theorems among {declarations} declarations, including "
        "intermediate steps."
    )
    check(guide.count(" selected statements** include ") == 1 and
         guide.count(" have a project derivation without a prior-result label**") == 1 and
         guide.count(" have a formal part checked, ") == 1 and
         summary in "\n".join(guide.splitlines()[:25]), "opening counts")


def check_tables(data, pdfs, verified):
    entries = rows(data[TOPICS])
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
          and others <= adverse and len(adverse) == 5
          and data[GUIDE].count("One further entry records a bounded counterexample. Five entries in all carry the counterexample label.") == 1,
          "origin and counterexample counts")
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

    reject("selection table", GUIDE, "25 | 39", "26 | 38")
    reject("selection table", GUIDE, "Lemmas | Corollaries", "Corollaries | Lemmas")
    reject("selection table", TOPICS, '"P,R"', '"R"')
    reject("overlap", GUIDE, "share 6 statements", "share 7 statements")
    reject("origin and counterexample counts", GUIDE, "derives 12.", "derives 15.")
    reject("origin and counterexample counts", GUIDE, "Five entries in all", "Six entries in all")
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
    for old, new in (("93 selected statements**", "92 selected statements**"),
                     ("33 theorems, 45", "32 theorems, 46"),
                     ("77 have a project", "76 have a project"),
                     ("25 theorems, 39", "24 theorems, 40"),
                     ("8 have a formal", "7 have a formal"),
                     ("28 have an execution", "27 have an execution"),
                     ("6 have both**", "8 have both**"),
                     ("contains 246 named", "contains 247 named"),
                     ("among 339 declarations", "among 338 declarations"),
                     ("- **93 selected", "\n"*26 + "- **93 selected")):
        reject("opening counts", GUIDE, old, new)
    check(cases == 45, "control roster")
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


if __name__ == "__main__":
    main()
