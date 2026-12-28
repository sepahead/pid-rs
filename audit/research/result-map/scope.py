"""Read the statement labels, named declarations and direct applications together.

This is a correspondence and record check. It cannot replace a proof or a
review of a definition. None of these commands starts Lean, Z3 or cvc5.
"""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
OLD = "a2ea26824557068077a73aea59deb6fbeee6148386b43d4d28757877c5e65c9a"
PREVIOUS = "94d302bc40b28b04de39391979f41d6d1136438d366885f322f42f8124c5ca13"
NEW = "9ad261cccf2bcd2f3f06c57e215ea1e166ab16ce0e790746cb99dd0448eb405e"
DECISIONS = {
    "G14": ["proposition", "A smaller disagreement bound can select a rule with more errors", "R,X,L,E"],
    "G15": ["proposition", "Error prices, averaging and advance knowledge can reverse a choice", "R,X,L,E"],
    "J6": ["theorem", "When intersections of surviving fields determine the target", "R,L"],
    "J7": ["proposition", "Minimum extra labels for recovering a requested acceleration", "R,L,E"],
    "J8": ["proposition", "Which command reports can be resolved without an extra label", "R,L,E"],
}
ORDER = ("theorem", "proposition", "lemma", "corollary")
STUDIES = ("statement-proofs", "statement-proofs/extensions", "component-bounds")
SITES = (("Applications", "Changed"), ("Checks", "ExtWrong"), ("BoxChecks", "BoxWrong"))
SCRIPTS = (
    "b6878c134cc26fd6ecb68e4a8ae4471ef8390b72e399728256b800cba054d1ef",
    "b873638fb2a7daa2f7345d1115b3b6a392453e3e7c12c460d2ed2c155382fe78",
    "07c41ea75f42851d1fa33fc0aa6306b478303cd6c1abbf04be61cbfc19c9e13c",
)
SOLVERS = (
    ("statement-proofs", "98bcffaba87dece922241ac59658e32cfef9e36e8af3e374a9cd47bc959155ef", 16),
    ("component-bounds", "45ddef8514d06b85d81edf1bd7677952119a9c11ca5da956d20a45c4c4755c5a", 20),
)
# Each line gives the positive use, the selected statement it helps check,
# and the declaration at that use. Examples of a failed premise have a role
# in the review even when the displayed proposition omits that example.
SPEC = (
"""A4 A4 before_iff
A5 A5 before_antisymm
A6 A6 event_subset
A7 A7 order_on_domain
J1 J1 mgwEvent_iff_tolerates
J2 J2 mgwEvent_powersetCard_iff
J4 J4 forecast_valid_under_tolerated_faults
J3-local J3 local_gain
J3-score J3 score_identity
J3-full J3 no_fault
J3-cost J3 information_cost
A1 A1 gibbs
G3 G3 decomposition
G3-minimum G3 bayes
G4 G4 conditional_gain
G9 G9 deterministic
J5 J5 mask_gain
J5-atoms J5 weighted_atoms
J5-independent J5 separate_gain""",
"""difference A2 difference
cost J3 component_cost
reconstruction A2 full_sum
sources A8 same_sources
conditional A3 chain_local
chain A3 chain
subset J5 subset_sum
total J5 total_atoms
increment J5 incremental_atoms
removal J5 one_more
pool J5 pair_pool
pair J5 pair_increment
separate J5 pair_separate
copies J5 always_copies
support A1 excluded_prediction
reveal J5 reveal_target
unused G3 unused_symbol""",
"""posterior A2 posterior_prior
rename A2 rename_local
renamedMean A2 rename_average
components A2 local_nonneg
vanishing A10 local_criterion
localDirection A10 local_transfer
mean A2 mean_nonneg
zeroMean A10 mean_criterion
meanDirection A10 mean_transfer
parity A2 negative_local
parityMean A2 negative_mean
inverse A9 localized
integral A9 atom_integral
maxima A9 component_positive
single A11 one_width_bound
rectangle A11 rectangle_bounds
second A12 atom_intervals
envelope A12 atom_envelope
switch A12 unique_threshold
order A12 endpoint_comparison
moments A12 fourth_support
moment A13 moment_atom
tighter A13 smaller_range
scaledVariance A13 mixture_domain
basic A13 basic_domain
weights A13 upper_valid
lower A13 lower_valid
power A13 basic_identity
odd A13 primitive_identity
exactOne A14 one_exact
exactTwo A14 two_exact
exactThree A14 three_exact
signed A13 moment_average
endpoints A13 moment_sign
zero A13 moment_sign
tail A15 odd_error
relative A15 ppm_guarantee
exactWidth A15 one_term
short A15 four_terms
positiveMean A15 weighted_log
emptyAxis A12 two_redundant
absent A13 component_zero
zeroScale A12 unique_threshold""",
)
ADDITIONS = ["Choosing the upper endpoint", "Tighter bounds from two moments",
             "Exact ratios for up to three widths", "Relative error after range reduction"]
MARKED = {f"A{i}" for i in range(1, 16)} | {f"J{i}" for i in range(1, 6)} | {"G3", "G4", "G9"}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def digest(x):
    return sha256(x).hexdigest()


def read_rows(raw):
    return {f"{k}{i}": item for k, section in json.loads(raw).items()
            for i, item in enumerate(section["statements"], 1)}


def selection(old, new):
    require(digest(old) == OLD, "initial statement list")
    prior = read_rows(old)
    current = read_rows(new)
    require(len(prior) == 94 and len(current) == 103 and len(MARKED) == 23, "scope")
    require(list(prior) == [k for k in current if k in prior], "original positions")
    for key, (kind, title, labels) in prior.items():
        flags = labels.split(",")
        if key in MARKED:
            require("L" not in flags, "pre-existing formal label")
            flags.insert(flags.index("E") if "E" in flags else len(flags), "L")
        require(current[key] == [kind, title, ",".join(flags)], "row " + key)
    kinds = ("theorem", "theorem", "proposition", "corollary")
    for i, (kind, title) in enumerate(zip(kinds, ADDITIONS, strict=True), 12):
        require(current.get("A" + str(i)) == [kind, title, "R,L,E"], "new entry " + str(i))
    for code, row in DECISIONS.items():
        require(current.get(code) == row, "decision " + code)
    before = json.loads(new)
    del before["J"]["statements"][5:]
    del before["G"]["statements"][13:]
    restored = (json.dumps(before, ensure_ascii=False, indent=2) + "\n").encode()
    require(digest(restored) == PREVIOUS, "previous 98 entries")
    require(digest(new) == NEW, "current statement list")
    return current


def checked_reader(study, pin):
    path = HERE.parent / study / "replay.py"
    require(digest(path.read_bytes()) == pin, "record reader")
    return runpy.run_path(str(path))


def associate(spec, root, index, clean, altered, log, uses, reject):
    labels = [r.split() for r in spec.splitlines()]
    names = {n.rsplit(".", 1)[-1]: n for n in index}
    require(len(names) == len(index), "ambiguous name")
    diagnostics = re.findall(r"^" + reject + r"\.lean:(\d+):\d+: error: (.+)$", log, re.M)
    blocks = list(re.finditer(r"^-- (\S+)\n(example .*?)(?=\n\n|\Z)", clean, re.M | re.S))
    changed = list(re.finditer(r"^-- (\S+)\n(example .*?)(?=\n\n|\Z)", altered, re.M | re.S))
    require(len(labels) == len(blocks) == len(changed) == len(diagnostics)
            == log.count("error:") == len(re.findall(r"^example ", clean, re.M)), "use count")
    result = []
    for (tag, row, name), positive, negative, (line, why) in zip(
            labels, blocks, changed, diagnostics, strict=True):
        require(row in MARKED and tag == positive[1] == negative[1], "use identity")
        require(name in names and index[names[name]][1] == "theorem", "named theorem")
        proof = positive[2].rsplit(":=", 1)[-1]
        require(re.search(r"^(?:\()?(?:PidOrder\.)?" + re.escape(name) + r"(?:\s|\.|\)|$)",
                          proof.strip()), "use of named theorem")
        start = clean.count("\n", 0, positive.start(2)) + 1
        low = altered.count("\n", 0, negative.start(2)) + 1
        high = altered.count("\n", 0, negative.end(2)) + 1
        require(positive[2] != negative[2] and low <= int(line) <= high, "changed use")
        require(why in {"Type mismatch", "Application type mismatch: The argument"}, "reason")
        where = log.index(f"{reject}.lean:{line}:")
        at = log.count("\n", 0, where) + 1
        module = index[names[name]][0]
        if module == "FaultTolerantInformation":
            path = "fault-tolerant-shared-exclusions/lean/" + module + ".lean"
        else:
            path = root + "/" + module + ".lean"
        raw = (HERE.parent / path).read_text()
        sites = list(re.finditer(r"^(?:(?:noncomputable|protected) )?theorem " +
                                 re.escape(name) + r"(?:\s|$)", raw, re.M))
        require(len(sites) == 1, "declaration line " + name)
        decl = raw.count("\n", 0, sites[0].start()) + 1
        result.append((row, f"| {row} | [{names[name]}](../{path}#L{decl}) | "
                      f"[{tag}](../{root}/{uses}.lean#L{start}) | "
                      f"[Altered](../{root}/development/{reject}.lean.txt#L{low}) | "
                      f"[Reason](../{root}/development/{reject}.txt#L{at}) |"))
    return result


def evidence(inputs):
    index = json.loads(inputs["baseline/index.json"])
    return index


def describe(rows, records):
    result = [
        "# Which declarations support each statement?",
        "",
        "Sepehr Mahmoudian · December 2026. Cite the exact revision with the [software citation](../../../CITATION.cff).",
        "",
        "The [scope of each statement](SCOPE.md) matters. The 23 titles below use results "
        "from three proof groups. A direct use is a separate example compiled against a named result. "
        "An altered use asks whether the same proof still type-checks after a specified change. "
        "A type mismatch does not prove that the changed statement is false. Some changes produce a weaker, true claim.",
        "",
        "The table gives lines in the source files, including the original fault model. Its replay uses "
        "the documented change of an import path. For each declaration compare its assumptions with its "
        "use. Read the stored types for [events and decisions](../statement-proofs/baseline/Types.txt), "
        "[components and availability](../statement-proofs/extensions/baseline/Types.txt) and "
        "[box integrals and bounds](../component-bounds/baseline/Types.txt). "
        "See the [replay instructions](../statement-proofs/README.md) for what the kernel checks.",
        "",
    ]
    require(len(records) == 79 and {k for k, _ in records} == MARKED, "covered entries")
    for key, (_, title, labels) in rows.items():
        if key in MARKED:
            require("L" in labels.split(","), "formal attribution")
            result.extend([
                f"## {key}. {title}", "",
                "| Entry | Declaration | Direct use | Changed use | Diagnostic |",
                "|---|---|---|---|---|",
                *(r for k, r in records if k == key), "",
            ])
    result.extend(["Regenerate this index with [the statement check](scope.py) and "
                   "`--write-uses`. Recheck it without that option.", ""])
    return "\n".join(result)


def provisions(guide, details, uses, expected, totals):
    require(uses == expected and expected, "printed uses")
    require(totals == [(165, 98, 19), (102, 68, 17), (301, 227, 43)], "group sizes")
    names, theorems, tests = (sum(x[i] for x in totals) for i in range(3))
    require(guide.count(f"**{theorems} named theorems among {names} declarations**") == 1
            and guide.count(f"The {tests} checked uses of the results and their {tests} altered versions") == 1,
            "opening proof counts")
    for tag, (n, t, _) in zip(("Events and decisions", "Components and availability",
                               "Box integrals and bounds"), totals, strict=True):
        lines = [r for r in details.splitlines() if r.startswith("| [" + tag + "]")]
        require(len(lines) == 1 and f" | {t} | " in lines[0] and f"{n} named declarations." in lines[0],
                "study proof counts")
    require(details.count(f"{theorems} theorem declarations among {names} distinct names.") == 1
            and details.count(f"{tests} intended type diagnostics.") == 1, "proof totals")
    require(details.count("16 contradictions and 12 examples.") == 1
            and details.count("20 contradictions and 12 examples.") == 1
            and details.count("60 cases per solver.") == 1, "solver totals")


def audit(old, new, main, details, write=False, controls=False):
    current = selection(old, new)
    readers = [checked_reader(d, p) for d, p in zip(STUDIES, SCRIPTS, strict=True)]
    files = [api["read"]() for api in readers]
    readers[2]["inspect"](files[2], readers[0], readers[1])
    totals, uses, seen, calls = [], [], set(), []
    for root, values, names, spec in zip(STUDIES, files, SITES, SPEC, strict=True):
        clean, bad = names
        index = evidence(values)
        require(not seen.intersection(index), "repeated declaration")
        seen.update(index)
        categories = Counter(k for m, k in index.values())
        args = (spec, root, index, values[clean + ".lean"].decode(),
                values[f"development/{bad}.lean.txt"].decode(),
                values[f"development/{bad}.txt"].decode(), clean, bad)
        calls.append(args)
        result = associate(*args)
        totals.append((len(index), categories["theorem"], len(result)))
        uses.extend(result)
    require(sum(m == "FaultTolerantInformation" and k == "theorem"
                for m, k in evidence(files[0]).values()) == 12, "earlier theorems")
    for root, pin, size in SOLVERS:
        api = checked_reader(root + "/smt", pin)
        cases = api["read"]()
        responses = Counter(api["EXPECTED"][k] for k in cases)
        require(responses == {b"sat\nunsat\n": size, b"sat\nsat\n": 12}, "solver input roster")
    expected = describe(current, uses)
    path = HERE / "USES.md"
    if write:
        path.write_text(expected)
    actual = path.read_bytes().decode()
    provisions(main, details, actual, expected, totals)
    print("103 selected statements, 23 entries mapped to 79 direct and 79 changed uses")
    print("568 names including 393 theorem declarations, 36 contradictions and 24 examples per solver")
    print("Stored records only. No compiler, kernel or solver execution.")
    if controls:
        adversarial(old, new, main, details, actual, expected, totals, calls)


def adversarial(old, new, main, details, actual, expected, totals, calls):
    count = 0

    def refuse(message, func, *args):
        nonlocal count
        try:
            func(*args)
        except ValueError as exc:
            if str(exc) != message:
                raise
            count += 1
            return
        raise RuntimeError("accepted " + message)

    refuse("initial statement list", selection, old+b" ", new)
    refuse("current statement list", selection, old, new+b" ")
    # Transfer L between two project propositions. All four headline
    # totals and all four rows of kind counts remain unchanged.
    d = json.loads(new)
    left = d["J"]["statements"][2]
    right = d["G"]["statements"][4]
    require(left[0] == right[0] and (left[2], right[2]) == ("R,L", "R"), "same-kind example")
    left[2], right[2] = right[2], left[2]
    refuse("row G5", selection, old, json.dumps(d).encode())
    d = json.loads(new)
    d["A"]["statements"][11], d["A"]["statements"][12] = (
        d["A"]["statements"][12], d["A"]["statements"][11])
    refuse("new entry 12", selection, old, json.dumps(d).encode())
    for code in DECISIONS:
        d = json.loads(new)
        row = d[code[0]]["statements"][int(code[1:])-1]
        row[2] = row[2].replace(",L", "")
        refuse("decision " + code, selection, old, json.dumps(d).encode())
    d = json.loads(new)
    d["G"]["topic"] += " "
    refuse("previous 98 entries", selection, old, json.dumps(d).encode())
    for spec, root, index, clean, altered, log, a, b in calls:
        def bad(msg, x=spec, s=clean, t=altered, u=log):
            refuse(msg, associate, x, root, index, s, t, u, a, b)

        bad("use count", x=spec.split("\n", 1)[1])
        bad("use count", u="")
        bad("use identity", s=clean.replace("-- ", "-- changed", 1))
        bad("changed use", t=clean)
        bad("reason", u=log.replace("Type mismatch", "Other", 1))
        first, second = [x.split() for x in spec.splitlines()[:2]]
        bad("use of named theorem", x=spec.replace(" " + first[2] + "\n", " " + second[2] + "\n", 1))
    refuse("opening proof counts", provisions, main.replace("393 named", "394 named"),
           details, actual, expected, totals)
    refuse("study proof counts", provisions, main, details.replace(" | 227 |", " | 226 |"),
           actual, expected, totals)
    refuse("proof totals", provisions, main, details.replace("568 distinct", "567 distinct"),
           actual, expected, totals)
    refuse("solver totals", provisions, main, details.replace("60 cases per", "59 cases per"),
           actual, expected, totals)
    refuse("printed uses", provisions, main, details, actual.replace("before_iff", "before"),
           expected, totals)
    require(count == 33, "control roster")
    print(count, "changes rejected for their stated reasons")


def run(write=False, controls=False):
    audit((HERE.parent / "statement-proofs/development/first-94.json").read_bytes(),
          (HERE / "topics.json").read_bytes(), (HERE.parents[2] / "README.md").read_text(),
          (HERE / "README.md").read_text(), write=write, controls=controls)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--write-uses"], ["--self-test"]):
        raise SystemExit("use no argument, --write-uses or --self-test")
    run(write="--write-uses" in sys.argv, controls="--self-test" in sys.argv)
