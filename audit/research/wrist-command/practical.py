"""Visible erasures, abstention and a live wrong-tick test. No protocol changes."""
from __future__ import annotations

import argparse
from itertools import product
import json
from pathlib import Path
import shutil
import sys
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from runs import defaults, need, packet, projection, setup
from decision import GROUPS, points


def command(u, v):
    return min(100, 50-u+10*v)


def flagged(u, v, w, q, c):
    if q is not None:
        return q
    if u is None or v is None:
        return None
    return command(u, v)


def check_only(u, v, w, q, c):
    return q if q == command(u, v) else None


def previous(row, old):
    return tuple(b if a is None else a for a, b in zip(row, old, strict=True))


def run_table(domain):
    sizes = (51, 11, 11, 101, 1)
    erased = tried = wrong = rejected = changed = 0
    for u, v in points(domain, []):
        q = command(u, v)
        row = (u, v, v, q, 0)
        need(check_only(*row) == q, "rejected clean row")
        for group in GROUPS:
            for selected in product((False, True), repeat=len(group)):
                report = list(row)
                for i, missing in zip(group, selected, strict=True):
                    if missing:
                        report[i] = None
                need(flagged(*report) == q, "erasure")
                erased += 1
            for values in product(*(range(sizes[i]) for i in group)):
                report = list(row)
                for i, value in zip(group, values, strict=True):
                    report[i] = value
                answer = check_only(*report)
                rejected += int(answer is None)
                changed += int(report[3] != q)
                wrong += int(answer is not None and answer != q)
                tried += 1
    n = {"limited": 186, "broad": 561}[domain]
    need((erased, tried, wrong, changed) == (n*12, n*784, 0, n*100)
         and changed <= rejected < tried, "incomplete field test")
    return {"erasures": erased, "assignments": tried, "different_q": changed,
            "rejected": rejected, "wrong_accepted": wrong}


def all_tables():
    records = json.loads((HERE / "observations.json").read_bytes())
    samples = {}
    for version in ("3.10.0", "3.11.0"):
        first, second, third = [(*r[3:], 0) for r in records[version+"-00"]["ticks"][:3]]
        dropped = (third[0], third[1], third[2], None, 0)
        dropped_both = (second[0], None, None, second[3], 0)
        need(flagged(*dropped) == 30 and flagged(*dropped_both) == 40, "visible erasure")
        stale = previous(dropped, second)
        need(stale == previous(dropped_both, first) == (50, 3, 3, 40, 0), "forward fill")
        need(flagged(*stale) == 40 != third[3] and check_only(*stale) is None, "hidden erasure")
        need(check_only(1, 0, 0, 49, 0) == 49 != command(0, 0), "joint change can pass")
        need(flagged(None, 0, 0, None, 0) is None, "two missing groups")
        samples[version] = [first, second, third, stale]
    return {**{d: run_table(d) for d in ("limited", "broad")}, "lag_example": samples}


def live_checks(app, root, engine, version, body):
    api = setup(app.resolve(strict=True), packet()["sources"])
    defaults(version, engine, packet()["sources"])
    control = root / "control"
    p = api.Plan(api.example("many-to-many"))
    need(p.steps == 4, "unexpected layout")
    root.mkdir()
    live = api.routes.run(p, control, body, engine)
    (control / "live.json").write_text(api.routes.encode(live), encoding="utf-8")
    session, valid = projection(api, control, p, version, None)
    data = json.loads((HERE / "observations.json").read_bytes())[version+"-00"]
    need(valid["ticks"] == data["ticks"][:4], "control projection")
    other = root / "changed-journal"
    shutil.copytree(control, other)
    need(api.routes.verify(other) == live, "unchanged copy")
    journal = api.ticks(other)
    prior, current = [[r["evidence"]["intent"] for r in step["owners"]
                       if r["owner"] == "east"][0] for step in journal[:2]]
    need(prior[0] == 0 and current[0] == -1, "inert control")
    current[0] = prior[0]
    path = other / "ticks.jsonl"
    path.write_text("".join(api.routes.encode(r)+"\n" for r in journal), encoding="utf-8")
    need(path.read_bytes() != (control / "ticks.jsonl").read_bytes(), "journal unchanged")
    try:
        api.routes.verify(other)
    except ValueError as exc:
        need(str(exc) == "journal mismatch at tick 2", "wrong journal rejection")
    else:
        raise ValueError("accepted modified journal")
    original = api.ncp.Client.call
    altered = []

    def wrong_tick(client, op, message):
        response = original(client, op, message)
        if op == "step" and response.body.get("kernel") == "ka":
            need(response.body["tick"] == 1, "wrong tick for injection")
            response.body["tick"] = 0
            altered.append(response.identity)
        return response

    broken = root / "wrong-tick"
    with patch.object(api.ncp.Client, "call", wrong_tick):
        try:
            api.routes.run(p, broken, body, engine)
        except ValueError as exc:
            need(str(exc) == "incomplete tick 1; no further steps, see ticks.jsonl",
                 "wrong source rejection")
        else:
            raise ValueError("wrong tick accepted")
    step, = api.ticks(broken)
    owners = {r["owner"]: r for r in step["owners"]}
    origin = owners["ka"]
    need(step["tick"] == 1 and len(altered) == 1 and origin["status"] == "STARTED_WITHOUT_OUTPUT"
         and origin["evidence"]["stage"] == "result" and origin["evidence"]["error"] == "ValueError"
         and origin["evidence"]["response"] == altered[0], "wrong failure site")
    for i, name in enumerate(("east", "west")):
        need(owners[name]["status"] == "skipped", "body not skipped")
        requests = api.decoded(broken / f"world-{i}.ncpt")[::2]
        need([m.message["op"] for m in requests] == ["open", "prepare"], "body advanced")
    need(api.routes.verify(control)["run"] == session, "unaltered recording changed")
    print(version, "four good ticks, stale journal refused at 2, wrong source at 1, neither world stepped")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="mode", required=True)
    sub.add_parser("tables")
    live = sub.add_parser("live")
    for name in ("app", "root", "engine", "body"):
        live.add_argument(name, type=Path)
    live.add_argument("version", choices=("3.10.0", "3.11.0"))
    args = p.parse_args()
    if args.mode == "tables":
        print(json.dumps(all_tables(), sort_keys=True, indent=2))
    else:
        live_checks(args.app, args.root, args.engine, args.version, args.body)
