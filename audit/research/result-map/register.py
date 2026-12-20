"""Reproduce the 339 source declarations and attach each theorem's recorded axiom response."""
from collections import Counter
from pathlib import Path
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1] / "formal/lean/PidFiniteConvergence"
REPLAY = runpy.run_path(str(HERE.parent / "symmetric-response/replay.py"))
need = REPLAY['need']


def render():
    inputs = REPLAY["read_inputs"]()
    names = REPLAY["recorded"](inputs)
    calls = inputs["FiniteAxioms.txt"].decode().replace(",\n ", ", ").splitlines()
    responses = dict(zip(names, calls, strict=True))
    seen = set()
    modules = []
    summary = []
    numbers = Counter()
    evidence = Counter()
    intro = """# The finite-alphabet proof register

Sepehr Mahmoudian · December 2026

**What did Lean check?** Start with a question. Does a positive limiting probability eventually give a positive input to a logarithm? Follow the first theorem below. It assumes convergence and a positive limit. The analyst must justify convergence for the sampling scheme. This distinction recurs throughout the register.

The eight modules use the namespace `PidFiniteConvergence`. Each link gives the line where the declaration starts. The table counts only declarations written in those modules. Compiler-generated helpers, imports, repeated checks and two files that compare intended statements with formal ones contribute no extra names.

| Module | Theorems | Definitions | Other | Total |
|---|---:|---:|---:|---:|"""
    for module in REPLAY["MODULES"]:
        path = PROJECT / (module + ".lean")
        rows = []
        counts = Counter()
        for line, text in enumerate(path.read_text().splitlines(), 1):
            m = re.match(r"^(?:@\[simp\] )?(?:noncomputable )?(theorem|inductive|abbrev|structure|def) (\S+)", text)
            if not m:
                continue
            kind, name = m.groups()
            need(name not in seen, "duplicate declaration")
            seen.add(name)
            counts[kind] += 1
            label = "—"
            if kind == "theorem":
                result = responses[name]
                need(result.startswith(f"'PidFiniteConvergence.{name}' "), "wrong name")
                label = ("None" if result.endswith("does not depend on any axioms") else
                         "One" if result.endswith("[propext]") else "Three")
                evidence[label] += 1
            rows.append(f"| {kind} | [`{name}`](../../formal/lean/PidFiniteConvergence/{path.name}#L{line}) | {label} |")
        numbers.update(counts)
        others = len(rows) - counts["theorem"] - counts["def"]
        summary.append(f"| {module} | {counts['theorem']} | {counts['def']} | {others} | {len(rows)} |")
        modules.extend(("", "## " + module, "", "| Kind | Declaration | Axioms |", "|---|---|---|", *rows))
    need(numbers == dict(theorem=246, inductive=7, structure=1, abbrev=1, **{"def": 84}), "declaration counts")
    need(evidence == {"Three": 231, "One": 7, "None": 8}, "recorded axiom counts")
    notes = """| **Total** | **246** | **84** | **9** | **339** |

The nine other declarations are seven inductive types, a structure and an abbreviation. The 246 theorems include supporting lemmas. They do not measure the number of original contributions.

**Axioms in a theorem.** “Three” means propositional extensionality, classical choice and soundness of quotient types. “One” means propositional extensionality only. “None” means no axioms in the reported dependencies. A dash marks a declaration outside the theorem query. The [246 exact replies](../symmetric-response/FiniteAxioms.txt) give 231, 7 and 8 theorems in the three groups.

This is the [supplementary stock Lean 4.34.1 replay](../symmetric-response/README.md) of unchanged sources. The [historical baseline](../../formal/LEAN_4_33_FREEZE_AND_REPLAY.md) is separate. The imported definitions, the proof assistant and its environment still matter. The register excludes the four declarations about the symmetric-response formula. For the selected mathematical results, see the [topic register](README.md).
"""
    return "\n".join((intro, *summary, notes.rstrip(), *modules, ""))


if __name__ == "__main__":
    result = render()
    if sys.argv[1:] == ["--emit"]:
        sys.stdout.write(result)
    else:
        need(not sys.argv[1:], "use --emit or no arguments")
        need(result.encode() == (HERE / "LEAN.md").read_bytes(), "stale register")
        print("Eight modules, 339 declarations, 246 theorem names and axiom replies matched")
