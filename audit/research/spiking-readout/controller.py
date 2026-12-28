"""One controller, with the neural session inside it. Only for the offline experiment."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import os
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model as m


def packages(crebain, engram):
    controller = crebain / "integrations/ncp2-nest-controller"
    engine = engram / "packages/ncp2-nest/src"
    sys.path[0:0] = [str(controller), str(engine)]
    import nest_controller as ref
    import engram_ncp2_nest as net
    m.need(Path(ref.__file__).resolve() == controller/"nest_controller.py" and
           Path(net.__file__).resolve() == engine/"engram_ncp2_nest/__init__.py", "controller modules")
    return ref, net


def inputs(body, mask):
    # A missing wire observation is different from deliberately masking a present one.
    if mask or not body["estimate_available"][0]:
        return None, None
    return body["position_m"][0], body["velocity_mps"][0]


class Loop:
    def __init__(self, source, engine, root, spec, learned):
        self.ref = source
        self.net = engine
        self.folder = root
        self.spec = spec
        self.rule = m.ControllerRule(spec["method"], learned)
        self.limit = spec["steps"]
        self.prepared = None
        self.last = 0
        self.context = None
        self.session = None
        self.finished = False
        self.failed = False
        self.start = None

    def validate(self, request):
        body = request.body
        if request.op == "prepare":
            if self.prepared is not None or not isinstance(body, dict) or body != {
                "drone_ids": ["alpha"], "targets_m": [0., 0., 10.], "tick_ms": 20,
                "parameters": self.spec,
            } or m.pack(body["parameters"]) != m.pack(self.spec):
                raise self.ref.ncp.Declined("incorrect study preparation")
        elif request.op == "step" and self.prepared and self.last < self.limit:
            self.ref.check_step(self.prepared, self.last, body)
        else:
            raise self.ref.ncp.Declined("unexpected operation or step")

    def launch(self, body):
        self.prepared = body
        engine = self.net
        plan = engine.Plan(tuple(engine.Population(name) for name in m.ROSTER),
                           resolution_us=100, step_us=20000, steps=self.limit, seed=42)
        self.start = time.monotonic()
        context = engine.neural_session(plan, contract_version=self.spec["contract"],
                                        transcript=self.folder/"neural.ncpt", timeout_s=120)
        self.session = context.__enter__()
        self.context = context
        actual = self.session.prepared
        m.need(actual == engine.Prepared(plan, native_version=self.spec["version"]),
               "neural parameters")
        return {"controller": {**self.spec, "neural_session": self.session.session_id,
                               "neural_contract": self.session.contract_identity},
                "drone_ids": body["drone_ids"]}

    def finalize(self):
        # Before the FINAL action reply. Never rely on a shutdown callback for acceptance.
        terminal = self.session.finish()
        end = self.limit*20000
        m.need(terminal.steps == self.limit and terminal.executed_end_us == end
               and terminal.completed_end_us == end-1000 and terminal.unread_tail_us == 1000,
               "incomplete terminal")
        ctx, self.context = self.context, None
        ctx.__exit__(None, None, None)
        m.need(self.session.returncode == 0 and time.monotonic()-self.start <= 120, "neural exit")
        m.save(self.folder/"terminal.json",
               {"neural_session": self.session.session_id, "returncode": self.session.returncode,
                "terminal": asdict(terminal), "steps": self.rule.steps, "runtime": sys.version.split()[0]})
        self.finished = True

    def command(self, body):
        t = body["tick_index"]
        suppressed = self.spec["condition"] == "mask" and (t-1) in m.MISSES
        x, v = inputs(body, suppressed)
        currents = tuple(self.net.Current(k, a) for k, a in
                         zip(m.ROSTER, m.currents(x, v), strict=True))
        result = self.session.step(currents)
        end = t*20000
        m.need((result.executed_start_us, result.executed_end_us, result.completed_start_us,
                result.completed_end_us, result.status) ==
               (end-20000, end, max(0, end-21000), end-1000, "complete"), "neural interval")
        action = self.rule.choose(x, v, tuple(item.count for item in result.readings))
        if t == self.limit:
            self.finalize()
        self.last = t
        return {"drone_ids": body["drone_ids"], "tick_index": t,
                "source_state_digest": body["source_state_digest"],
                "acceleration_mps2": [action, 0., 0.]}

    def execute(self, request):
        self.validate(request)
        try:
            if request.op == "prepare":
                return self.launch(request.body)
            return self.command(request.body)
        except BaseException:
            self.failed = True
            raise

    def abort(self):
        # A partial neural session cannot make the controller successful.
        if self.context is not None:
            self.failed = True
            ctx, self.context = self.context, None
            self.session.retired = True
            error = RuntimeError("interrupted controller")
            ctx.__exit__(type(error), error, None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    opt = parser.parse_args()
    root = opt.folder.resolve(strict=True)
    spec = m.decode((root/"spec.json").read_bytes())
    m.design()
    version = spec["version"]
    m.need(m.ENGINES[version] == (sys.version.split()[0], spec["contract"]) and
           spec["condition"] in m.CONDITIONS and spec["method"] in m.POLICIES and
           spec["steps"] in (1, 300) and spec["revision"] == m.REVISION, "selection")
    fit = {}
    if spec["fit"] is not None:
        fit_path = root/"frozen.json"
        m.need(m.digest(fit_path) == spec["fit"], "fit digest")
        fit = m.decode(fit_path.read_bytes())
        m.need(fit["version"] == version, "fit runtime")
    else:
        m.need(spec["method"] == "teacher", "fit required")
    ref, net = packages(*(Path(os.environ[name]).resolve(strict=True)
                          for name in ("STUDY_CREBAIN", "STUDY_ENGRAM")))
    application = Loop(ref, net, root, spec, fit)
    ncp = ref.ncp
    owner = ncp.Owner(ncp.Contract.from_bytes(ref.CONTRACT.read_bytes()), application)
    try:
        reason = ncp.serve_stdio(owner)
    finally:
        application.abort()
    m.need(reason == "closed" and application.finished and not application.failed and
           application.last == application.limit, "controller did not finish")
    m.save(root/"closed.json", {"session": application.session.session_id,
                                "reason": reason, "steps": application.last})


if __name__ == "__main__":
    main()
