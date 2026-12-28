"""Validate the finite stale-record screen against the retained and fresh controls."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import runs
import trains


def simulate(root, app, body, engines):
    design = runs.packet()
    records = json.loads((HERE / "observations.json").read_bytes())
    api = runs.setup(app.resolve(strict=True), design["sources"])
    fresh = engines is not None
    if fresh:
        root.mkdir()
    seen = {}
    for index, version in enumerate(("3.10.0", "3.11.0")):
        if fresh:
            runs.defaults(version, engines[index], design["sources"])
        for name, n, values, target in list(runs.schedules(design, True))[:5]:
            key = version + "-" + name
            p = runs.plan(api, n, values)
            folder = root / key
            if fresh:
                summary = api.routes.run(p, folder, body, engines[index])
                (folder / "live.json").write_text(api.routes.encode(summary), encoding="utf-8")
            run, row = runs.projection(api, folder, p, version, target)
            row["currents_pa"] = values
            runs.need(row == records[key], "control repeat")
            trains.review_run(row, n, values)
            seen[key] = run
    runs.need(len(set(seen.values())) == len(seen) == 10 and
              {p.name for p in root.iterdir()} == set(seen), "partial live checks")
    print("Five repeated control plans on each version. All 640 projections and event trains agree.")


def screen(binary):
    plan = json.loads((HERE / "lag.json").read_bytes())
    check = runs.need
    source = (HERE / "observations.json").read_bytes()
    records = json.loads(source)
    inputs = [records[f"3.10.0-{n:02}"] for n in range(10)]
    currents = "".join(" ".join(map(str, a["currents_pa"])) + "\n" for a in inputs)
    result = subprocess.check_output([binary, "read"], text=True, input=currents, timeout=60)
    count = 0
    for line, ref in zip(result.splitlines(), inputs, strict=True):
        steps = json.loads(line)
        for guess, tick, offsets in zip(steps, ref["ticks"], ref["feedback_pa"], strict=True):
            check(guess[:5] == [tick[3], tick[1], tick[6], tick[0], tick[2]] and
                  guess[6:] == offsets, "screen mismatch on development input")
            count += 1
    check(count == 640, "partial screen controls")
    print("640 matched development steps for east counts, request and both feedback currents.")
    result = subprocess.check_output([binary], timeout=1800)
    check(result == (HERE / "Screen.txt").read_bytes(), "screen output")
    x = plan["x_inclusive_start_end_stride"]
    lo, hi, stride = plan["b1_inclusive_start_end_stride"]
    n = (sum(len(range(start, end+1, step)) for start, end, step in x) *
         len(range(lo, hi+1, stride)) * len(plan["b0"]) * len(plan["y"]) * len(plan["trim"]))
    check(n == 612066 and result.startswith(f"plans {n} ".encode()), "screen size")
    print(result.decode(), end="")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=("run", "read", "screen"))
    p.add_argument("path", type=Path, help="control directory or search binary")
    p.add_argument("--app", type=Path)
    p.add_argument("--body", type=Path)
    p.add_argument("--engines", nargs=2, type=Path)
    a = p.parse_args()
    if a.mode == "screen":
        runs.need(not a.app and not a.body and not a.engines, "unexpected live options")
        screen(a.path.resolve(strict=True))
    else:
        runs.need(a.app and (a.mode == "run") == (a.body is not None) == (a.engines is not None),
                  "live arguments")
        simulate(a.path, a.app, a.body, a.engines)
