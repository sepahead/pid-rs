"""Identify destinations under specified erasures of fields, by exact counting."""
from collections import Counter
from itertools import combinations, groupby
from operator import itemgetter
from pathlib import Path
import runpy

lib = runpy.run_path(str(Path(__file__).with_name("histories.py")))
need = lib["need"]
SCHEMES = {
    "world-part": (0, 1),
    "drone-part": (2, 1),
    "part": (1,),
    "drone-axis": (2, 3),
    "part-axis": (1, 3),
}


def choices(keys, addresses):
    return [tuple(addresses[i][k] for k in keys) for i in lib["NAMED"]]


def choose(values):
    counts = Counter(values)
    return min(counts, key=lambda x: (-counts[x], x))


def cases(records, keys, part):
    addresses = lib["slots"](lib["plan"](lib["design"]()["00"], "11"))
    rows = []
    first = {}
    counts = dict(collision_keys=0, conflict_keys=0, errors=0, declines=0,
                  east_errors=0, west_errors=0)
    # First comparison: each run and step separately. Use the actual slots.
    for run, settings in sorted(records.items()):
        for tick, _, v, *_ in settings["11"]["rows"]:
            local = {}
            for i, key in zip(lib["NAMED"], choices(keys, addresses), strict=True):
                world, name = addresses[i][:2]
                if part != "all" and part != name:
                    continue
                rows.append(((run, tick, *key), v[i], world))
                local.setdefault(key, []).append((world, v[i]))
            for group in local.values():
                need(1 <= len(group) <= 2, "multiplicity")
                if len(group) == 1:
                    continue
                counts["collision_keys"] += 1
                ((a, u), (b, w)), = combinations(group, 2)
                need([a, b] == ["east", "west"], "paired destinations")
                if u != w:
                    counts["conflict_keys"] += 1
                    counts["errors"] += 1
                    counts["declines"] += 2
                    counts[("east" if u > w else "west") + "_errors"] += 1
                    if not first:
                        first = dict(run=run, tick=tick, east=u, west=w)
    # Second comparison: discard row order. Use only a sorted lookup key.
    totals = dict.fromkeys(counts, 0)
    blocks = 0
    by_key = itemgetter(0)
    for _, block in groupby(sorted(reversed(rows), key=by_key), key=by_key):
        entries = list(block)
        values = [value for _, value, _ in entries]
        value = choose(values)
        need((sum(v != value for v in values), value) ==
             min((sum(v != u for v in values), u) for u in set(values)), "best lookup")
        conflict = len(set(values)) != 1
        totals["collision_keys"] += int(len(values) > 1)
        totals["conflict_keys"] += int(conflict)
        if conflict:
            totals["declines"] += len(entries)
        else:
            need(all(v == value for v in values), "false acceptance")
        for _, u, side in entries:
            if value != u:
                totals[side+"_errors"] += 1
                totals["errors"] += 1
        blocks += 1
    n = 640 * {"wrist": 2, "elbow": 2, "lift": 1, "all": 5}[part]
    need(len(rows) == n == blocks+counts["collision_keys"], "number of queries")
    need(totals == counts, "direct pairs and lookup")
    return dict(counts, keys=blocks, queries=n, first=first, certain_right=n-counts["declines"],
                certain_wrong=0)


def study(records):
    out = {}
    for scheme, keys in SCHEMES.items():
        tab = {part: cases(records, keys, part) for part in ("wrist", "elbow", "lift", "all")}
        for k, value in tab["all"].items():
            if k != "first":
                need(value == sum(tab[p][k] for p in ("wrist", "elbow", "lift")), "totals")
        out[scheme] = tab
    need(out["part"] == out["part-axis"], "axis collision check")
    for mode in ("world-part", "drone-part", "drone-axis"):
        need(out[mode]["all"]["collision_keys"] == 0, "retained identity")
    # Change only a name and all references to it. Within each world it is still unique.
    alt = lib["plan"](lib["design"]()["00"], "11")
    west = alt["worlds"][1]
    west["drones"][0]["id"] = "alpha"
    for p in west["parts"]:
        if p["drone"] == "bravo":
            p["drone"] = "alpha"
    roster = lib["slots"](alt)
    need([len(set(choices(SCHEMES[k], roster))) for k in
          ("world-part", "drone-part", "drone-axis")] == [5, 3, 3], "drone name example")
    # Silent one-step case outside the denominator. The parent trains were checked in load.
    need(lib["commands"](alt, [0]*5) == [0]*9, "no command conflict for silence")
    return out
