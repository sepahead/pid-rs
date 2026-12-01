"""Construct finite symmetric chains by taking one new binary coordinate at a time."""
from pathlib import Path
import json
import sys

output = Path(sys.argv[1])
chains = [[0]]
examples = {}
for n in range(1, 5):
    bit = 1 << (n - 1)
    lifted = []
    for members in chains:
        lifted.append(members + [members[-1] | bit])
        if len(members) > 1:
            lifted.append([member | bit for member in members[:-1]])
    chains = lifted
    if n >= 2:
        full = (1 << n) - 1
        proper = [[member for member in chain if 0 < member < full] for chain in chains]
        examples[str(n)] = [chain for chain in proper if chain]
with output.open("x") as f:
    json.dump(examples, f, indent=2)
    f.write("\n")
