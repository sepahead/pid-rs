"""Recount the reviewed uses in both directions. No inference of proofs from links."""

from hashlib import sha256
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
HEADERS = {
    "uses-of-ten.tsv": "statement\tranked conclusions used in the main argument\tother use\twhere to look",
    "steps-for-ten.tsv": "rank\tstatement\tsteps used here\tcomparison, alternative or additional purpose",
    "steps-for-applications.tsv": "rank\tresults used to interpret the experiment\tcomparison, motivation or separate check\tbasis of the measured outcome",
}
# Bind the manual choices as well as testing the sets. A legal role can still be wrong.
REVIEWED = {
    "uses-of-ten.tsv": "4aad06c0fab0e4def8bd0f4a1c97f3fafed29b8e2a96cabe039a96e002eea1da",
    "steps-for-ten.tsv": "a04671459a3f6b57a81cadb2b382482b0ad5eddb6c2a94e064a45b655ea15c0c",
    "steps-for-applications.tsv": "57dfd217e428a93c4253eb45decae9200790416823d16083b17084d00475b6c0",
    "topics.json": "9ad261cccf2bcd2f3f06c57e215ea1e166ab16ce0e790746cb99dd0448eb405e",
    "applications.json": "9fbca94f934c60bc00fb28f2710eac63533f3cd0af724a431effe830f234d1c8",
}
TEN = "G2 G13 G10 C5 A13 E2 J2 G1 F7 D6".split()
UPSTREAM = set("A1 A2 A8 A9 C1 C2 C4 D4 D5 E1 F6 J1".split())
OTHER_ROLES = {"C9": "C5", "D7": "D6", "E5": "E2", "G11": "G10", "G14": "G2", "J3": "J2"}
SECTIONS = (
    "The short answer",
    "What counts as a use?",
    "What does each ranked argument need?",
    "Where could the count change?",
    "What supports each application?",
    "Which formal checks count?",
    "How to recount",
    "Rust implementation and computational cost",
)


def need(condition, reason):
    if condition is not True:
        raise ValueError(reason)


def unique(pairs):
    result = {}
    for key, value in pairs:
        need(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def entries(raw, scope):
    data = json.loads(raw, object_pairs_hook=unique)
    need(type(data) is dict and list(data) == list("ABCDEFGHIJ"), "topic order")
    labels = {}
    for (topic, page), count in zip(data.items(), (15, 8, 12, 8, 10, 11, 15, 7, 9, 8), strict=True):
        records = page["statements"]
        need(type(records) is list and len(records) == count, "topic length")
        for index, row in enumerate(records, 1):
            name = f"{topic}{index}"
            need(type(row) is list and len(row) == 3 and all(type(x) is str for x in row), "row")
            kind, title, marks = row
            heading = (
                f"### {name}\n\n**{title}.** {kind.capitalize()}. {marks}. [Argument and scope]("
            )
            need(scope.count(heading) == 1, "heading or evidence " + name)
            labels[name] = marks.split(",")
    need(list(labels) == re.findall(r"^### (.+)$", scope, re.M), "scope order")
    need(len(labels) == 103, "register size")
    return labels


def identifiers(values, names):
    need(type(values) is list and all(type(v) is str and v in names for v in values), "identifier")
    need(len(set(values)) == len(values), "repeated identifier")
    return set(values)


def fields(s, names):
    return set() if s == "-" else identifiers(s.split(" "), names)


def expand(s):
    group = re.fullmatch(r"([A-J])([1-9][0-9]*)(?:-\1([1-9][0-9]*))?", s)
    need(group is not None, "interval syntax")
    letter, lower, upper = group.groups()
    a, b = int(lower), int(upper or lower)
    need(a <= b <= 15 and (upper is None or a < b), "interval limits")
    return [letter + str(i) for i in range(a, b + 1)]


def table(raw, filename):
    text = raw.decode("utf-8")
    need(text.endswith("\n") and "\r" not in text, "line endings")
    header, *body = text[:-1].split("\n")
    need(header == HEADERS[filename], "columns")
    result = []
    for line in body:
        row = line.split("\t")
        need(len(row) == 4 and all(x and x.strip() == x for x in row), "table cells")
        result.append(row)
    if filename != "uses-of-ten.tsv":
        need([r[0] for r in result] == list(map(str, range(1, 11))), "ten ranks")
    return result


def downstream(rows, names):
    primary, other, order = {}, {}, []
    for subject, first, second, purpose in rows:
        use, comparison = fields(first, TEN), fields(second, TEN)
        need(use.isdisjoint(comparison), "overlapping uses")
        for code in expand(subject):
            need(code in names and code not in order, "unknown or repeated subject")
            order.append(code)
            need((purpose == "ranked") == (code in TEN), "ranked entry")
            need(code not in use | comparison, "self reference")
            if use:
                primary[code] = use
            if comparison:
                other[code] = comparison
    need(order == list(names), "coverage")
    need(primary == {c: {"E2"} for c in ("E3", "E4", "E6", "E7")}, "main use")
    need(other == {c: {d} for c, d in OTHER_ROLES.items()}, "other use")
    return set(primary)


def upstream(rows, routes, names):
    need([row[1] for row in rows] == TEN == routes["order"], "ten statements")
    explain = routes["explain"]
    need(type(explain) is dict and set(explain) == set(TEN), "reading list")
    used, contrasts, reading = set(), set(), set()
    for _, code, main, other in rows:
        steps, comparisons = fields(main, names), fields(other, names)
        suggested = identifiers(explain[code], names)
        need(bool(steps) and steps.isdisjoint(comparisons), "overlapping steps")
        need(code not in steps | comparisons and suggested <= steps | comparisons, "first steps")
        used |= steps
        contrasts |= comparisons
        reading |= suggested
    need(used == UPSTREAM, "upstream")
    need(reading - used - set(TEN) == set("A11 A12 C11 D7 G11 J3 J4".split()), "context")
    need(used <= reading and len(reading | set(TEN)) == 29, "reading count")
    return used, contrasts, reading


def applications(rows, routes, names):
    order = routes["table_order"]
    links = routes["applications"]
    need(type(order) is list and len(order) >= 10 and all(type(v) is str for v in order), "order")
    need(len(set(order)) == len(order) and type(links) is dict and set(order) == set(links), "rows")
    linked, examined = set(), set()
    for name, (_, first, other, _) in zip(order[:10], rows, strict=True):
        main, contrast = fields(first, names), fields(other, names)
        refs = identifiers(links[name], names)
        need(main.isdisjoint(contrast), "overlap in application")
        need(bool(refs) and refs <= main | contrast, "application links")
        linked |= refs
        examined |= main | contrast
    need(len(linked) == 17 and len(linked & set(TEN)) == 7, "linked count")
    return linked, examined


def prose(document, included, supported):
    headings = re.findall(r"^## (.+)$", document, re.M)
    need(headings == list(SECTIONS), "review sections")
    ranks = re.findall(r"^\| (\d+) · \[([^\]]+)\]", document, re.M)
    need([r for r, _ in ranks] == list(map(str, range(1, 11))) * 2, "table ranks")
    need([name.split(".")[0] for _, name in ranks[:10]] == TEN, "table order")
    for marker in (
        "**14 of 103**",
        "**22 of 103**",
        "reading list of 29.",
        "17 different statements.",
        "38 distinct entries.",
        f"**{len(included)} entries**",
        f"{len(supported)} of the {len(included)} entries",
        "A label can cover one step.",
        "Neither test certifies the simulator.",
    ):
        need(document.count(marker) == 1, "review summary " + marker)
    need(re.findall(r"^\| \[(E\d+)\.", document, re.M) == ["E3", "E4", "E6", "E7"], "four uses")


def check(files):
    register = entries(files["topics.json"], files["SCOPE.md"].decode())
    routes = json.loads(files["applications.json"], object_pairs_hook=unique)
    uses, ranked, studies = [table(files[name], name) for name in HEADERS]
    later = downstream(uses, register)
    direct, comparison, suggested = upstream(ranked, routes, register)
    linked, examined = applications(studies, routes, register)
    names = set(TEN)
    references = names | linked | suggested
    included = names | direct | comparison | examined
    need(len(references) == 38 and references <= included, "links and readings")
    need(included - references == {"E3", "A14", "A15", "G9"}, "extra checks")
    formal = {code for code, labels in register.items() if "L" in labels}
    need(len(formal) == 37 and formal & names == {"G2", "C5", "A13", "J2", "G1"}, "ranked L")
    gaps = set("D4 D5 D6 D7 E1 E2 E3 F6 F7 G5 G8 G10 G11 G13".split())
    need(included - formal == gaps, "review L")
    prose(files["DEPENDENCIES.md"].decode(), included, included & formal)
    for name, digest in REVIEWED.items():
        need(sha256(files[name]).hexdigest() == digest, "reviewed file " + name)
    return {
        "selected": len(register),
        "ranked": len(names),
        "ranked_with_L": len(names & formal),
        "other_uses": len(later),
        "other_first_steps": len(direct - names),
        "with_readings": len(names | suggested),
        "application_links": len(linked),
        "rankings_together": len(linked | names),
        "with_links_and_readings": len(references),
        "including_comparisons": len(included),
        "included_with_L": len(included & formal),
        "included_without_L": sorted(gaps, key=lambda x: (x[0], int(x[1:]))),
    }


def challenge(files):
    count = 0

    def reject(name, before, after, reason):
        nonlocal count
        old, new = before.encode(), after.encode()
        need(files[name].count(old) == 1 and old != new, "inactive edit " + before)
        altered = files[name].replace(old, new)
        need(altered != files[name] and new in altered, "missing edit")
        try:
            check({**files, name: altered})
        except ValueError as exc:
            need(str(exc) == reason, f"wrong reason for {name} {before!r}: {exc}")
        else:
            raise RuntimeError("missed edit " + before)
        count += 1

    uses, steps, apps = HEADERS
    routes, topics = "applications.json", "topics.json"
    reject(uses, "A1-A8", "A1-B8", "interval syntax")
    reject(uses, "F1-F6", "F6-F1", "interval limits")
    reject(uses, "G3-G9", "G2-G9", "unknown or repeated subject")
    reject(uses, "G3-G9", "G4-G9", "coverage")
    reject(uses, "C5\t-\t-\tranked", "C5\t-\t-\tprior", "ranked entry")
    reject(uses, "E4\tE2\t-", "E4\t-\tE2", "main use")
    reject(uses, "E7\tE2\t-", "E7\tE2\tE2", "overlapping uses")
    reject(uses, "G11\t-\tG10", "G11\tG10\t-", "main use")
    reject(uses, "G14\t-\tG2", "G14\t-\tG1", "other use")
    reject(uses, "G1\t-\t-\tranked", "G1\tG1\t-\tranked", "self reference")
    reject(uses, "C9\t-\tC5", "C9\t-\tC11", "identifier")
    reject(uses, "earlier bounds", "later bounds", "reviewed file " + uses)
    reject(steps, "4\tC5\tC1 C2 C4", "4\tC1\tC5 C2 C4", "ten statements")
    reject(steps, "A2 D4 D5\tD7", "A2 D4 D5\tD5", "overlapping steps")
    reject(steps, "A2 D4 D5\tD7", "A3 D4 D5\tD7", "upstream")
    reject(steps, "C1 C2 C4\tC11", "C1 C2 C4\tC10", "first steps")
    reject(steps, "A11 A12 C5 A14 A15", "A11 A12 C5 A14 A14", "repeated identifier")
    reject(steps, "10\tD6", "9\tD6", "ten ranks")
    reject(steps, "steps used here", "other steps", "columns")
    reject(apps, "2\tA8 G2 G14 G15", "2\tA8 G2 G14 G11", "application links")
    reject(apps, "8\tA2 E1 E2 E3", "8\tA2 E1 E2 E4", "extra checks")
    reject(apps, "G4 G5 G9\tfitted", "G4 G5 A2\tfitted", "overlap in application")
    reject(apps, "input and output", "input\tand output", "table cells")
    reject(apps, "47 transfers", "48 transfers", "reviewed file " + apps)
    reject(apps, "teacher counts", "\rteacher counts", "line endings")
    reject(routes, '"explain": {', '"explain": {}, "explain": {', "duplicate JSON key")
    reject(routes, '"order": [', '"order": [true,', "ten statements")
    reject(routes, '"explain": {', '"explain": {"B1": [],', "reading list")
    reject(routes, '"table_order": [', '"table_order": [true,', "order")
    reject(routes, '"table_order": [', '"table_order": [\n', "reviewed file " + routes)
    reject(topics, '"Gibbs inequality"', '"Another lemma"', "heading or evidence A1")
    reject(topics, '"A": {', '"A": false, "A": {', "duplicate JSON key")
    reject("SCOPE.md", "### G1\n", "### G2\n", "heading or evidence G1")
    reject("DEPENDENCIES.md", "## How to recount", "## Recount", "review sections")
    reject("DEPENDENCIES.md", "**42 entries**", "**43 entries**", "review summary **42 entries**")
    reject("DEPENDENCIES.md", "| 2 · [G13.", "| 2 · [G10.", "table order")
    return count


def main():
    need(sys.argv[1:] in ([], ["--self-test"]), "usage: reliance.py [--self-test]")
    files = {f: (HERE / f).read_bytes() for f in (*REVIEWED, "SCOPE.md", "DEPENDENCIES.md")}
    answer = check(files)
    if sys.argv[1:]:
        amount = challenge(files)
        need(amount == 36, "incomplete controls")
        answer["rejected_changes"] = amount
    print(json.dumps(answer, sort_keys=True))


if __name__ == "__main__":
    main()
