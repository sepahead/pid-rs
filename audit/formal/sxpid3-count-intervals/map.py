"""Print the transitive reduction of the 41 selected dependency sets."""
import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    records = json.loads((root / "terms.json").read_text())
    names = json.loads((root / "statements.json").read_text())
    if records.keys() != names.keys() or len(records) != 41:
        raise ValueError("roster")
    print("# How the 41 checked statements depend on one another\n")
    print("An arrow points from a prerequisite to a result that uses it. "
          "The graph omits paths through earlier projects and hides an arrow "
          "when a longer displayed path already connects the same nodes. "
          "Use the [full types](STATEMENTS.txt) to check each premise.\n")
    print("```mermaid\nflowchart TD")
    for name in names:
        key = name.split(".")[-1]
        print(f'  n_{key}["{key}"]')
    for name in names:
        direct = set(records[name]["dependencies"])
        for parent in records[name]["dependencies"]:
            ancestors = records[parent]["dependencies"]
            if not set(ancestors).issubset(records[name]["dependencies"]) or name in ancestors:
                raise ValueError("not a strict dependency order")
            direct.difference_update(ancestors)
        for parent in sorted(direct):
            print(f'  n_{parent.split(".")[-1]} --> n_{name.split(".")[-1]}')
    print("```\n")
    print("**Reading key.** The node names omit the namespace. "
          "The module column identifies the source. OddProof is assembled "
          "from the original template and [the new body](attempt-03.txt).\n")
    print("| Full declaration | Module |\n|---|---|")
    for name, owner in names.items():
        link = owner if owner == "OddProof" else f"[{owner}]({owner}.lean)"
        print(f"| `{name}` | {link} |")


if __name__ == "__main__":
    main()
