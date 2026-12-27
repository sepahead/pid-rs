"""Coordinates and band counts for the listed input files.

Use the environment locked in ../../face-task. No registration is fitted.
The NIfTI transforms specify a coordinate lookup, not anatomical identity.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import itertools
import json
from pathlib import Path
import runpy

import nibabel as nib
import numpy as np


HERE = Path(__file__).resolve().parent
REF = runpy.run_path(str(HERE.parent / "maps.py"))
need = REF["need"]
PLAN = "29ac734f0bfdf924fb6fd8c0f5f1ba136fc72d7f14888c1214dfac809e8446f6"
HEAD = "93db7fe2a2e3c06e935c5075cf80964a57613dbd9190efb47018d8725407758f"
INPUT = "52d7f45884160a10fcd391b0e720fa6354311d59db6efb1a1276bf9d583fe7c2"
BASE = "9318f8283b867b7537739f50f74e268790df2c4e874199e281ebfa78487fd189"
BANDS = (2, 4, 8)
TWEAKS = {"scanner": (0, 0, 0), "alternate": (0, 0, 0)}
for axis in range(3):
    for sign in (-1, 1):
        TWEAKS[f"{axis}{sign:+d}"] = tuple(sign * int(i == axis) for i in range(3))


def read(path, pin):
    raw = path.read_bytes()
    need(sha256(raw).hexdigest() == pin, "pinned " + path.name)
    return raw


def roster():
    read(HERE / "plan1.md", PLAN)
    rows = json.loads(read(HERE / "images.json", INPUT))
    extra = {Path(row[0]).parent.as_posix(): row for row in rows}
    pairs = REF["pinned"]()
    need(len(extra) == len(rows) == 12 and extra.keys() < pairs.keys(), "linked visits")
    for visit, (name, size, _) in extra.items():
        need(name == visit + "/mpm_T1.nii.gz" and 0 < size < 80_000_000, "file name or length")
    return pairs, extra


def verify_geometry(image, rec):
    need(tuple(image.shape) == (336, 384, 256) == tuple(rec["shape"]), "sampling grid")
    need(list(image.header.get_xyzt_units()) == rec["units"] and rec["units"][0] == "mm", "mm")
    spacing = list(map(float, image.header.get_zooms()))
    need(spacing == rec["spacing"] and min(spacing) > 0, "spacing")
    corners = np.array(list(itertools.product(*[(0, s-1) for s in image.shape])), dtype=float)
    points = []
    for field, expected in (("sform", 1), ("qform", 2)):
        a, code = getattr(image, "get_" + field)(coded=True)
        need(code == rec[field][0] == expected, "coordinate code")
        need(np.array_equal(a, rec[field][1]) and np.isfinite(a).all(), "coordinate map")
        need(nib.aff2axcodes(a) == tuple(rec["axis"]) == ("P", "S", "R")
             and np.linalg.det(a[:3, :3]) < 0, "grid orientation")
        points.append(nib.affines.apply_affine(a, corners))
    delta = np.linalg.norm(points[0] - points[1], axis=1).max()
    need(delta <= .01, "sampling grid corners")
    return format(delta, ".10f")


def conversion(f, g):
    """Solve G H = F over the rationals. Coefficients are represented floats."""
    a = [list(map(Q, list(gi)+list(fi))) for gi, fi in zip(g.tolist(), f.tolist(), strict=True)]
    need(len(a) == 4 and all(len(row) == 8 for row in a), "matrix dimensions")
    for i in range(4):
        pivot = next((j for j in range(i, 4) if a[j][i]), None)
        need(pivot is not None, "singular")
        a[i], a[pivot] = a[pivot], a[i]
        a[i] = [v / a[i][i] for v in a[i]]
        for j in range(4):
            if j != i:
                a[j] = [v - a[j][i]*w for v, w in zip(a[j], a[i], strict=True)]
    need(a[3][4:] == [0, 0, 0, 1], "projective transform")
    return [row[4:] for row in a[:3]]


def indices(source, transform):
    """Round toward the next integer at ties. Enclose products on integer input."""
    n = len(source)
    need(source.shape == (n, 3) and np.issubdtype(source.dtype, np.integer)
         and 0 < n <= 8_000_000 and source.min() >= 0 and source.max() < 1024, "reference indices")
    scale = 10**12
    floor = [[v.numerator*scale//v.denominator for v in row] for row in transform]
    need(len(floor) == 3 and all(len(row) == 4 and
         1024*sum(map(abs, row)) + scale + 4096 < 2**63 for row in floor), "product overflow")
    a = np.array(floor, dtype=np.int64)
    dest = np.empty((n, 3), dtype=np.int32)
    resolved = ties = 0
    for start in range(0, n, 250_000):
        src = source[start:start+250_000].astype(np.int64)
        lo = src @ a[:, :3].T + (a[:, 3] + scale//2)
        hi = lo + src.sum(axis=1, keepdims=True) + 1
        b = lo // scale
        for i, j in zip(*np.nonzero((b != hi // scale) | (lo == b * scale)), strict=True):
            z = sum(x*y for x, y in zip(transform[j], [*src[i].tolist(), 1], strict=True)) + Q(1, 2)
            resolved += 1
            ties += int(z.denominator == 1)
            b[i, j] = z.numerator // z.denominator
        need(np.max(np.abs(b)) < 2**30, "stored index overflow")
        dest[start:start+len(b)] = b
    return dest, {"resolved": resolved, "half_ties": ties}


def samples(field, coordinates):
    """State 0 = outside, 1 = nonfinite, 2 = negative, 3 = zero, 4 = positive."""
    inside = ((coordinates >= 0) & (coordinates < field.shape)).all(axis=1)
    values = np.zeros(len(inside), dtype=field.dtype)
    values[inside] = field[tuple(coordinates[inside].T)]
    states = np.zeros(len(values), dtype=np.int8)
    states[inside] = 1 + REF["classes"](values[inside])
    return states == 4, values, np.bincount(states, minlength=5).tolist()


def max_distance(source, dest, mask, f, g):
    largest = 0.0
    for i in range(0, len(source), 250_000):
        s = slice(i, i+250_000)
        a = nib.affines.apply_affine(f, source[s][mask[s]])
        b = nib.affines.apply_affine(g, dest[s][mask[s]])
        if len(a):
            largest = max(largest, float(np.linalg.norm(a-b, axis=1).max()))
    return format(largest, ".8f")


def thresholds(values, k):
    """For the j-th boundary use the last of the first ceil(m*j/k) points."""
    ordered = np.sort(values)
    m = len(ordered)
    need(m > 0 and k in BANDS and np.isfinite(ordered).all(), "thresholds")
    cuts = []
    for j in range(1, k):
        a = ordered[(m*j-1)//k]
        count = int(ordered.searchsorted(a, "left") + ordered.searchsorted(a, "right"))
        cuts.append((a, k*count >= 2*m*j))
    return cuts


def assign(values, cuts):
    labels = np.zeros(len(values), dtype=np.int16)
    for x, inclusive in cuts:
        labels += values >= x if inclusive else values > x
    return labels


def pack(vals):
    return sha256(np.packbits(vals, bitorder="big").tobytes()).hexdigest()


def group_counts(ids, target, k):
    """Only groups with repeated indices can add errors."""
    keys, first, sizes = np.unique(ids, return_index=True, return_counts=True)
    order = np.argsort(ids, kind="stable")
    need(np.array_equal(ids[first], keys), "unique index order")
    starts = np.cumsum(sizes) - sizes
    tied = sizes > 1
    totals = np.zeros((int(tied.sum()), k), dtype=np.int64)
    for j in range(k):
        totals[:, j] = np.add.reduceat((target[order] == j).astype(np.int64), starts)[tied]
    conflicts = (totals.sum(axis=1)-totals.max(axis=1)) if len(totals) else np.array([], dtype=int)
    return dict(unique=len(keys), repeated=len(totals), extra=len(ids)-len(keys),
                conflicting=int((conflicts > 0).sum()), minimum_errors=int(conflicts.sum()))


def combine(table, u, t, p, k, valid, ids):
    need(np.array_equal(np.bincount(k*u+t, minlength=k*k).reshape(k, k), table),
         "original counts")
    v = (u*k+t).astype(np.int64)
    tensor = np.bincount(v[valid]*k + p, minlength=k**3).reshape((k, k, k))
    missing = np.bincount(v[~valid], minlength=k*k).reshape(k, k)
    need(np.array_equal(tensor.sum(axis=2)+missing, table), "excluded rows")
    groups = group_counts(ids, t[valid], k)
    return dict(covered=tensor.tolist(), missing=missing.tolist(), groups=groups)


def observe(uni, time, mpm, ref):
    f, g = time.get_sform(), mpm.get_sform()
    first, second = [np.asanyarray(im.dataobj) for im in (uni, time)]
    keep = (second > 0) & np.isfinite(second) & np.isfinite(first)
    source = np.argwhere(keep)
    n = len(source)
    need(n == ref["n"] and pack(keep) == ref["mask"], "primary mask")
    x, y = first[keep], second[keep]
    del keep, first, second
    dest, main = indices(source, conversion(f, g))
    other, alt = indices(source, conversion(time.get_qform(), mpm.get_qform()))
    changed = int((dest != other).any(axis=1).sum())
    field = np.asanyarray(mpm.dataobj)
    valid, values, states = samples(field, dest)
    m = int(valid.sum())
    need(0 < m <= n and m == states[4] and sum(states) == n, "coverage")
    ids = np.ravel_multi_index(tuple(dest[valid].T), field.shape)
    out = dict(n=n, m=m, states=states, max_mm=max_distance(source, dest, valid, f, g),
               scanner=main, alternate=alt, differing_indices=changed, covered_mask=pack(valid))
    bands = {}
    cuts = thresholds(values[valid], 4)
    for k in BANDS:
        u, ux = REF["ranks"](x, k)
        t, ty = REF["ranks"](y, k)
        row = ref["bands"][str(k)]
        need(ux == row["contrast"] and ty == row["time"], "reference ranks")
        p, quality = REF["ranks"](values[valid], k)
        bands[str(k)] = dict(quality=quality, **combine(row["table"], u, t, p, k, valid, ids))
        if k == 4:
            need(np.array_equal(assign(values[valid], cuts), p), "primary cutoffs")
            target = t
    common = valid.copy()
    variants = {}
    errors = {}
    for key, delta in TWEAKS.items():
        new = other if key == "alternate" else dest + np.array(delta, dtype=np.int32)
        good, reading, status = samples(field, new)
        common &= good
        err = good & (assign(reading, cuts) != target)
        errors[key] = err
        variants[key] = dict(states=status, covered_errors=int(err.sum()), mask=pack(good))
    need(common.any() and len(variants) == 8, "common coverage")
    for key in TWEAKS:
        variants[key]["common_errors"] = int((common & errors[key]).sum())
    return dict(**out, bands=bands, common=int(common.sum()), common_mask=pack(common), variants=variants)


def collect(directory, extra):
    pairs, roster2 = roster()
    headers = json.loads(read(HERE / "headers.json", HEAD))
    need({row[0] for row in roster2.values()} == set(headers), "header register")
    cases = json.loads(read(HERE.parent / "tables.json", BASE))
    results = {}
    for key, row in sorted(roster2.items()):
        a, b = [REF["image"](directory, pairs[key][v]) for v in ("uni", "t1")]
        c = REF["image"](extra, row)
        need(REF["geometry"](a, b) == cases[key]["geometry"], "reference transforms")
        rec = headers[row[0]]
        need(rec["name"] == row[0] and rec["digest"] == row[2] and rec["dtype"] == "<f4"
             and rec["scale"] == 1 and rec["offset"] == 0, "source identity")
        delta = verify_geometry(c, rec)
        results[key] = dict(delta_mm=delta, **observe(a, b, c, cases[key]["primary"]))
        print(key, results[key]["n"], results[key]["m"], flush=True)
    need(len(results) == 12 and sum(len(r["bands"]) for r in results.values()) == 36,
         "complete analysis")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("additional", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = collect(args.reference, args.additional)
    with args.output.open("x") as f:
        json.dump(result, f, indent=2, sort_keys=True, allow_nan=False)
        f.write("\n")


if __name__ == "__main__":
    main()
