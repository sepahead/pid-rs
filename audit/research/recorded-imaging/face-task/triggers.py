"""Verify every event before any feature calculation for the face task."""

from collections import Counter
import csv
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys
import mne
import numpy as np

HERE = Path(__file__).resolve().parent
CODES = {
    prefix + suffix: base + j
    for j, prefix in enumerate(("Ini", "Imm", "Del"))
    for suffix, base in (("FF", 5), ("UF", 13), ("SF", 17))
}
WINDOWS = ((181, 269), (-110, 0), (-220, -132), (-330, -220))
OFFSETS = ((144, 232), (-147, -37), (-257, -169), (-367, -257))


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def path(root, sub, run, mode, suffix):
    person = f"sub-{sub:02d}"
    folder = "meg" if mode == "meg" else "func"
    name = f"{person}_ses-{mode}_task-facerecognition_run-{run:02d}_{suffix}"
    return root / person / f"ses-{mode}" / folder / name


def rows(table):
    with table.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def events(file, mode):
    stimuli = []
    buttons = Counter()
    for row in rows(file):
        name = row["trial_type"]
        if name in ("btnL", "btnR"):
            buttons[name] += 1
            if mode == "meg":
                need(
                    int(row["value"]) == {"btnL": 256, "btnR": 4096}[name],
                    "button code",
                )
            continue
        need(name in CODES, "unknown event")
        code = CODES[name]
        need(F(row["trigger" if mode == "mri" else "value"]) == code, "stimulus code")
        onset = F(row["onset"])
        if mode == "meg":
            point = int(row["sample"])
            need(abs(1100 * onset - point) <= F(1, 2), "onset precision")
        else:
            point = None
        image = row["stim_file"]
        need(image not in ("", "n/a") and image.endswith(".bmp"), "image identifier")
        stimuli.append((point, code, name, image, onset))
    need(
        len(stimuli) > 0 and all(x[-1] < y[-1] for x, y in zip(stimuli, stimuli[1:])),
        "stimulus order",
    )
    return stimuli, dict(buttons)


def channels(raw, file):
    def norm(s):
        return s.replace(" ", "")

    labels = {norm(x): i for i, x in enumerate(raw.ch_names)}
    need(len(labels) == len(raw.ch_names) and "STI101" in labels, "channel names")
    meta = rows(file)
    need(len(meta) == len({norm(x["name"]) for x in meta}), "channel duplicates")
    types = raw.get_channel_types()
    bad = set(map(norm, raw.info["bads"]))
    picks = []
    for kind, actual, unit, number in (
        ("EEG", "eeg", "V", 107),
        ("MEGMAG", "mag", "T", 112),
    ):
        selected = []
        for line in meta:
            if line["type"] != kind:
                continue
            channel = norm(line["name"])
            need(
                channel in labels
                and line["units"] == unit
                and float(line["sampling_frequency"]) == 1100,
                "table channels",
            )
            j = labels[channel]
            need(
                types[j] == actual and raw.info["chs"][j]["unit"] == number,
                "calibrated channel units",
            )
            need(
                line["status"] in ("good", "bad")
                and (channel in bad) == (line["status"] == "bad"),
                "bad channel metadata",
            )
            if line["status"] == "good":
                need(
                    channel not in ("EEG061", "EEG062", "EEG063", "EEG064"),
                    "auxiliary channel",
                )
                selected.append(j)
        need(
            len(selected) > 1
            and set(selected)
            == {
                j
                for j, t in enumerate(types)
                if t == actual and norm(raw.ch_names[j]) not in bad
            },
            "channel membership",
        )
        picks.append(selected)
    return picks, labels["STI101"]


def pulse_list(word):
    need(np.all((word & ~(255 + 256 + 4096)) == 0), "unrecognised high bits")
    byte = word & 255
    need(byte[0] == 0 and byte[-1] == 0, "clipped pulse")
    edges = np.flatnonzero(np.diff((byte > 0).astype(np.int8))) + 1
    need(len(edges) % 2 == 0, "pulse parity")
    trans, changes, lengths = [], [], []
    for low, high in zip(edges[::2], edges[1::2], strict=True):
        i, j = int(low), int(high)
        need(j - i >= 2, "short pulse")
        label = int(byte[(i + j) // 2])
        need(label in CODES.values(), "unknown pulse")
        for t in (i, j - 1):
            v = int(byte[t])
            if v != label:
                need(0 < v < label and (v & label) == v, "non-subset edge")
                changes.append([t, v, label, "leading" if t == i else "trailing"])
        u = i + int(byte[i] != label)
        v = j - int(byte[j - 1] != label)
        need(np.all(byte[u:v] == label), "interior change")
        need(825 <= v - u <= 1210, "duration")
        lengths.append(v - u)
        trans.append((u, label))
    gaps = [b[0] - a[0] for a, b in zip(trans, trans[1:])]
    need(all(g >= 2750 for g in gaps), "gap")
    # Second route. Find all runs of constant words after stripping button
    # bits. Every run of length two or more must appear in the pulse list.
    lowbyte = word % 256
    cuts = np.flatnonzero(np.diff(lowbyte, prepend=0, append=0))
    pairs = [
        (int(t), int(lowbyte[t]), int(d))
        for t, d in zip(cuts[:-1], np.diff(cuts), strict=True)
        if lowbyte[t] != 0
    ]
    need(
        [(t, c, d) for t, c, d in pairs if d > 1]
        == [(t, c, d) for (t, c), d in zip(trans, lengths, strict=True)],
        "runs",
    )
    need(
        [(t, c) for t, c, d in pairs if d == 1] == [(t, c) for t, c, _, _ in changes],
        "edges",
    )
    need(sum(lengths) + len(changes) == int(np.count_nonzero(byte)), "pulse coverage")
    return trans, changes, lengths, gaps


def align(raw_trigger, stimuli):
    need(raw_trigger.ndim == 1 and raw_trigger.size > 0, "trigger shape")
    need(
        np.all(np.isfinite(raw_trigger))
        and np.all(raw_trigger == np.trunc(raw_trigger))
        and raw_trigger.min() >= 0
        and raw_trigger.max() < 65536,
        "digital values",
    )
    word = raw_trigger.astype(np.int64)
    byte = word & 255
    transitions, changes, lengths, gaps = pulse_list(word)
    need(len(transitions) == len(stimuli) > 0, "stimulus count")
    need(transitions == [(i - 37, c) for i, c, *_ in stimuli], "stimulus alignment")
    overlaps = 0
    for (g, c), (s, _, *_) in zip(transitions, stimuli, strict=True):
        need(g + 269 <= len(byte) and g >= 331, "trigger bounds")
        need(
            [(g + a, g + b) for a, b in WINDOWS]
            == [(s + a, s + b) for a, b in OFFSETS],
            "sample bounds",
        )
        overlaps += int(word[g] != c)
    qc = {
        "onset_overlap": overlaps,
        "sample_overlap": int(np.count_nonzero((byte != 0) & (byte != word))),
        "edges": changes,
        "plateau": [min(lengths), max(lengths)],
        "spacing": [min(gaps), max(gaps)] if gaps else [],
    }
    return transitions, qc


def scan(root, person, run):
    def item(suffix):
        return path(root, person, run, "meg", suffix)

    raw = mne.io.read_raw_fif(item("meg.fif"), preload=False, verbose="ERROR")
    try:
        table, buttons = events(item("events.tsv"), "meg")
        header = json.loads(item("meg.json").read_bytes())
        need(raw.info["sfreq"] == header["SamplingFrequency"] == 1100, "rate")
        groups, trigger = channels(raw, item("channels.tsv"))
        trans, details = align(raw.get_data(picks=[trigger])[0], table)
        delays = [abs(event[-1] * 1100 - event[0]) for event in table]
        return {
            "first": int(raw.first_samp),
            "samples": int(raw.n_times),
            "good": [len(x) for x in groups],
            "events": len(table),
            "buttons": buttons,
            "max_error": str(max(delays)),
            **details,
            "labels": dict(Counter(x[2] for x in table)),
            "onsets": hashlib.sha256(str(trans).encode()).hexdigest(),
        }
    finally:
        raw.close()


def all_runs(root):
    records = {}
    for p in range(1, 6):
        for run in range(1, 7):
            try:
                records[f"{p}{run}"] = scan(root, p, run)
            except ValueError as ex:
                raise ValueError(f"{p} run {run}: {ex}") from ex
    need(len(records) == 30, "run count")
    return records


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("use a data directory")
    print(json.dumps(all_runs(Path(sys.argv[1])), indent=2, sort_keys=True))
