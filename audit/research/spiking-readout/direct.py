"""Replay applied currents with a single persistent recorder for all eight cells."""
from __future__ import annotations

from collections import Counter
import hashlib
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model as m

PARAMS = (
    ("C_m", 250., "pF"), ("tau_m", 10., "ms"), ("t_ref", 2., "ms"),
    ("E_L", -70., "mV"), ("V_th", -55., "mV"), ("V_reset", -70., "mV"),
    ("I_e", 0., "pA"), ("tau_syn_ex", 2., "ms"), ("tau_syn_in", 2., "ms"),
    ("V_m", -70., "mV"),
)


def replay(version, commands):
    import nest
    m.need(m.ENGINES[version][0] == sys.version.split()[0] and nest.__version__ == version,
           "direct versions")
    nest.verbosity = nest.VerbosityLevel.WARNING
    nest.ResetKernel()
    nest.SetKernelStatus(dict(resolution=0.1, rng_seed=42, local_num_threads=1))
    cells = nest.Create("iaf_psc_alpha", 8, params={k: v for k, v, _ in PARAMS})
    recorder = nest.Create("spike_recorder")
    nest.Connect(cells, recorder, syn_spec={"delay": 1.0, "weight": 1.0})
    m.need(nest.GetKernelStatus("biological_time") == 0 and nest.GetKernelStatus("resolution") == .1
           and nest.GetKernelStatus("local_num_threads") == 1 and nest.GetKernelStatus("rng_seed") == 42
           and len(cells.tolist()) == len(set(cells.tolist())) == 8, "direct kernel")
    index = {gid: i for i, gid in enumerate(cells.tolist())}
    n = len(commands)
    m.need(n in (1, 300), "duration")
    records = []
    for k, current in enumerate(commands, start=1):
        m.need(len(current) == 8 and all(m.finite(v) and 0 <= v <= 2500 for v in current), "direct drive")
        cells.set(I_e=current)
        m.need(list(cells.get("I_e")) == current, "current readback")
        nest.Simulate(20.)
        m.need(nest.GetKernelStatus("biological_time") == k*20
               and nest.GetKernelStatus("min_delay") == 1, "direct time")
        records.append(recorder.get("n_events"))
    data = recorder.get("events")
    m.need(records[-1] == len(data["times"]) == len(data["senders"]), "recorded events")
    # Times in tenths of a millisecond. k records arrivals up to the end of each run.
    # An event emitted at s first belongs to interval ceil((s+10)/200), indexed from 1.
    bins = Counter()
    seen = set()
    for sender, ms in zip(data["senders"], data["times"], strict=True):
        t = round(float(ms)*10)
        pair = index[int(sender)], t
        m.need(0 < t <= n*200 and abs(float(ms)-t/10) <= 1e-10
               and pair not in seen and int(sender) == sender, "sender or time")
        seen.add(pair)
        bins[(t+209)//200, pair[0]] += 1
    counts, pending = [], []
    total = 0
    for k, arrivals in enumerate(records, start=1):
        row = [bins[k,i] for i in range(8)]
        counts.append(row)
        total += sum(row)
        m.need(0 <= arrivals-total <= 8, "impossible pending count")
        pending.append(arrivals-total)
    m.need(total+sum(bins[n+1,i] for i in range(8)) == len(seen), "unassigned events")
    return dict(counts=counts, pending=pending, received=len(seen),
                events_sha256=hashlib.sha256(m.pack(sorted(seen)).encode("ascii")).hexdigest())


if __name__ == "__main__":
    cmd = m.decode(Path(sys.argv[1]).read_bytes())
    print(m.pack(replay(cmd["version"], cmd["currents"])))
