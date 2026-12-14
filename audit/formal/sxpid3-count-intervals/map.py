"""Print the transitive reduction of the 41 selected dependency sets."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from receipt import reference, require


def reduce_edges(records):
    # The reader has already checked that each list contains all ancestors.
    graph = {}
    for name, row in records.items():
        direct = set(row["dependencies"])
        for parent in row["dependencies"]:
            direct.difference_update(records[parent]["dependencies"])
        graph[name] = direct
    require(sum(map(len, graph.values())) == 43, "edge count")
    for name, parents in graph.items():
        seen = set()
        todo = list(parents)
        while todo:
            parent = todo.pop()
            if parent not in seen:
                seen.add(parent)
                todo.extend(graph[parent])
        require(sorted(seen) == records[name]["dependencies"], "expanded graph")
    return graph


def main():
    names, records = reference()
    graph = reduce_edges(records)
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
        for parent in sorted(graph[name]):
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
