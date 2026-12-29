"""Audit the order, units and contents of the retained return comparison."""
from bisect import bisect_right
from hashlib import sha256
from itertools import combinations
import json
from math import isfinite
from pathlib import Path
import random

HERE = Path(__file__).resolve().parent
BUILDS = ("3.10.0", "3.11.0")
FLAGS = ("11", "01", "10", "00")  # positions east then west
STEPS = 64
UNUSED = (2, 5, 6, 7)
NAMED = (0, 1, 3, 4, 8)
CELLS = (slice(0, 2), slice(2, 5))
WORLDS = (slice(0, 3), slice(3, 9))


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def encode(value):
    return json.dumps(value, allow_nan=False, sort_keys=True, separators=(",", ":"))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def read(path, expected=None):
    if expected is not None:
        need(digest(path) == expected, "changed " + path.name)
    raw = path.read_bytes()
    obj = json.loads(raw)
    need(raw == (encode(obj) + "\n").encode(), "not the complete canonical input")
    return obj


def design():
    path = HERE / "packet.json"
    need(digest(path) == "ace0a8979257e9ef56fb73267b06208888b9fcae1c7f2eacd8d12bae20cf8cda",
         "changed inputs")
    p = json.loads(path.read_bytes())["paired"]
    inputs = p["inputs_pa"].copy()
    for seed in p["seeds"]:
        rng = random.Random(seed)
        inputs.append([100 * rng.choice(range(21)) for _ in range(5)])
    need(len(inputs) == len(set(map(tuple, inputs))) == 10 and p["steps"] == STEPS, "design")
    return {f"{i:02}": currents for i, currents in enumerate(inputs)}


def plan(currents, flags):
    """Transcribe the pinned two-world specification and compare each plan identity."""
    def population(name, values):
        return dict(network=name, name="motor", currents_pa=values)

    def route(network, neuron, world, part, gain):
        return dict(kernel="ka" if network == "drive" else "kb", network=network,
                    population="motor", neuron=neuron, world=world, part=part, gain=gain)

    def drone(name, x, y, z):
        return dict(id=name, start_m=[x, y, z])

    def arm(name):
        return [dict(name="wrist", drone=name, axis="x"),
                dict(name="elbow", drone=name, axis="y")]

    need(flags in FLAGS, "switch pair")
    a = dict(world="east", part="wrist") if flags[0] == "1" else None
    b = dict(world="west", part="lift") if flags[1] == "1" else None
    return dict(
        version=1, tick_ms=20, workers=2, steps=STEPS,
        kernels=[
            dict(id="ka", feedback=a, populations=[population("drive", currents[:2])]),
            dict(id="kb", feedback=b, populations=[population("brake", currents[2:4]),
                                                    population("trim", currents[4:])])],
        worlds=[
            dict(id="east", drones=[drone("alpha", 0, 0, 5)], parts=arm("alpha")),
            dict(id="west", drones=[drone("bravo", 10, 0, 5), drone("charlie", -3, 4, 9)],
                 parts=arm("bravo") + [dict(name="lift", drone="charlie", axis="z")])],
        routes=[
            route("brake", None, "east", "wrist", -1000),
            route("brake", 0, "east", "elbow", 200),
            route("drive", 0, "east", "wrist", -100),
            route("drive", 1, "east", "wrist", 1000),
            route("drive", None, "east", "elbow", 250),
            route("drive", None, "west", "wrist", 500),
            route("drive", 1, "west", "elbow", -100),
            route("drive", 1, "west", "lift", 500),
            route("trim", 0, "west", "lift", -500),
            route("brake", 1, "west", "wrist", 500)])


def slots(p):
    """Physical position in the concatenation of the two command vectors."""
    output = {}
    seen = set()
    offset = 0
    for world in p["worlds"]:
        drones = [d["id"] for d in world["drones"]]
        need(drones == sorted(set(drones)), "drone order")
        for part in world["parts"]:
            name = (world["id"], part["name"])
            axis, body = part["axis"], part["drone"]
            need(axis in ("x", "y", "z") and body in drones, "address")
            index = offset + 3*drones.index(body) + "xyz".index(axis)
            need(name not in seen and index not in output, "duplicate destination")
            output[index] = (*name, body, axis)
            seen.add(name)
        offset += 3*len(drones)
    need(offset == 9 and set(output) == set(NAMED), "selected axes")
    return output


def limit(v):
    return min(5000, max(-5000, v))


def commands(p, counts):
    loc = {key[:2]: index for index, key in slots(p).items()}
    cells = {}
    first = 0
    for kernel in p["kernels"]:
        for pop in kernel["populations"]:
            end = first + len(pop["currents_pa"])
            cells[kernel["id"], pop["network"], pop["name"]] = counts[first:end]
            first = end
    need(first == len(counts) == 5, "cell total")
    result = [0]*9
    for row in p["routes"]:
        seq = cells[row["kernel"], row["network"], row["population"]]
        j = row["neuron"]
        count = sum(seq) if j is None else seq[j]
        target = loc[row["world"], row["part"]]
        result[target] = limit(result[target] + row["gain"]*count)
    return result


def direct(counts):
    # This simplification holds for 0..5 spikes per cell, which is checked.
    x, y, b0, b1, trim = counts
    need(all(type(v) is int and 0 <= v <= 5 for v in counts), "cell range")
    u = min(50, x + 10*(b0+b1))
    return [(10*y-u)*100, 200*b0 + 250*(x+y), 0,
            500*min(10, x+y+b1), -100*y, 0, 0, 0, 500*(y-trim)]


def series(trains, currents):
    need(len(trains) == len(currents) == 5, "roster")
    for train, bias in zip(trains, currents, strict=True):
        need(all(type(t) is int and 1 <= t <= 12790 for t in train), "spike time")
        need(all(y-x >= 40 for x, y in zip(train, train[1:])), "spacing")
        need(bias or not train, "silent cell")
    rows = [[0]*5 for _ in range(STEPS)]
    for i, train in enumerate(trains):
        for t in train:
            rows[(t+9)//200][i] += 1
    for k in range(STEPS):
        end = 200*k + 190
        start = max(0, end-200)
        need(rows[k] == [bisect_right(s, end)-bisect_right(s, start) for s in trains],
             "event partition")
    return rows


def correction(speed):
    # Same binary64 multiplication as the reference. Round to nearest, even on ties.
    q = round(-20 * speed)
    return min(100, max(-100, q))


def validate(entry, flags, currents, reference):
    need(set(entry) == {"rows", "plan", "spike_steps"}, "entry fields")
    p = plan(currents, flags)
    need(sha256(encode(p).encode()).hexdigest() == entry["plan"], "route identity")
    rows = entry["rows"]
    need(len(rows) == STEPS, "step total")
    trains = entry["spike_steps"]
    counted = series(trains, currents)
    if flags == "11":
        need(reference["currents_pa"] == currents, "schedule")
        need(reference["spike_steps"] == trains, "earlier events")
        need(len(reference["ticks"]) == len(reference["feedback_pa"]) == STEPS, "earlier total")
    speed = [0.0, 0.0]
    for j, (tick, counts, vector, addition, velocity, applied, limited) in enumerate(rows):
        need(type(tick) is int and tick == j+1, "step")
        need(counts == counted[j], "spikes per cell")
        need(len(vector) == 9 and all(type(v) is int for v in vector), "command shape")
        need(all(vector[i] == 0 for i in UNUSED), "unused axis")
        need(direct(counts) == commands(p, counts) == vector, "named command")
        need(all(type(n) is int for n in addition) and
             [correction(v) if b == "1" else 0 for v, b in zip(speed, flags, strict=True)] ==
             addition, "current adjustment")
        need(len(velocity) == 2 and len(applied) == 9 and len(limited) == 3 and
             all(type(n) in (float, int) and isfinite(n) for n in velocity+applied) and
             all(type(v) is bool for v in limited), "sensor or actuator fields")
        speed = velocity
        if flags == "11":
            x, y, b0, b1, _ = counts
            z = b0 + b1
            u = min(50, 10*z+x)
            need(reference["ticks"][j] == [x, y, z, u, y, y, vector[0]//100 + 50],
                 "earlier reduction")
            need(reference["feedback_pa"][j] == addition, "earlier adjustment")


def compare(entries, label):
    need(set(entries) == set(FLAGS) and len({e["plan"] for e in entries.values()}) == 4,
         "four plans")
    need(len({encode(entry["rows"][0]) for entry in entries.values()}) == 1, "first step")
    for a, b in combinations(FLAGS, 2):
        x, y = entries[a], entries[b]
        for k, sl in enumerate(CELLS):
            j = next((u for u in range(STEPS)
                      if x["rows"][u][3][k] != y["rows"][u][3][k]), STEPS)
            if a[k] == b[k] == "0":
                need(j == STEPS, "disabled return")
            for tx, ty in zip(x["spike_steps"][sl], y["spike_steps"][sl], strict=True):
                need([t for t in tx if t <= 200*j] == [t for t in ty if t <= 200*j],
                     "spike before adjustment")
        if label in ("01", "02") and a[0] == b[0]:
            stop = 9 if label == "01" else 3
            need(all(v[2][:stop] == w[2][:stop]
                     for v, w in zip(x["rows"], y["rows"], strict=True)), "zero bias control")


def load(root=HERE, seals=None):
    ref = read(HERE / "observations.json",
               "311e6cbcb83478faee1050baa56e8e155e71eb3472faa762d136836af02cb0ce")
    need(len(ref) == 392, "reference coverage")
    schedules = design()
    runs = {}
    for build in BUILDS:
        d = read(root / f"returns-{build}.json", None if seals is None else seals[build])
        need(list(d) == [f"{build}-{n}-{f}" for n in schedules for f in sorted(FLAGS)],
             "build, schedule and switch order")
        runs[build] = {}
        for label, inputs in schedules.items():
            name = f"{build}-{label}"
            entries = {flag: d[name+"-"+flag] for flag in FLAGS}
            for flag, entry in entries.items():
                validate(entry, flag, inputs, ref[name])
            compare(entries, label)
            runs[build][label] = entries
        need(ref[f"{build}-u00-v0"]["spike_steps"] == [[] for _ in range(5)],
             "silent one-step case")
    return runs
