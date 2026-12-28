"""Read the three NCP sessions together. No policy implementation is imported here."""
from __future__ import annotations

from contextlib import closing
from dataclasses import dataclass
import hashlib
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import direct
import host
import model as m

PYTHON = "ncp-python/2.0.0rc8"
RUST = "ncp-rust/2.0.0-rc.8"
NAMES = ["low_p", "low_n", "low_brake", "low_drive", "high_p", "high_n", "high_brake", "high_drive"]
GAPS = ((40,50), (110,120), (180,190))
ZERO = [0., 0., 0.]
IDS = ["alpha"]
TARGET = [0., 0., 10.]
EPS = 1e-10


def same(x, y, field):
    m.need(m.pack(x) == m.pack(y), field)


def close(x, y, field):
    m.need(m.finite(x) and m.finite(y) and abs(x-y) <= EPS, field)


def point(x, height=0.):
    return [float(x), 0., float(height)]


def read(path):
    m.need(path.is_file() and not path.is_symlink(), f"missing {path.name}")
    return m.decode(path.read_bytes())


def identity(data):
    return hashlib.sha256((m.pack(data)+"\n").encode("ascii")).hexdigest()


def roster(p):
    sys.path[0:0] = [str(p.sdk/"python"), str(p.engram/"packages/ncp2-nest/src")]
    import ncp
    import engram_ncp2_nest as net
    m.need(Path(ncp.__file__).resolve() == p.sdk/"python/ncp/__init__.py"
           and Path(net.__file__).resolve() == p.engram/"packages/ncp2-nest/src/engram_ncp2_nest/__init__.py"
           and ncp.IMPLEMENTATION == PYTHON, "SDK sources")
    result = {"engram.nest": net.contract(contract_version=m.ENGINES[p.version][1]).identity}
    for app in ("crebain.body", "crebain.controller"):
        path = p.crebain/"src-tauri/crates/ncp-simulation/contracts"/(app+".v1.json")
        result[app] = ncp.Contract.from_bytes(path.read_bytes()).identity
    return ncp, result


@dataclass
class Session:
    name: str
    contract: str
    entries: list
    sha: str

    def pair(self, k):
        a,b = self.entries[k]
        return a.message["body"], b.message["body"]


def session(ncp, path, contracts, app, steps):
    m.need(path.is_file() and not path.is_symlink(), f"missing {path.name}")
    sha = m.digest(path)
    neural = app == "engram.nest"
    contract = contracts[app]
    ops = ["open","prepare"]+["step"]*steps+([] if app == "crebain.controller" else ["finish"])+["close"]
    report = ncp.verify_transcript(path)
    m.need(report.ok and report.version == 2 and report.chain_ok is True and report.closed
           and report.records == len(ops)*2 and len(report.sessions) == 1 and not report.streams,
           f"bad recording {app}")
    (sid, info), = report.sessions.items()
    m.need(info.session == sid and info.role == "client" and info.requests == len(ops)
           and info.complete and info.declined == info.repeats == info.rejected == 0, "bad session")
    doc, it = ncp.transcript.iterate(path)
    pairs = []
    with closing(it):
        m.need(doc.header["chain"] == "sha256" and doc.header["implementation"] ==
               (PYTHON if neural else RUST), "recorder")
        prev = None
        for seq, op in enumerate(ops):
            cap = ncp.DEFAULT_BOUND if seq else ncp.HANDSHAKE_BOUND
            a,b = (ncp.decode(next(it).frame, cap) for _ in range(2))
            same(a.message, dict(ncp=2, session=sid, seq=seq, op=op, ack=prev,
                                 body=a.message["body"]), "operation and acknowledgement")
            same(b.message, dict(ncp=2, session=sid, seq=seq, request=a.identity, outcome="ok",
                                 code=None, body=b.message["body"]), "request and response")
            pairs.append((a,b))
            prev = b.identity
        m.need(next(it,None) is None and m.digest(path) == sha, "recording end or bytes")
    result = Session(sid, contract, pairs, sha)
    a,b = result.pair(0)
    opening = dict(application=app, contract=contract, bound=1048576)
    same(a, opening, "opening")
    m.need(ncp.messages.is_nonce(b["nonce"]), "opening nonce")
    same(b, dict(**opening, nonce=b["nonce"], features={},
                 implementation=RUST if app == "crebain.body" else PYTHON), "opening response")
    same(result.pair(-1), [{},{}], "close")
    return result


def launch_records(root, p, x, v, method, fit, condition, steps):
    py, contract = m.ENGINES[p.version]
    spec = dict(revision=m.REVISION, method=method, condition=condition, steps=steps,
                version=p.version, contract=contract, fit=identity(fit) if fit is not None else None)
    if fit is not None:
        same(read(root/"frozen.json"), fit, "frozen rule")
        m.need(m.digest(root/"frozen.json") == spec["fit"], "frozen bytes")
    else:
        m.need(method == "teacher" and not (root/"frozen.json").exists(), "unexpected fit")
    same(read(root/"spec.json"), spec, "program options")
    for name in ("summary","verified"):
        same(read(root/(name+"-exit.json")), 0, "external exit")
    same(read(root/"verified.json"), dict(controllers=1, worlds=1, steps=steps, proposals=steps),
         "verification report")
    schedule = [dict(step=k, drone_id="alpha", sensor_available=False, actuator_available=True,
                     sensor_offset_m=ZERO) for a,b in GAPS for k in range(a,b) if condition == "drop"]
    drone = dict(id="alpha", initial_position_m=point(x,10), initial_velocity_mps=point(v),
                 sensor_variance_m2=[0.01]*3, target_m=TARGET)
    cmd = [str(p.runtime), "-IB", str(m.HERE/"controller.py"), str(root)]
    same(read(root/"config.json"), dict(worlds=[dict(drones=[drone], schedule=schedule)], tick_ms=20,
         steps=steps, body_command=[str(p.body)], controllers=[dict(world=0, drone_ids=IDS,
         command=cmd, parameters=spec)]), "launch contents")
    return spec, schedule, py


def policy_drive(k, state, condition):
    # Derive the setting of each current independently from the recorded response.
    if condition != "clean" and any(a <= k < b for a,b in GAPS):
        return [0.]*8
    pos, vel = state[:2]
    base = [-pos, pos, -2*vel, 2*vel]
    return [max(0., min(2500., b+g*y)) for b,g in ((600.,180.),(1000.,350.)) for y in base]


def step_neural(neural, k, currents):
    begin = (k-1)*20000
    lower = max(begin-1000,0)
    upper = begin+19000
    a,b = neural.pair(k+1)
    same(a, dict(expected_start_us=begin, duration_us=20000,
                 currents=[dict(name=t, amplitude_pA=r) for t,r in zip(NAMES,currents,strict=True)]),
         "neural currents")
    counts = [row["count"] for row in b["readings"]]
    pending = b["pending_events"]
    m.need(len(counts) == 8 and all(type(y) is int and 0 <= y <= 10 for y in counts)
           and type(pending) is int and 0 <= pending <= 8, "neural counts")
    actual = [dict(name=t, size=1, count=y, rate_hz=y*1000000/(upper-lower))
              for t,y in zip(NAMES,counts,strict=True)]
    same(b, dict(executed_start_us=begin, executed_end_us=begin+20000, completed_start_us=lower,
                 completed_end_us=upper, status="complete", readings=actual, pending_events=pending),
         "recorded counts, rates or intervals")
    return counts, pending


def check_neural(root, p, neural, steps, py):
    plan = dict(populations=[dict(name=t,size=1) for t in NAMES], seed=42, resolution_us=100,
                step_us=20000, steps=steps, profile="iaf-psc-alpha-static-network-v1", projections=[])
    params = [dict(name=k,value=v,unit=u) for k,v,u in direct.PARAMS]
    same(neural.pair(1), [plan, dict(plan=plan, parameters=params, model="iaf_psc_alpha",
         native_version=p.version, min_delay_us=1000, biological_us=0, completed_us=0)], "network")
    end = steps*20000
    terminal = dict(steps=steps, executed_end_us=end, completed_end_us=end-1000, unread_tail_us=1000,
                    pending_events=neural.pair(-3)[1]["pending_events"])
    same(neural.pair(-2), [dict(expected_end_us=end), terminal], "neural finish")
    same(read(root/"terminal.json"), dict(neural_session=neural.name, returncode=0, terminal=terminal,
         steps=steps, runtime=py), "neural exit")
    same(read(root/"closed.json"), dict(session=neural.name, steps=steps, reason="closed"), "controller exit")


def check_measurement(k, data, condition):
    frame = data["frame"]
    missed = next((k-a+1 for a,b in GAPS if a <= k < b and condition == "drop"), 0)
    epoch = 1+sum(b <= k and condition == "drop" for a,b in GAPS)
    birth = k == 0 or (condition == "drop" and any(k == b for a,b in GAPS))
    keep = missed < 5
    same(frame["sensor_input_admitted"], [not missed], "sensor admission")
    same(frame["fused_estimate_available"], [keep], "track deletion")
    same(frame["fused_track_ids"], ["TRK-00001"], "track label")
    same(frame["fault_codes"], ["sensor-dropout" if missed else "none"], "fault code")
    same(frame["sensor_input_position_m"], frame["simulated_position_m"], "measurement offset")
    pos = frame["fused_position_m"]
    vel = frame["fused_velocity_mps"]
    if keep:
        m.need(m.finite(pos[0]) and m.finite(vel[0]), "filter values")
        same(pos, point(pos[0],10), "filter position")
        same(vel, point(vel[0]), "filter velocity")
    else:
        same([pos,vel], [ZERO,ZERO], "deleted estimate")
    observation = dict(tick_index=k, state_digest=frame["state_digest"], drone_ids=IDS,
                       estimate_available=[not missed], position_m=ZERO if missed else pos,
                       velocity_mps=ZERO if missed else vel)
    same(data["observation"], observation, "observed state")
    innovation = data["innovations"]
    evidence = innovation["entities"][0]["evidence"]
    same(innovation, dict(entities=[dict(entity_id="alpha",sensor_id="sim.alpha",evidence=evidence)],
         interval_start_ms=max(k-1,0)*20, interval_end_ms=k*20, profile="crebain.kalman-innovation.v1",
         run_id="crebain.ncp2-body", source_frame_id="crebain.simulation.enu.v1", tick_index=k),
         "innovation source")
    if missed or birth:
        reason = "sensor_unavailable" if missed else "no_accepted_update"
        same(evidence, dict(status="unavailable", reason=reason), "missing innovation")
        if birth:
            close(pos[0], frame["simulated_position_m"][0], "restart position")
            close(vel[0], frame["simulated_velocity_mps"][0], "restart velocity")
        mark = (-1 if keep else -2) if missed else 0
    else:
        m.need(evidence["status"] == "observed", "expected correction")
        sample = evidence["sample"]
        for key, value in dict(fusion_track_id=epoch, fusion_sequence=k+1, measurement_timestamp_ms=20*k,
                               modality="visual", degrees_of_freedom=3).items():
            same(sample[key], value, "update "+key)
        mark = epoch
    return [pos[0] if keep else None, vel[0] if keep else None, mark]


def frame_check(ncp, k, previous, data, condition, pos, vel, action):
    f = data["frame"]
    same(f["tick_index"], k, "body time")
    same(f["drone_ids"], IDS, "drone")
    for field in ("state_digest","run_digest","request_digest","receipt_digest","transcript_digest",
                  "prior_state_digest"):
        m.need(ncp.messages.is_identity(f[field]), "digest "+field)
    m.need(f["authority"] == "simulator-only" and f["terminal"] is False
           and f["run_id"] == "crebain.ncp2-body" and f["outcome"] == "succeeded"
           and f["reason"] == ("prepared" if not k else "stepped"), "frame outcome")
    if k:
        same(f["prior_state_digest"], previous["state_digest"], "previous state")
        same(f["run_digest"], previous["run_digest"], "same run")
    same(f["actuator_saturated"], [False], "actuator limit")
    same(f["actuator_intent_acceleration_mps2"], point(action), "intent")
    same(f["actuator_output_acceleration_mps2"], point(action), "applied acceleration")
    x = f["simulated_position_m"][0]
    v = f["simulated_velocity_mps"][0]
    same(f["simulated_position_m"], point(x,10), "other axes position")
    same(f["simulated_velocity_mps"], point(v), "other axes speed")
    close(x, pos, "position dynamics")
    close(v, vel, "speed dynamics")
    m.need(abs(v) <= 13+EPS, "speed limit")
    return check_measurement(k, data, condition), x, v


def inspect(root, p, api, x, v, method="teacher", fit=None, condition="clean", *, diagnostic=False,
            fresh=False):
    root = root.resolve(strict=True)
    steps = 1 if diagnostic else 300
    spec, schedule, py = launch_records(root, p, x, v, method, fit, condition, steps)
    ncp, contracts = api
    run = root/"run"
    ctrl = session(ncp, run/"controller-0.ncpt", contracts, "crebain.controller", steps)
    body = session(ncp, run/"world-0.ncpt", contracts, "crebain.body", steps)
    brain = session(ncp, root/"neural.ncpt", contracts, "engram.nest", steps)
    sessions = (body,ctrl,brain)
    m.need(len({s.name for s in sessions}) == 3, "repeated session")
    same(read(run/"manifest.json"), dict(body_contract=body.contract, controller_contract=ctrl.contract,
         controllers=[dict(drone_ids=IDS,transcript="controller-0.ncpt",world=0)], steps=steps,
         tick_ms=20, worlds=[dict(drone_ids=IDS,transcript="world-0.ncpt")]), "manifest")
    meta = dict(**spec, neural_session=brain.name, neural_contract=brain.contract)
    same(ctrl.pair(1), [dict(drone_ids=IDS,parameters=spec,targets_m=TARGET,tick_ms=20),
         dict(controller=meta,drone_ids=IDS)], "neural session binding")
    check_neural(root, p, brain, steps, py)
    prepare, data = body.pair(1)
    same(prepare, dict(drone_ids=IDS, initial_position_m=point(x,10), initial_velocity_mps=point(v),
         planned_steps=steps, schedule=schedule, sensor_variance_m2=[0.01]*3, tick_ms=20),
         "initial conditions")
    state, pos, speed = frame_check(ncp, 0, None, data, condition, x, v, 0.)
    current_log = []
    trajectory = [m.decode(line) for line in (run/"trajectory.jsonl").read_bytes().splitlines()]
    m.need(len(trajectory) == steps, "trajectory length")
    observations = []
    for k in range(1,steps+1):
        previous = data["frame"]
        prior = data["observation"].copy()
        prior["tick_index"] = k
        prior["source_state_digest"] = prior.pop("state_digest")
        a,b = ctrl.pair(k+1)
        same(a, prior, "observation delivered for next decision")
        current = policy_drive(k-1, state, condition)
        current_log.append(current)
        counts, pending = step_neural(brain, k, current)
        action = b["acceleration_mps2"][0]
        m.need(m.finite(action) and abs(action) <= 2, "action domain")
        same(b, dict(drone_ids=IDS, tick_index=k, source_state_digest=prior["source_state_digest"],
             acceleration_mps2=point(action)), "action identity")
        a,data = body.pair(k+1)
        same(a, dict(actuator_intent_acceleration_mps2=b["acceleration_mps2"],
             proposals=[dict(drone_ids=IDS, response=ctrl.entries[k+1][1].identity)], tick_index=k,
             source_state_digest=prior["source_state_digest"]), "proposal delivered")
        old, incoming = state, speed
        speed += action/50
        pos += (incoming+speed)/100
        state, actual, observed = frame_check(ncp, k, previous, data, condition, pos, speed, action)
        same(trajectory[k-1], dict(applied_acceleration_mps2=point(action), estimate_available=
             data["observation"]["estimate_available"], estimate_m=data["observation"]["position_m"],
             position_m=point(actual,10), tick_index=k, world=0), "logged trajectory")
        observations.append([*old, counts, pending, action, actual, observed])
    end, out = body.pair(-2)
    same(end, dict(completed_steps=steps), "body finish")
    f = out["finish"]
    same(out["completed_steps"], steps, "body steps")
    for key, value in dict(terminal=True, outcome="succeeded", cleaned_up=True, step_count=steps,
                           tick_index=steps, state_digest=data["frame"]["state_digest"],
                           run_digest=data["frame"]["run_digest"], authority="simulator-only",
                           reason="finished", drone_ids=IDS).items():
        same(f[key], value, "body close "+key)
    last = observations[-1][6]
    drone = dict(id="alpha", target_m=TARGET, initial_error_m=abs(float(x)), final_error_m=abs(last),
                 final_position_m=point(last,10))
    summary = read(root/"summary.json")
    same(read(run/"summary.json"), summary, "loop summaries")
    close(summary["worlds"][0]["drones"][0]["final_error_m"], abs(last), "terminal distance")
    drone["final_error_m"] = summary["worlds"][0]["drones"][0]["final_error_m"]
    same(summary, dict(steps=steps, tick_ms=20, controllers=[meta], exchanges=2*steps+7,
         worlds=[dict(drones=[drone],final_state_digest=f["state_digest"])]), "summary")
    drive = dict(version=p.version, currents=current_log)
    if fresh:
        m.save(root/"drive.json", drive)
        host.run([p.runtime,"-IB",m.HERE/"direct.py",root/"drive.json"], p, root, "direct",180)
    same(read(root/"drive.json"), drive, "replay inputs")
    same(read(root/"direct-exit.json"), 0, "direct exit")
    replay = read(root/"direct.json")
    same(replay["counts"], [r[3] for r in observations], "direct spike counts")
    same(replay["pending"], [r[4] for r in observations], "pending by step")
    same(replay["received"], sum(sum(r[3]) for r in observations)+observations[-1][4], "all arrivals")
    m.need(ncp.messages.is_identity(replay["events_sha256"]), "event digest")
    values = dict(x=x,v=v,method=method,condition=condition,rows=observations,final=state,
                  events_sha256=replay["events_sha256"])
    receipt = dict(sessions=[s.name for s in sessions], sha256=[s.sha for s in sessions],
                   requests=[len(s.entries) for s in sessions], result=identity(values))
    return values, receipt
