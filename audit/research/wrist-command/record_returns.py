"""Run or read the fixed return-link comparison. Use the pinned local programs."""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import runpy
import sys
import time

HERE = Path(__file__).resolve().parent
BUILDS = ("3.10.0", "3.11.0")
SWITCHES = ("11", "01", "10", "00")  # east present, west present
PINS = {
    "feedback-plan.md": "a344f97cb09949576098f97250af353eb218ff27c15613736cf233554df2bb4a",
    "packet.json": "ace0a8979257e9ef56fb73267b06208888b9fcae1c7f2eacd8d12bae20cf8cda",
    "repeat.json": "710859e6992a5c557febcc79ae27bd99d2c2edd3760bc4116a5c4adca965748f",
    "runs.py": "4c2935cc14b21c020ddd3969eec4a776011b6c0c7b70e0201f6273c670606903",
}


def need(test, reason):
    if not test:
        raise ValueError(reason)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def encode(data):
    return json.dumps(data, allow_nan=False, sort_keys=True, separators=(",", ":"))


def sources():
    for path, value in PINS.items():
        need(digest(HERE / path) == value, path)
    for path, value in json.loads((HERE / "repeat.json").read_bytes())["pins"].items():
        need(digest(HERE / path) == value, path)
    return runpy.run_path(str(HERE / "runs.py"))


def milli(values):
    out = []
    for value in values:
        need(type(value) in (float, int) and -5 <= value <= 5, "invalid request")
        q = round(1000 * value)
        need(q / 1000 == value, "request off grid")
        out.append(q)
    return out


def read_one(api, root, plan, build, flags):
    """Check all six recordings and compare journal values with payloads."""
    summary = api.routes.verify(root)
    need(encode(summary) == encode(api.load(root / "live.json")), "replay")
    need(plan.identity == digest(root / "plan.json"), "unexpected plan bytes")
    need((summary["nest"], summary["ticks"], summary["completed_us"], summary["unread_us"],
          summary["routed_counts"]) == (build, 64, 1279000, 1000, 640), "run bounds")
    need(len(list(root.iterdir())) == 11 and len(list(root.glob("*.ncpt"))) == 6, "inventory")
    api.Simulations().check_reference(plan.data, root)
    ports = [api.decoded(root / f"source-{i}.ncpt") for i in range(2)]
    bodies = [api.decoded(root / f"world-{i}.ncpt") for i in range(2)]
    ids = [p[3].message["body"]["ids"] for p in ports]
    need([[len(pop) for pop in item] for item in ids] == [[2], [2, 1]], "population sizes")
    groups = [sum(k, []) for k in ids]
    need(all(g == sorted(set(g)) for g in groups), "identity within a kernel")
    trains = [[] for _ in range(5)]
    rows = []
    journal = api.ticks(root)
    need(len(journal) == 64, "journal length")
    for t, item in enumerate(journal, 1):
        need(t == item["tick"] and [r["owner"] for r in item["owners"]] ==
             ["ka", "kb", "east", "west"], "journal order")
        need(all(r["status"] == "ok" for r in item["owners"]), "failure")
        owners = [r["evidence"] for r in item["owners"]]
        end = 20000 * t - 1000
        start = max(0, end - 20000)
        offsets = []
        counts = [0] * 5
        for i, port in enumerate(ports):
            req = port[2 + 2 * t].message["body"]
            addition = req["feedback"]
            need(req["tick"] == t and (addition is None) == (flags[i] == "0"), "disabled input")
            previous = bodies[i][1 + 2 * t]
            observed = previous.message["body"]["observation"]
            need(observed["tick_index"] == t - 1, "feedback step")
            value = observed["velocity_mps"][5*i]
            need(t != 1 or value == 0, "initial velocity")
            if addition is not None:
                expected = min(100, max(-100, round(-20 * value)))
                need(addition == {"add_pa": expected, "response": previous.identity},
                     "wrong feedback or response")
            offsets.append(0 if addition is None else addition["add_pa"])
            resp = port[3 + 2 * t].message["body"]
            need([resp["start_us"], resp["end_us"]] == owners[i]["window"] ==
                 [start, end], "event interval")
            for stamp, cell in resp["events"]:
                need(start < stamp <= end and stamp % 100 == 0, "time")
                index = 2 * i + groups[i].index(cell)
                trains[index].append(stamp // 100)
                counts[index] += 1
        a, b, c, d, e = counts
        need([owners[i]["counts"] for i in range(2)] == [[a, b, a+b], [c+d, c, e, d]],
             "individual or population count")
        commands, speed, applied, limited = [], [], [], []
        for i, port in enumerate(bodies):
            frame = port[3 + 2 * t].message["body"]
            key = "actuator_intent_acceleration_mps2"
            request = port[2 + 2 * t].message["body"][key]
            side = owners[2 + i]
            need(len(request) == 3 * (i+1) and request == frame["frame"][key] ==
                 side["intent"], "recorded request")
            commands += milli(request)
            need(side["applied"] == frame["frame"]["actuator_output_acceleration_mps2"]
                 and side["saturated"] == frame["frame"]["actuator_saturated"], "output")
            applied += side["applied"]
            limited += side["saturated"]
            sensor = frame["observation"]
            need(sensor == side["observation"] and sensor["tick_index"] == t and
                 sensor["drone_ids"] == (["alpha"] if i == 0 else ["bravo", "charlie"]) and
                 sensor["estimate_available"] == [True] * (1+i), "velocity estimate")
            speed.append(sensor["velocity_mps"][i * 5])
        rows.append([t, counts, commands, offsets, speed, applied, limited])
    return summary["run"], {"plan": plan.identity, "rows": rows, "spike_steps": trains}


def check_prior(entry, reference):
    need(entry["spike_steps"] == reference["spike_steps"], "prior spikes")
    need([r[3] for r in entry["rows"]] == reference["feedback_pa"], "prior return")
    for (_, (x, y, b0, b1, _), v, *_), old in zip(entry["rows"], reference["ticks"], strict=True):
        z = b0 + b1
        u = min(50, 10*z + x)
        need([x, y, z, u, y, y, 50-u+10*y] == old and v[0] == 100*(old[-1]-50),
             "prior count or east command")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("run", "read", "parent"))
    parser.add_argument("app", type=Path)
    parser.add_argument("root", type=Path)
    parser.add_argument("--body", type=Path)
    parser.add_argument("--engines", nargs=2, type=Path, metavar=("NEST310", "NEST311"))
    args = parser.parse_args()
    clock = time.monotonic()
    live = args.mode == "run"
    parent = args.mode == "parent"
    need(live == (args.engines is not None) == (args.body is not None), "live dependencies")
    module = sources()
    design = module["packet"]()
    data = design["sources"]
    api = module["setup"](args.app.resolve(strict=True), data)
    reference = json.loads((HERE / "observations.json").read_bytes())
    if live:
        need(digest(args.body) == data["body_sha256"], "expected compiled body")
        for version, path in zip(BUILDS, args.engines, strict=True):
            module["defaults"](version, path, data)
        args.root.mkdir()
    histories, sessions, files = {}, set(), {}
    for i, version in enumerate(BUILDS):
        for label, steps, values, _ in module["schedules"](design, True):
            key = version + "-" + label
            need(steps == 64 and reference[key]["currents_pa"] == values, "input schedule")
            for flags in SWITCHES[:1] if parent else SWITCHES:
                name = key if parent else key + "-" + flags
                print(name, flush=True, file=sys.stderr)
                path = args.root / name
                raw = module["plan"](api, steps, values).data
                for bit, kernel in zip(flags, raw["kernels"], strict=True):
                    if bit == "0":
                        kernel["feedback"] = None
                plan = api.Plan(raw)
                if live:
                    result = api.routes.run(plan, path, args.body, args.engines[i])
                    (path / "live.json").write_text(api.routes.encode(result), encoding="utf-8")
                run, entry = read_one(api, path, plan, version, flags)
                need(name not in histories and run not in sessions, "repeated run")
                if flags == "11":
                    check_prior(entry, reference[key])
                histories[name] = entry
                sessions.add(run)
                files[name] = {p.name: digest(p) for p in path.iterdir()}
                need(time.monotonic() - clock < (7200 if live else 3600), "elapsed")
    names = {path.name for path in args.root.iterdir()}
    if parent:
        need(len(histories) == 20 and (names == set(histories) or names == set(reference)),
             "parent coverage")
    else:
        need(len(histories) == 80 and names == set(histories), "coverage")
    sources()
    print("Recordings", sha256(encode(files).encode()).hexdigest(), file=sys.stderr)
    print(encode(histories))


if __name__ == "__main__":
    main()
