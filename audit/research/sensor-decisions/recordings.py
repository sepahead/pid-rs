"""Recompute the paired summary from retained row-loss comparisons."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
recordings = json.loads((root / "fault-tolerant-shared-exclusions/results/experiment-v3.json")
                        .read_bytes())["primary_four_physical_sensors"]["recordings"]
differences, fitted, worst = [], [], []
for recording in recordings.values():
    for k in (1, 2):
        for kind in ("random", "stuck", "worst"):
            case = recording["conditions"][f"f={k},k={k},{kind}"]
            if kind == "worst":
                worst.append(case["consistency"]["mean"]-case["prior"]["mean"])
                continue
            for name in ("oblivious", "oblivious_backoff", "prior", "single_average",
                         "subset_ensemble", "oracle", "oracle_row_unit"):
                delta = case["consistency"]["mean"] - case[name]["mean"]
                result = case["consistency-"+name]
                if abs(delta-result["mean"]) > 1e-12:
                    raise ValueError("unpaired means")
                if name.startswith("oracle"):
                    fitted.append(abs(delta))
                else:
                    differences.append(result)
crossings = [sum(a <= 0 <= b for a,b in (d[f"ci95_block{k}"] for d in differences))
             for k in (60, 360, 720)]
wins = sum(d["mean"] < 0 for d in differences)
print("wins, comparisons, intervals including zero", wins, len(differences), crossings)
print("largest absolute fitted gap and four worst-case excess losses", max(fitted), worst)
if ((wins, len(differences), crossings) != (39, 40, [4, 8, 8]) or len(fitted) != 16
        or not 0.080424 < max(fitted) < 0.080425 or len(worst) != 4 or min(worst) <= 0):
    raise ValueError("primary comparison")
