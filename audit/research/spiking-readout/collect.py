"""Run one numbered phase. Training and evaluation write separate empty directories."""
from __future__ import annotations

import argparse
import lzma
from pathlib import Path
import signal
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit
import host
import model as m
import recording
import train


def timed_out(signum, frame):
    raise TimeoutError("external check exceeded 180 seconds")


def plan(version, evaluation):
    if evaluation:
        return [[method, condition, *start] for condition in audit.CONDITIONS
                for method in audit.METHODS for start in audit.TEST]
    return [["teacher","clean",*start] for start in audit.TRAIN]


def compress(path, data):
    with lzma.open(path,"xb",format=lzma.FORMAT_XZ,preset=6) as out:
        for record in data:
            out.write((m.pack(record)+"\n").encode("ascii"))


def decompress(path):
    with lzma.open(path,"rb") as stream:
        return [m.decode(line) for line in stream]


def programs():
    files = ("model.py","controller.py","host.py","direct.py","train.py","audit.py","recording.py",
             "collect.py","PLAN.md","revision.json","packet.json")
    return {f:m.digest(m.HERE/f) for f in files}


def load_training(training, version, frozen_sha):
    fit = recording.read(training/"frozen.json")
    m.need(m.digest(training/"frozen.json") == frozen_sha == recording.identity(fit), "training freeze")
    check = recording.read(training/"complete.json")
    m.need(check["dataset"] == m.digest(training/"records.jsonl.xz") and check["frozen"] == frozen_sha
           and check["episodes"] == 12 and check["version"] == version, "incomplete training")
    audit.training(decompress(training/"records.jsonl.xz"), fit, recording.read(training/"ranks.json"), version)
    return fit


def phase(p, dest, training, frozen_sha, *, review=False):
    start_time = time.monotonic()
    evaluation = training is not None
    m.need((frozen_sha is not None)==evaluation, "supply the training directory and frozen file digest together")
    fit = load_training(training,p.version,frozen_sha) if evaluation else None
    agenda = plan(p.version,evaluation)
    m.need(len(agenda)==(468 if evaluation else 12), "all episodes")
    if not review:
        dest.mkdir(exist_ok=False, parents=True)
    inputs = dict(programs=programs(), agenda=agenda, version=p.version,
                  phase="evaluation" if evaluation else "training", fit=frozen_sha,
                  runtime_sha256=m.digest(p.runtime), host=m.digest(p.loop), body=m.digest(p.body))
    if not review:
        m.save(dest/"inputs.json",inputs)
    recording.same(recording.read(dest/"inputs.json"),inputs,"launch inputs")
    api = recording.roster(p)
    signal.signal(signal.SIGALRM,timed_out)
    episodes, roster = [], []
    names = set()
    retained = 0
    for i, (method,condition,x,v) in enumerate(agenda):
        root = dest/f"{i:03d}"
        if not review:
            m.need(time.monotonic()-start_time < 36000, "simulation wall time")
            host.episode(p, root, method, fit, condition, x, v)
        signal.alarm(180)
        try:
            values, rec = recording.inspect(root, p, api, x, v, method, fit, condition, fresh=not review)
            audit.check_run(values,method,condition,(x,v),fit)
            m.need(not names.intersection(rec["sessions"]) and rec["requests"]==[304,303,304],
                   "sessions and requests")
            names.update(rec["sessions"])
            if not review:
                m.save(root/"verified-input.json",rec)
            recording.same(recording.read(root/"verified-input.json"),rec,"recording receipt")
            retained += sum(f.stat().st_size for f in root.rglob("*") if f.is_file())
            m.need(retained < 40*2**30, "retained data budget")
            episodes.append(values)
            roster.append(rec)
        finally:
            signal.alarm(0)
        print(f"{p.version} {i+1}/{len(agenda)} {method} {condition} {x} {v} {retained}",flush=True)
    m.need(len(names)==len(agenda)*3 and len(episodes)==len(agenda) and programs()==inputs["programs"],
           "phase or input drift")
    output = dest/"records.jsonl.xz"
    if not review:
        compress(output,episodes)
        m.save(dest/"receipts.json",roster)
    recording.same(decompress(output),episodes,"reduced observations")
    recording.same(recording.read(dest/"receipts.json"),roster,"all receipts")
    if not evaluation:
        fit,details = train.train(episodes,p.version)
        audit.training(episodes,fit,details,p.version)
        if not review:
            m.save(dest/"ranks.json",details)
            m.save(dest/"frozen.json",fit)
        recording.same(recording.read(dest/"ranks.json"),details,"all ranks")
        recording.same(recording.read(dest/"frozen.json"),fit,"selected rules")
    report = dict(episodes=len(episodes), version=p.version, dataset=m.digest(output),
                  frozen=recording.identity(fit), receipts=m.digest(dest/"receipts.json"),
                  inputs=m.digest(dest/"inputs.json"), raw_bytes=retained)
    if not review:
        m.save(dest/"complete.json",report)
    recording.same(recording.read(dest/"complete.json"),report,"phase result")
    print(m.pack(report),flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    host.options(parser)
    parser.add_argument("out", type=Path)
    parser.add_argument("--training", type=Path)
    parser.add_argument("--frozen-sha")
    parser.add_argument("--review", action="store_true", help="read the retained recordings without a simulation")
    args = parser.parse_args()
    phase(host.paths(args),args.out.resolve(),args.training,args.frozen_sha,review=args.review)


if __name__ == "__main__":
    main()
