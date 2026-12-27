"""Exercise refusal paths in the full checker without modifying its source file.

A mutated script runs in another interpreter. Each expected failure has a
specific diagnostic. Run the unmodified study separately in both modes.
"""
from pathlib import Path
import subprocess
import sys
import tempfile

SOURCE = Path(__file__).with_name("theory_checks.py")

# id, exact replaced string, exact replacement, terminal diagnostic
SOLVE = "        atoms = np.linalg.solve(zeta, cumulative)"
BAL = "                    members = ball(law, n, r, f)"
COST = "            finite(direct, \"Hamming gain\")"
QUERIES = "                require(observed == by_truth[z], \"omitted report\")"
CASES = (
    ("nan", SOLVE, SOLVE + '\n        atoms.fill(float("nan"))', "nonfinite atoms"),
    ("skip", "for case in range(300):", "for case in range(0):", "incomplete check roster"),
    ("example", "ratio = pbt / (pb * pt[z[3]])", "ratio = Fraction(1)", "exact example ratio"),
    ("silent", "informative_profile.append(informative(law, n, f))",
     'informative_profile.append(float("nan"))', "nonfinite or invalid informative mean"),
    ("report", BAL, "                    r = s\n" + BAL, "unexpected or repeated report"),
    ("missing", QUERIES, "                observed.pop()\n" + QUERIES, "omitted report"),
    ("gain", COST, '            direct = float("nan")\n' + COST, "nonfinite or invalid Hamming gain"),
    ("mi", '        finite(mi, "mutual information")',
     '        mi = float("nan")\n        finite(mi, "mutual information")',
     "nonfinite or invalid mutual information"),
    ("infinite", SOLVE, SOLVE + '\n        atoms[-1] = float("inf")', "nonfinite atoms"),
    ("rank", SOLVE, SOLVE + "\n        atoms = atoms[:-1]", "shape or type of atoms"),
    ("object", SOLVE, SOLVE + "\n        atoms = atoms.astype(object)", "shape or type of atoms"),
    ("zeta", SOLVE, SOLVE + "\n        zeta[0, 0] = 0.0", "order disagrees with event inclusion"),
    ("mean", SOLVE, SOLVE + '\n        cumulative[1] = float("nan")', "nonfinite means"),
    ("cancel", SOLVE, SOLVE + "\n        atoms[0] += 0.1\n        atoms[1] -= 0.1",
     "node reconstruction"),
    ("order", "        acs = antichains(n)", "        acs = antichains(n)[1:]", "missing antichain"),
    ("truth", BAL, BAL + "\n                    members += members[:1]", "ball membership"),
    ("large", COST, "            direct += 2e-12\n" + COST, "threshold identity"),
    ("parity", "(a, b, c, a ^ b ^ c)", "(a, b, c, a)", "exact example ratio"),
    ("mass", "    require(law and all(type(p)",
     "    law[next(iter(law))] = 0\n    require(law and all(type(p)", "input distribution"),
    ("number", "for case in range(300):", "for case in range(299):", "incomplete check roster"),
    ("identifier", "record_input(hasher, case, alphabet, law)\n        counters",
     "record_input(hasher, 0, alphabet, law)\n        counters", "changed seeded laws"),
)


def main():
    source = SOURCE.read_text()
    seen = set()
    with tempfile.TemporaryDirectory() as name:
        script = Path(name) / "changed.py"
        for case, before, after, reason in CASES:
            if source.count(before) != 1 or before == after or case in seen:
                raise ValueError(f"{case}: mutation site")
            script.write_text(source.replace(before, after))
            cmd = [sys.executable, "-OIB" if sys.flags.optimize else "-IB", str(script)]
            result = subprocess.run(cmd, check=False, capture_output=True, timeout=600)
            last = result.stderr.decode().splitlines()[-1:]
            if result.returncode != 1 or last != ["ValueError: " + reason] or result.stdout:
                raise ValueError(f"{case}: {result.returncode} {result.stdout!r} {last!r}")
            seen.add(case)
    if len(seen) != 21:
        raise ValueError("control count")
    print(f"Dense identities: {len(seen)} altered programs rejected for the stated reason")


if __name__ == "__main__":
    main()
