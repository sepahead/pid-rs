"""Independent recurrence and observation-window calculation. Python standard library only."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
import hashlib
import json
from math import factorial
from pathlib import Path
import random

HERE = Path(__file__).resolve().parent
OBS = "311e6cbcb83478faee1050baa56e8e155e71eb3472faa762d136836af02cb0ce"
SCALE = 10**12  # integer units per millivolt
COEFF = 10**16
LOW = 9900498337491680
HIGH = LOW + 1
PAD = 1000  # 10^-9 mV of allowed update error
PA = (0, 600, 800, 1100, 1500, 2000)


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def exact_bounds():
    # Alternating series at -1/100: all terms decrease from the first.
    sums = [sum(Fraction((-1)**j, 100**j * factorial(j)) for j in range(k+1))
            for k in (9, 10)]
    check(Fraction(LOW, COEFF) < sums[0] < sums[1] < Fraction(HIGH, COEFF), "decay enclosure")
    check(990 * COEFF <= LOW * 1000 and HIGH * 1000 <= 991 * COEFF, "coarse limits")
    check(PAD * 1000 <= SCALE and 2100 * 10 == 84 * 250, "unit conversion")
    upper = [0]
    for _ in range(20):
        upper.append((991 * upper[-1] + 999) // 1000 + 841)
    check(max(upper[:20]) == 14757 < 15000 <= upper[20], "free step envelope")
    return upper


def neuron(currents, include_unread=False):
    # Enclose the analytic trajectory by integer arithmetic with outward rounding.
    # The controller holds each current for 200 grid steps even when the spike
    # recorder has not yet returned the last ten steps.
    lo = hi = refractory = 0
    train = []
    min_distance = 15 * SCALE
    for k, current in enumerate(currents):
        check(type(current) is int and -100 <= current <= 2100, "effective current")
        eq = current * (SCALE // 25)
        for i in range(1, 201):
            if refractory:
                refractory -= 1
                continue
            a = LOW if lo >= eq else HIGH
            b = HIGH if hi >= eq else LOW
            lo = eq + (lo-eq) * a // COEFF - PAD
            hi = eq - ((eq-hi) * b // COEFF) + PAD
            threshold = 15 * SCALE
            check(lo <= hi and (hi < threshold or threshold <= lo), "uncertain threshold")
            min_distance = min(min_distance, abs(lo - threshold), abs(hi - threshold))
            if lo >= threshold:
                train.append(200*k + i)
                lo = hi = 0
                refractory = 20
    end = 200*len(currents) - (0 if include_unread else 10)
    return [t for t in train if t <= end], min_distance


def fixed_inputs():
    # A second construction visits the pairs via brake count then first drive count.
    values = [(0, 1200, 900, 600, 1100), (2000, 0, 0, 0, 0), (0, 2000, 0, 0, 2000),
              (2000, 0, 2000, 2000, 1200), (1200, 1600, 0, 900, 600)]
    for seed in range(20261228, 20261233):
        rng = random.Random(seed)
        values.append(tuple(100*rng.randrange(21) for _ in range(5)))
    cases = {f"{i:02}": (64, list(row)) for i, row in enumerate(values)}
    for z in range(6):
        for x in range(1 if z == 5 else 6):
            for y in range(6):
                cases[f"u{10*z+x:02}-v{y}"] = (1, [PA[x], PA[y], PA[z], 0, 0])
    check(len(cases) == 196, "design cardinality")
    return cases


def review_run(row, length, bias):
    check(set(row) == {"currents_pa", "feedback_pa", "spike_steps", "ticks"}, "columns")
    check(row["currents_pa"] == bias and all(type(i) is int for i in row["currents_pa"]), "bias")
    offsets = row["feedback_pa"]
    check(len(offsets) == length and offsets[0] == [0, 0] and all(
        len(v) == 2 and all(type(t) is int and abs(t) <= 100 for t in v) for v in offsets
    ), "feedback")
    check(len(row["ticks"]) == length and len(row["spike_steps"]) == 5, "missing row")
    counts = [[0]*5 for _ in range(length)]
    stats = Counter()
    gap = margin = 10**18
    for j, train in enumerate(row["spike_steps"]):
        check(all(type(t) is int and 1 <= t <= length*200 - 10 for t in train), "stamp range")
        values = [k - i for i, k in zip(train, train[1:])]
        check(not values or min(values) >= 40, "spacing")
        drive = [bias[j] + a[0 if j < 2 else 1] for a in offsets]
        reference, slack = neuron(drive)
        check(reference == train, "event train")
        if values:
            gap = min(gap, min(values))
        margin = min(margin, slack)
        for t in train:
            # Bin 0 consists of steps 1..190. Bin 1 consists of 191..390.
            ix = (t + 9) // 200
            counts[ix][j] += 1
            stats["completed_spikes"] += 1
            stats["at_right_edge"] += int((t+10) % 200 == 0)
            stats["from_previous_period"] += int((t-1)//200 != ix)
    for observed, (x, y, b0, b1, trim) in zip(row["ticks"], counts, strict=True):
        check(max(x, y, b0, b1, trim) <= 5, "count")
        z = b0+b1
        total = 0
        for delta in (-1000*z, -100*x, 1000*y):
            total = max(-5000, min(5000, total+delta))
        wrong = max(-5000, min(5000, -1000*z-100*x+1000*y))
        stats["final_clip_incorrect"] += int(wrong != total)
        expected = [x, y, z, min(50, x+10*z), y, y, 50+total//100]
        check(all(type(t) is int for t in observed) and observed == expected, "projection")
    return stats, gap, margin


def challenge(data):
    key = "3.10.0-u00-v5"
    for name, operation in [
        ("spacing", lambda r: r["spike_steps"][1].append(190)),
        ("stamp range", lambda r: r["spike_steps"][1].append(191)),
        ("event train", lambda r: r["spike_steps"][1].pop()),
        ("feedback", lambda r: r["feedback_pa"][0].__setitem__(0, 1)),
        ("projection", lambda r: r["ticks"][0].__setitem__(6, 99)),
        ("projection", lambda r: r["ticks"][0].__setitem__(2, False)),
        ("missing row", lambda r: r["ticks"].clear()),
    ]:
        row = json.loads(json.dumps(data[key]))
        operation(row)
        try:
            review_run(row, 1, [0, 2000, 0, 0, 0])
        except ValueError as e:
            check(str(e) == name, f"wrong rejection {e}")
        else:
            raise ValueError(f"missed {name}")


def summary(data):
    cases = fixed_inputs()
    result = {}
    check(len(data) == 392, "run total")
    for version in ("3.10.0", "3.11.0"):
        stats = {}
        for length in (1, 64):
            totals = Counter()
            gap = margin = 10**18
            points = []
            for suffix, (n, bias) in cases.items():
                if length != n:
                    continue
                row = data[version + "-" + suffix]
                counts, spacing, distance = review_run(row, n, bias)
                totals.update(counts)
                gap = min(gap, spacing)
                margin = min(margin, distance)
                if n == 1:
                    u, v = row["ticks"][0][3:5]
                    check(suffix == f"u{u:02}-v{v}", "unreached case")
                points.extend(row["ticks"])
            check(len(points) == (186 if length == 1 else 640), "coverage")
            stats[str(length)] = {
                **dict(totals), "min_gap_steps": gap, "min_threshold_distance_1e-12_mV": margin,
                "steps": len(points), "pairs": len({(r[3], r[4]) for r in points}),
                "commands": len({r[-1] for r in points}),
                "maximum_x_y_z": [max(r[k] for r in points) for k in range(3)],
                "commands_at_minimum": sum(r[-1] == 0 for r in points),
                "commands_at_maximum": sum(r[-1] == 100 for r in points),
            }
        result[version] = stats
    check(all(data["3.10.0-"+k] == data["3.11.0-"+k] for k in cases), "version agreement")
    return result


def examine():
    upper = exact_bounds()
    raw = (HERE / "observations.json").read_bytes()
    check(hashlib.sha256(raw).hexdigest() == OBS, "record digest")
    data = json.loads(raw)
    check(neuron([1900])[0][-1] == 190, "right endpoint")
    check(neuron([2100]*3)[0][:6] == [20, 60, 100, 140, 180, 220], "fast train")
    check([len(neuron([current])[0]) for current in PA] == list(range(6)), "witness counts")
    observed = summary(data)
    challenge(data)
    return {"upper_microvolts": upper, "first_steps": [neuron([i])[0] for i in PA],
            "runs_by_version_and_length": observed}


if __name__ == "__main__":
    print(json.dumps(examine(), sort_keys=True, indent=2))
