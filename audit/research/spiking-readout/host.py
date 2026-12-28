"""Launch a fixed, local CREBAIN configuration. Preserve failures and raw records."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model as m


@dataclass(frozen=True)
class Paths:
    runtime: Path
    version: str
    loop: Path
    body: Path
    crebain: Path
    engram: Path
    sdk: Path

    def env(self, home):
        return dict(HOME=str(home), PATH=os.defpath, LANG="C", LC_ALL="C", PYTHONNOUSERSITE="1",
                    OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", PYNEST_QUIET="1",
                    PYTHONDONTWRITEBYTECODE="1", CREBAIN_NCP_PYTHON=str(self.sdk/"python"),
                    STUDY_CREBAIN=str(self.crebain), STUDY_ENGRAM=str(self.engram))


def options(parser):
    for name in ("runtime", "bin", "crebain", "engram", "sdk"):
        parser.add_argument("--"+name, type=Path, required=True)
    parser.add_argument("--version", choices=m.ENGINES, required=True)


def paths(args):
    _, rev = m.design()
    p = Paths(args.runtime.absolute(), args.version, (args.bin/"crebain-ncp-loop").resolve(strict=True),
              (args.bin/"crebain-ncp-simulation").resolve(strict=True), args.crebain.resolve(strict=True),
              args.engram.resolve(strict=True), args.sdk.resolve(strict=True))
    m.need(p.runtime.is_file() and all(os.access(a, os.X_OK) for a in (p.runtime, p.loop, p.body)),
           "missing programs")
    m.need(m.digest(p.loop) == rev["host_sha256"] and m.digest(p.body) == rev["body_sha256"],
           "different compiled programs")
    return p


def run(cmd, p, root, name, limit):
    with (root/f"{name}.json").open("xb") as out, (root/f"{name}.log").open("xb") as err:
        proc = subprocess.Popen(cmd, start_new_session=True, env=p.env(root/"home"), cwd=root,
                                stdin=subprocess.DEVNULL, stdout=out, stderr=err)
        try:
            code = proc.wait(timeout=limit)
        except BaseException:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            proc.wait()
            raise
    m.save(root/f"{name}-exit.json", code)
    m.need(code == 0, f"{name} exited with {code} at {root}")
    return m.decode((root/f"{name}.json").read_bytes())


def config(p, root, spec, x, v):
    schedule = []
    if spec["condition"] == "drop":
        schedule = [dict(step=t, drone_id="alpha", sensor_offset_m=[0.]*3, sensor_available=False,
                         actuator_available=True) for t in sorted(m.MISSES)]
    drone = dict(id="alpha", initial_position_m=[float(x), 0., 10.],
                 initial_velocity_mps=[float(v), 0., 0.], sensor_variance_m2=[0.01]*3, target_m=[0., 0., 10.])
    command = [str(p.runtime), "-IB", str(m.HERE/"controller.py"), str(root)]
    return dict(body_command=[str(p.body)], steps=spec["steps"], tick_ms=20,
                worlds=[dict(drones=[drone], schedule=schedule)],
                controllers=[dict(command=command, parameters=spec, world=0, drone_ids=["alpha"])])


def episode(p, root, method, fit, condition, x, v, *, diagnostic=False):
    goal, _ = m.design()
    root = root.resolve()
    root.mkdir(parents=True, exist_ok=False)
    (root/"home").mkdir()
    steps = 1 if diagnostic else goal["steps"]
    if diagnostic:
        m.need((x, v, condition, method, fit) == (0.25, 0., "clean", "teacher", None), "diagnostic")
    else:
        group = "fit" if fit is None else "test"
        m.need(x in goal[group+"_positions_m"] and v in goal[group+"_speeds_mps"], "initial state")
        m.need(fit is not None or (condition == "clean" and method == "teacher"), "fit policies")
    m.need(condition in m.CONDITIONS and method in m.POLICIES, "episode policy")
    if fit is not None:
        m.save(root/"frozen.json", fit)
    spec = dict(version=p.version, revision=m.REVISION, contract=m.ENGINES[p.version][1],
                method=method, fit=m.digest(root/"frozen.json") if fit is not None else None,
                condition=condition, steps=steps)
    m.save(root/"spec.json", spec)
    m.save(root/"config.json", config(p, root, spec, x, v))
    start = time.monotonic()
    summary = run([p.loop, "run", root/"config.json", root/"run"], p, root, "summary", 180)
    m.need(time.monotonic()-start <= 180 and summary["steps"] == steps, "duration")
    check = run([p.loop, "verify", root/"run"], p, root, "verified", 180)
    m.need(m.pack(check) == m.pack(dict(controllers=1, worlds=1, steps=steps, proposals=steps)),
           "CREBAIN replay")
    closed, terminal = [m.decode((root/f"{name}.json").read_bytes()) for name in ("closed", "terminal")]
    m.need(closed == dict(session=terminal["neural_session"], reason="closed", steps=steps)
           and terminal["steps"] == steps and terminal["returncode"] == 0, "controller or neural exit")


def main():
    parser = argparse.ArgumentParser(description="One diagnostic step outside both grids.")
    options(parser)
    parser.add_argument("out", type=Path)
    opt = parser.parse_args()
    p = paths(opt)
    episode(p, opt.out, "teacher", None, "clean", .25, 0., diagnostic=True)
    print(p.version, "diagnostic complete")


if __name__ == "__main__":
    main()
