"""Reproduce the two pairs in the face task. This is a fixed exploratory cohort."""

import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import runpy
import statistics
import sys
import mne
import nibabel as nib
import numpy as np

HERE = Path(__file__).resolve().parent
T = runpy.run_path(str(HERE / "triggers.py"))
need, path, events, windows = [T[k] for k in ("need", "path", "events", "WINDOWS")]
# Exact denominator for the differences of means on the observed binary64 values.
FACTOR = 440 << 256


def verify_files(root):
    tool = runpy.run_path(str(HERE / "fetch.py"))
    items = tool["index"](json.loads((root / "tree.json").read_bytes()))
    manifest = tool["manifest"]()
    need(len(manifest) == len(items) == 300, "input count")
    for record, (name, oid) in zip(manifest, items.items(), strict=True):
        need(tool["read"](root, name, oid, False) == record, "identity " + name)


def square_rms(clip):
    # The two means have denominators 88 and 110. Use their least common
    # multiple before subtracting. A double is a finite dyadic rational.
    n = clip.shape[0]
    need(
        clip.shape == (n, 198) and n > 1 and clip.dtype == np.float64, "response shape"
    )
    scale = np.ldexp(clip, 256)
    need(
        np.all(np.isfinite(scale)) and np.array_equal(scale, np.trunc(scale)),
        "response precision",
    )
    diffs = [
        5 * sum(map(int, row[:88])) - 4 * sum(map(int, row[88:]))
        for row in scale.tolist()
    ]
    numerator = n * sum(x * x for x in diffs) - sum(diffs) ** 2
    exact = F(numerator, (n * FACTOR) ** 2)
    # A separate floating-point route, on the same calibrated samples.
    floating = float(
        np.std(clip[:, :88].mean(axis=1) - clip[:, 88:].mean(axis=1), ddof=0)
    )
    need(
        math.isclose(math.sqrt(exact), floating, rel_tol=1e-12, abs_tol=0.0),
        "RMS disagreement",
    )
    return exact, floating


def eeg(root, person, run, metadata):
    def item(suffix):
        return path(root, person, run, "meg", suffix)

    table, _ = events(item("events.tsv"), "meg")
    raw = mne.io.read_raw_fif(item("meg.fif"), preload=False, verbose="ERROR")
    try:
        groups, trigger = T["channels"](raw, item("channels.tsv"))
        indices, qc = T["align"](raw.get_data(picks=[trigger])[0], table)
        need(
            metadata["edges"] == qc["edges"]
            and metadata["onsets"] == hashlib.sha256(str(indices).encode()).hexdigest(),
            "alignment changed",
        )
        starts = {t + 1 for t, _, _, side in qc["edges"] if side == "leading"}
        cols = groups[0] + groups[1]
        readings = raw.get_data(picks=cols)
        need(
            readings.shape == (len(cols), raw.n_times) and np.isfinite(readings).all(),
            "calibrated data",
        )
        for (t, _), (event, _, name, image, _) in zip(indices, table, strict=True):

            def features(at):
                pairs = []
                for i in (0, 2):
                    spans = [
                        readings[:, at + a : at + b] for a, b in windows[i : i + 2]
                    ]
                    arr = np.concatenate(spans, axis=1)
                    split = len(groups[0])
                    pairs.append((square_rms(arr[:split]), square_rms(arr[split:])))
                return pairs

            need(event - 37 == t, "origin")
            scores = features(t)
            earlier = features(t - 1) if t in starts else scores
            yield run, name, image, scores, earlier
    finally:
        raw.close()


def volumes(time):
    # All arguments here are rational seconds. An exact tie uses the earlier start.
    s = time / 2
    t = math.floor(s)
    k = math.ceil(s + F(5, 2))
    positions = k, t, t - 1, t - 4
    nearest = min(range(t + 2, t + 5), key=lambda j: abs(time + 6 - 2 * j))
    need(k == nearest and 2 * t <= time < 2 * (t + 1), "time reference")
    return positions


def describe(image):
    hdr = image.header
    need(
        hdr.get_xyzt_units()[0] == "mm" and np.isfinite(image.affine).all(),
        "metric geometry",
    )
    return {
        "size": list(map(int, image.shape)),
        "spacing": list(map(float, hdr.get_zooms())),
        "orientation": "".join(nib.aff2axcodes(image.affine)),
        "type": image.get_data_dtype().str,
        "slope": float(image.dataobj.slope),
        "intercept": float(image.dataobj.inter),
        "units": list(hdr.get_xyzt_units()),
    }


def structural(root, person):
    name = f"sub-{person:02d}"
    prefix = root / name / "ses-mri" / "anat" / f"{name}_ses-mri_T1w"
    meta = json.loads(Path(str(prefix) + ".json").read_bytes())
    image = nib.load(str(prefix) + ".nii.gz")
    info = describe(image)
    need(
        len(image.shape) == 3
        and min(image.shape) > 1
        and meta["MagneticFieldStrength"] == 3,
        "structural image",
    )
    info["voxels"] = math.prod(image.shape)
    return image, info


def boxes(image):
    # These are header-oriented index boxes. No resampling or anatomical claim.
    native = image.dataobj.get_unscaled()
    need(
        native.dtype == np.dtype("<i2")
        and image.dataobj.slope == 1
        and image.dataobj.inter == 0,
        "intensity units",
    )
    aligned = nib.orientations.apply_orientation(
        native, nib.orientations.io_orientation(image.affine)
    )
    need(aligned.shape[:3] == (64, 64, 33), "image dimensions")

    def select(n, lo, hi):
        return np.array(
            [i for i in range(n) if lo * 2 * n <= (2 * i + 1) * 100 < hi * 2 * n],
            dtype=int,
        )

    h = select(64, 10, 35)
    k = select(33, 25, 75)
    result = []
    need(nib.aff2axcodes(image.affine) == ("L", "A", "S"), "alternative axis check")
    for left, right, i, j in ((20, 50, 32, 51), (50, 80, 13, 32)):
        g = select(64, left, right)
        count = len(g) * len(h) * len(k)
        need(count == 5168, "box size")
        slab = aligned[np.ix_(g, h, k)]
        # Recount by slicing the original leftward first dimension.
        original = native[i:j, 6:22, 8:25]
        need(np.array_equal(slab, original[::-1]), "box orientation")
        totals = slab.sum(axis=(0, 1, 2), dtype=np.int64)
        other = original.mean(axis=(0, 1, 2))
        need(np.array_equal(totals / count, other), "voxel average")
        result.append((totals, other))
    return result


def fmri(root, person, run, structural_scan):
    def item(suffix):
        return path(root, person, run, "mri", suffix)

    table, buttons = events(item("events.tsv"), "mri")
    side = json.loads(item("bold.json").read_bytes())
    image = nib.load(item("bold.nii.gz"))
    note = describe(image)
    n = image.shape[3]
    times = side["SliceTiming"]
    need(
        side["RepetitionTime"] == image.header.get_zooms()[3] == 2
        and image.header.get_xyzt_units()[1] == "sec"
        and side["NumberOfVolumesDiscardedByUser"] == 2,
        "fMRI time grid",
    )
    need(
        len(set(times)) == len(times) == image.shape[2]
        and min(times) >= 0
        and max(times) < 2,
        "slice timing",
    )
    note.update(
        {
            "timing": [min(times), max(times)],
            "events": len(table),
            "buttons": buttons,
            "same_shape": image.shape[:3] == structural_scan.shape,
            "same_affine": bool(np.array_equal(image.affine, structural_scan.affine)),
        }
    )
    readings = boxes(image)
    excluded = []
    used = []
    records = []
    before = Counter()
    after = Counter()
    for i, (_, _, name, imagefile, onset) in enumerate(table):
        indices = volumes(onset)
        if min(indices) < 0 or max(indices) >= n:
            excluded.append([name, str(onset), list(indices)])
            continue
        used.append(indices)
        before[table[i - 1][2][-2:] + "/" + name[-2:] if i else "start"] += 1
        after[
            name[-2:] + "/" + table[i + 1][2][-2:] if i + 1 < len(table) else "end"
        ] += 1

        def feature(series, t, s):
            totals, means = series
            exact = F(int(totals[t]) - int(totals[s]), 5168)
            alternate = float(means[t] - means[s])
            need(abs(float(exact) - alternate) < 1e-10, "intensity difference")
            return exact, alternate

        scores = [
            tuple(feature(v, indices[j], indices[j + 1]) for v in readings)
            for j in (0, 2)
        ]
        records.append((run, name, imagefile, scores, None))
    note.update(
        {
            "excluded": excluded,
            "eligible": len(used),
            "labels": dict(Counter(row[1] for row in records)),
            "distinct_by_role": [len(set(x)) for x in zip(*used, strict=True)],
            "distinct_overall": len({i for group in used for i in group}),
            "previous": dict(before),
            "next": dict(after),
        }
    )
    need(len(used) > 0 and len(used) + len(excluded) == len(table), "volume coverage")
    return records, note


def signed(v, a, b, root):
    if not root:
        q = 2 * v - a - b
    else:
        # Compare sqrt(v) to (sqrt(a)+sqrt(b))/2 without rounding.
        need(min(v, a, b) >= 0, "squared input")
        t = 4 * v - a - b
        q = t if t < 0 else t * t - 4 * a * b
    return (q > 0) - (q < 0)


def study(rows, mode, period, initial, leading=False):
    cut = 4 if mode == "e" else 6
    pos = 0 if period == "r" else 1
    selected = [x for x in rows if not initial or x[1].startswith("Ini")]
    run_ids = {row[0] for row in selected}
    need(run_ids == set(range(1, 7 if mode == "e" else 10)), "split roster")
    fields = [x[4 if leading else 3][pos] for x in selected]
    n = sum(x[0] <= cut for x in selected)
    need(0 < n < len(selected) and all(t[0] <= cut for t in selected[:n]), "split")
    images = [Counter(x[2] for x in part) for part in (selected[:n], selected[n:])]
    overlap = set(images[0]) & set(images[1])
    result = {
        "repeats": [sum(v.values()) - len(v) for v in images],
        "file_overlap": len(overlap),
        "shared_file_counts": [sum(v[i] for i in overlap) for v in images],
    }
    bits = []
    middle = []
    for side in range(2):
        exact = [x[side][0] for x in fields]
        floats = [x[side][1] for x in fields]
        vals = sorted(exact[:n])
        lo, hi = vals[(n - 1) // 2], vals[n // 2]
        signs = [signed(v, lo, hi, mode == "e") for v in exact]
        med = statistics.median(floats[:n])
        middle.append(med)
        for exact_sign, x in zip(signs, floats, strict=True):
            if exact_sign:
                need((x > med) - (x < med) == exact_sign, "floating comparison")
            else:
                need(
                    math.isclose(
                        x, med, abs_tol=1e-10 if mode == "f" else 0, rel_tol=1e-11
                    ),
                    "cutoff equality",
                )
        bits.append(signs)
    result["thresholds"] = middle
    encoded = []
    for i, (_, name, _, _, _) in enumerate(selected):
        encoded.append(
            (int(bits[0][i] > 0), int(bits[1][i] > 0), int(name[-2:] != "SF"))
        )
    for name, i, j in (("train", 0, n), ("test", n, len(selected))):
        events_here = encoded[i:j]
        freq = Counter(events_here)
        result[name] = [freq[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)]
        check = [0] * 8
        for a, b, y in events_here:
            check[4 * a + 2 * b + y] += 1
        need(check == result[name] and sum(check) == j - i, "table order")
        result[name + "_ties"] = [col[i:j].count(0) for col in bits]
        result[name + "_runs"] = dict(Counter(x[0] for x in selected[i:j]))
        result[name + "_rows"] = hashlib.sha256(
            bytes(b for r in events_here for b in r)
        ).hexdigest()
    return result, encoded


def extract(root):
    verify_files(root)
    triggers = T["all_runs"](root)
    need(
        json.dumps(triggers, sort_keys=True, indent=2) + "\n"
        == (HERE / "triggers.json").read_text(),
        "recorded trigger report",
    )
    tables = {}
    geometry = {}
    for person in range(1, 6):
        structural_scan, info = structural(root, person)
        geometry[str(person)] = {"structural": info}
        pairs = {"e": [], "f": []}
        for run in range(1, 7):
            pairs["e"].extend(eeg(root, person, run, triggers[f"{person}{run}"]))
        for run in range(1, 10):
            records, note = fmri(root, person, run, structural_scan)
            geometry[str(person)][str(run)] = note
            pairs["f"].extend(records)
        for m, rows in pairs.items():
            for window in "rp":
                for criterion in "ai":
                    key = f"{m}{person}{window}{criterion}"
                    main, bits = study(rows, m, window, criterion == "i")
                    if m == "e":
                        alt, other = study(rows, m, window, criterion == "i", True)
                        main["alternative"] = alt
                        main["changes"] = sum(
                            x != y for x, y in zip(bits, other, strict=True)
                        )
                    tables[key] = main
        print("completed", person, file=sys.stderr, flush=True)
    need(
        len(tables) == 40
        and len(geometry) == 5
        and all(len(g) == 10 for g in geometry.values()),
        "complete extraction",
    )
    return tables, geometry


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(exist_ok=False)
    products = extract(args.root)
    for name, obj in zip(("counts", "geometry"), products, strict=True):
        raw = (
            json.dumps(obj, indent=2, sort_keys=True, allow_nan=False).encode() + b"\n"
        )
        (args.output / (name + ".json")).write_bytes(raw)
        print(name, hashlib.sha256(raw).hexdigest())
