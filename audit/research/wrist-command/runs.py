"""Check the named CREBAIN route on every first-window pair and ten longer inputs.

Use a fresh directory for 'run'. 'read' verifies an existing run. 'prior'
also checks the earlier report if its unmodified recordings are available.
Only import trusted pinned sources. See RESULTS.md for exact commands.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import subprocess
import sys
import time
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACKET = HERE / "packet.json"
SEAL = "ace0a8979257e9ef56fb73267b06208888b9fcae1c7f2eacd8d12bae20cf8cda"


def need(test, reason):
    if not test:
        raise ValueError(reason)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def packet():
    need(digest(PACKET) == SEAL, "changed design")
    return json.loads(PACKET.read_bytes())


def schedules(design, paired_only=False):
    study = design["paired"]
    currents = study["inputs_pa"].copy()
    for seed in study["seeds"]:
        rng = random.Random(seed)
        currents.append([rng.randrange(0, 2001, 100) for _ in range(5)])
    need(len(currents) == len(set(map(tuple, currents))) == 10, "paired schedules")
    for n, values in enumerate(currents):
        yield f"{n:02}", 64, values, None
    if not paired_only:
        a = design["first_window"]["currents_by_count_pa"]
        for u in range(51):
            z, x = divmod(u, 10)
            if x <= 5:
                for y in range(6):
                    yield f"u{u:02}-v{y}", 1, [a[x], a[y], a[z], 0, 0], [x, y, z]


def plan(api, length, values):
    data = api.example("many-to-many")
    data["steps"] = length
    drive, brake, trim = [p for k in data["kernels"] for p in k["populations"]]
    drive["currents_pa"] = values[:2]
    brake["currents_pa"] = values[2:4]
    trim["currents_pa"] = values[4:]
    return api.Plan(data)


def setup(app, sources):
    here = app / "integrations/ncp2-routes"
    for rel, expected in sources["crebain_files"].items():
        need(digest(here / rel) == expected, f"changed input {rel}")
    sdk = Path(os.environ["CREBAIN_NCP_PYTHON"]).resolve(strict=True).parent
    for options, value in [(["rev-parse", "HEAD"], sources["ncp"]), (["status", "--porcelain"], "")]:
        got = subprocess.check_output(["git", "-C", sdk, *options], text=True, timeout=30)
        need(got.strip() == value, "SDK revision or worktree changed")
    sys.path.insert(0, str(here))
    import test_routes as api

    need(Path(api.__file__).resolve() == here / "test_routes.py", "wrong test module")
    return api


def defaults(version, engine, sources):
    check = """import json, sys, nest
nest.verbosity = nest.VerbosityLevel.WARNING
nest.ResetKernel()
nest.SetKernelStatus({"resolution":0.1, "local_num_threads":1, "rng_seed":1})
p = nest.GetDefaults("iaf_psc_alpha")
print(json.dumps([nest.__version__,sys.version.split()[0],
   [p[k] for k in ['V_reset','E_L','V_m','tau_m','C_m','V_th','t_ref','I_e']]]))"""
    env = {"PYNEST_QUIET": "1", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
           "PATH": os.defpath, "LANG": "C"}
    import tempfile

    with tempfile.TemporaryDirectory() as home:
        output = subprocess.check_output(
            [engine, "-IB", "-c", check], env={**env, "HOME": home}, timeout=90
        )
    expected = {r["nest"]: r["python"] for r in sources["runtimes"]}
    need(json.loads(output) == [version, expected[version], [-70, -70, -70, 10, 250, -55, 2, 0]],
         "unexpected simulator, Python or neuron defaults")


def projection(api, folder, p, version, target):
    s = api.routes.verify(folder)
    need(s == api.load(folder / "live.json"), "replay/live disagreement")
    need(p.identity == api.Plan(api.load(folder / "plan.json")).identity, "wrong plan")
    need((s["ticks"], s["nest"], s["completed_us"], s["unread_us"], s["routed_counts"]) ==
         (p.steps, version, 20_000 * p.steps - 1_000, 1_000, 10 * p.steps), "run bounds")
    need(len(list(folder.glob("*.ncpt"))) == 6 and len(list(folder.iterdir())) == 11,
         "recording inventory")
    api.Simulations().check_reference(p.data, folder)
    east, west, body = [api.decoded(folder / (key + ".ncpt"))
                        for key in ("reducer-0", "reducer-1", "world-0")]
    src = [api.decoded(folder / f"source-{i}.ncpt") for i in range(2)]
    ids = [sum(port[3].message["body"]["ids"], []) for port in src]
    need(list(map(len, ids)) == [2, 3], "roster")
    event_steps = [[] for _ in range(5)]
    feedback, points = [], []
    for k, entry in enumerate(api.ticks(folder), 1):
        need(k == entry["tick"], "journal order")
        counts, offsets = [], []
        for i, port in enumerate(src):
            req = port[2 + 2 * k].message["body"]
            offsets.append(req["feedback"]["add_pa"])
            result = port[3 + 2 * k].message["body"]
            end = k * 20_000 - 1_000
            start = max(0, end - 20_000)
            need((result["start_us"], result["end_us"]) == (start, end), "event interval")
            trains = [[] for _ in ids[i]]
            for stamp, sender in result["events"]:
                need(start < stamp <= end and stamp % 100 == 0, "event time")
                trains[ids[i].index(sender)].append(stamp // 100)
            for train in trains:
                need(len(train) <= 5, "sixth spike")
                event_steps[len(counts)].extend(train)
                counts.append(len(train))
        need(k != 1 or offsets == [0, 0], "initial feedback")
        feedback.append(offsets)
        x, y, b0, b1, _ = counts
        z = b0 + b1
        if target is not None:
            need([x, y, z] == target and counts[3:] == [0, 0], "first window did not reach target")
        east_rows = east[2 * k].message["body"]["rows"]
        west_rows = west[2 * k].message["body"]["rows"]
        need([r[1] for r in east_rows] == [z, b0, x, y, x + y], "east counts")
        need(west_rows[1] == west_rows[2] == east_rows[3], "west source or count")
        u, v, w = min(50, 10 * z + x), y, west_rows[1][1]
        q = 50 - u + 10 * v
        requested = body[2 + 2 * k].message["body"]["actuator_intent_acceleration_mps2"][0]
        journal, = [r["evidence"]["intent"][0] for r in entry["owners"] if r["owner"] == "east"]
        need(requested == (q - 50) / 10 == journal, "command or journal")
        points.append([x, y, z, u, v, w, q])
    need(len(points) == p.steps, "missing steps")
    for train in event_steps:
        need(all(t1 - t0 >= 40 for t0, t1 in zip(train, train[1:])), "short spike spacing")
    return s["run"], {"ticks": points, "feedback_pa": feedback, "spike_steps": event_steps}


def unpack(folder, records, sources):
    old = sources["prior_material"]
    path = records / "exports.zip"
    need(digest(path) == old["exports"] and digest(records / "simulation.json") == old["projection"],
         "unexpected historical data")
    entries = json.loads((records / "simulation.json").read_bytes())["runs"]
    need(len(entries) == 20, "prior inventory")
    with zipfile.ZipFile(path) as archive:
        names = {r["name"] + "/" + file: sha for r in entries for file, sha in r["files"].items()}
        need(len(names) == len(archive.namelist()) == 220 and set(archive.namelist()) == set(names),
             "archive inventory")
        for name, sha in names.items():
            directory, filename = name.split("/")
            need(not {directory, filename} & {"", ".", ".."}, "archive name")
            dest = folder / directory / filename
            dest.parent.mkdir(exist_ok=True)
            with dest.open("xb") as file:
                file.write(archive.read(name))
            need(digest(dest) == sha, "archived file digest")
    return {entry["name"]: entry for entry in entries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("run", "read", "prior"))
    parser.add_argument("app", type=Path)
    parser.add_argument("root", type=Path)
    parser.add_argument("--body", type=Path)
    parser.add_argument("--engines", nargs=2, type=Path, metavar=("NEST310", "NEST311"))
    parser.add_argument("--records", type=Path)
    args = parser.parse_args()
    clock = time.monotonic()
    design = packet()
    sources = design["sources"]
    api = setup(args.app.resolve(strict=True), sources)
    live, prior = args.mode == "run", args.records is not None
    need((args.mode != "prior" or prior) and not (prior and live), "choose one campaign")
    need((args.body is not None) == live == (args.engines is not None), "engine arguments")
    if args.mode != "read":
        args.root.mkdir()
    old = {}
    if args.mode == "prior":
        old = unpack(args.root, args.records, sources)
    elif prior:
        record = args.records / "simulation.json"
        need(digest(record) == sources["prior_material"]["projection"], "prior revision")
        old = {r["name"]: r for r in json.loads(record.read_bytes())["runs"]}
    output, sessions, raw = {}, set(), {}
    if live:
        print("body SHA256", digest(args.body), file=sys.stderr)
    for index, version in enumerate(("3.10.0", "3.11.0")):
        if live:
            defaults(version, args.engines[index], sources)
        for label, length, values, target in schedules(design, prior):
            name = f"{version}-{label}"
            print(name, file=sys.stderr, flush=True)
            folder = args.root / name
            p = plan(api, length, values)
            if live:
                summary = api.routes.run(p, folder, args.body, args.engines[index])
                (folder / "live.json").write_text(api.routes.encode(summary), encoding="utf-8")
            session, data = projection(api, folder, p, version, target)
            need(session not in sessions and name not in output, "repeated session or run")
            sessions.add(session)
            raw[name] = {file.name: digest(file) for file in sorted(folder.iterdir())}
            if prior:
                ref = old[name]
                need(session == ref["run"] and raw[name] == ref["files"] and values == ref["currents_pa"]
                     and p.identity == ref["plan"], "prior run mismatch")
                need([t + [51 if t[-1] == 100 else t[-1] % 51] for t in data["ticks"]] == ref["ticks"],
                     "prior projected commands")
            output[name] = {"currents_pa": values, **data}
            need(time.monotonic() - clock < (4 if live else 3) * 3600, "elapsed time")
    need(len(output) == (20 if prior else 392) and {p.name for p in args.root.iterdir()} == set(output),
         "incomplete or extra runs")
    need(not prior or set(old) == set(output), "prior coverage")
    for label in (name[7:] for name in output if name.startswith("3.10.0-")):
        need(output["3.10.0-" + label] == output["3.11.0-" + label], "paired version difference")
    raw_json = json.dumps(raw, sort_keys=True, separators=(",", ":"))
    print("file table SHA256", hashlib.sha256(raw_json.encode()).hexdigest(), file=sys.stderr)
    print(json.dumps(output, sort_keys=True, separators=(",", ":"), allow_nan=False))


if __name__ == "__main__":
    main()
