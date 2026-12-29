"""What changes when the east or west velocity stops feeding the neural inputs?"""
from pathlib import Path
import runpy

lib = runpy.run_path(str(Path(__file__).with_name("histories.py")))
need = lib["need"]
CELLS, WORLDS = lib["CELLS"], lib["WORLDS"]
VIEWS = ("east", "west")


def changes(base, alt, source):
    dest = 1-source
    target = WORLDS[dest]
    first = {}
    counts = dict(correction=0, events=0, cells=0, own_request=0, other_request=0,
                  other_applied=0, either_request=0, both_requests=0,
                  hidden_by_count=0, hidden_by_request=0)
    for a, b in zip(base["rows"], alt["rows"], strict=True):
        t = a[0]
        need(t == b[0], "pair time")
        begin, end = max(0, 200*t-210), 200*t-10
        ports = CELLS[source]

        def window(entry):
            return [[spike for spike in cell if begin < spike <= end]
                    for cell in entry["spike_steps"][ports]]

        events = window(base) != window(alt)
        cells = a[1][ports] != b[1][ports]
        here = a[2][WORLDS[source]] != b[2][WORLDS[source]]
        there = a[2][target] != b[2][target]
        applied = a[5][target] != b[5][target]
        changed = dict(correction=a[3][source] != b[3][source], events=events, cells=cells,
                       own_request=here, other_request=there, other_applied=applied,
                       either_request=here or there, both_requests=here and there,
                       hidden_by_count=events and not cells, hidden_by_request=cells and not there)
        for key, yes in changed.items():
            if yes:
                counts[key] += 1
                first.setdefault(key, t)
    for earlier, later in (("correction", "events"), ("events", "cells"),
                           ("cells", "either_request"), ("either_request", "other_request"),
                           ("other_request", "other_applied")):
        need(first.get(earlier, 65) <= first.get(later, 65), "possible order of effects")
    need(counts["own_request"] + counts["other_request"] ==
         counts["either_request"] + counts["both_requests"], "union")
    need(counts["events"] == counts["cells"] + counts["hidden_by_count"], "event loss")
    return dict(counts=counts, first=first)


def summary(runs, a, b, i):
    need(a[i] == "1" and b[i] == "0" and a[1-i] == b[1-i], "one intervention")
    per_input = {n: changes(entries[a], entries[b], i) for n, entries in runs.items()}
    keys = sorted(per_input["00"]["counts"])
    totals = {k: sum(q["counts"][k] for q in per_input.values()) for k in keys}
    affected = {k: sum(q["counts"][k] > 0 for q in per_input.values()) for k in keys}
    need(len(runs) == 10 and all(len(e[a]["rows"]) == len(e[b]["rows"]) == 64
                                 for e in runs.values()), "denominator")
    earliest = min(((q["first"]["other_request"], n) for n, q in per_input.items()
                    if "other_request" in q["first"]), default=None)
    example = {}
    if earliest is not None:
        t, n = earliest
        p = per_input[n]["first"]
        example.update(input=n, at=t, path=p,
                       traces={s: [runs[n][s]["rows"][k-1][:5] for k in sorted(
                           {t, p["cells"], p["events"], p["correction"], p["correction"]-1})]
                               for s in (a, b)})
    return dict(active=a, disabled=b, source=VIEWS[i], destination=VIEWS[1-i],
                matched_steps=640, schedules=10, affected=affected, totals=totals,
                other_mean_steps=[totals["other_request"], 10],
                by_input=per_input, earliest=example)


def comparisons(runs):
    result = {}
    for i, world in enumerate(VIEWS):
        for other in ("1", "0"):
            a, b = ("1"+other, "0"+other) if i == 0 else (other+"1", other+"0")
            result[world+"-other-"+other] = summary(runs, a, b, i)
    flags = lib["FLAGS"]
    rows = [r for choices in runs.values() for f in flags for r in choices[f]["rows"]]
    need(len(rows) == 2560, "rows in build")
    result["actuators"] = dict(
        steps=len(rows), triples=3*len(rows),
        reported_saturation=sum(sum(r[6]) for r in rows),
        differing_components=sum(sum(q/1000 != x for q, x in zip(r[2], r[5], strict=True))
                                  for r in rows),
        max_abs_difference=max(abs(q/1000-x) for r in rows
                               for q, x in zip(r[2], r[5], strict=True)))
    return result
