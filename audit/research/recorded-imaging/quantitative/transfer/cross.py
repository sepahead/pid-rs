"""Repeat the coordinate, label and error counts from raw little-endian arrays.

The two calculations share files, the plan, Python and NumPy. They share
the decoded qform values. Only the primary route uses interval rounding
on every coordinate. Here solve in floating point, then check every
nearly ambiguous coordinate with determinants over rational numbers.
"""
from fractions import Fraction as Q
import gzip
from hashlib import sha256
import itertools
import json
from pathlib import Path
import runpy
import struct
import sys
import numpy as np


HERE = Path(__file__).resolve().parent
cuts = runpy.run_path(str(HERE.parent / "cuts.py"))
need = cuts["need"]


def get(path, digest):
    raw = path.read_bytes()
    need(sha256(raw).hexdigest() == digest, "digest " + path.name)
    return json.loads(raw)


def decode(root, item, header):
    name, size, digest = item
    path = root / name
    data = cuts["read"](path, size, digest)
    with gzip.open(path) as f:
        h = f.read(352)
    need(header["name"] == name and header["digest"] == digest, "header identity")
    need(list(data.shape) == header["shape"], "dimensions")
    cols = np.array(struct.unpack_from("<12f", h, 280)).reshape(3, 4)
    s = np.vstack([cols, [0, 0, 0, 1]])
    need(np.array_equal(s, header["sform"][1]), "scanner transform")
    need(struct.unpack_from("<2h", h, 252) == (header["qform"][0], 1), "frame codes")
    return data, s, np.array(header["qform"][1])


def det(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def translate(src, a, b):
    # Check machine precision along each axis using both neighbours of a tie.
    x = np.linalg.solve(b, a)
    need(np.linalg.norm(b@x-a, np.inf) < 1e-10, "floating transform")
    y = (x[:3, :3] @ src) + (x[:3, 3:] + .5)
    z = np.floor(y).astype(np.int32)
    rows = np.array([[Q(v) for v in row] for row in a.tolist()[:3]], dtype=object)
    cols = np.array([[Q(v) for v in row] for row in b.tolist()[:3]], dtype=object).T
    denom = det(*cols[:3])
    need(denom != 0, "transform determinant")
    ties = 0
    for axis, i in zip(*np.nonzero(np.abs(y-np.rint(y)) < 1e-7), strict=True):
        h = list(cols[:3])
        h[axis] = rows @ [*src[:, i].tolist(), 1] - cols[3]
        val = det(*h)/denom + Q(1, 2)
        ties += int(val.denominator == 1)
        z[axis, i] = val // 1
    return z, ties


def values(image, r):
    # Use a flat offset with the first dimension varying fastest.
    a, b, c = image.shape
    x, y, z = r.astype(np.int64)
    inside = (x >= 0) & (x < a) & (y >= 0) & (y < b) & (z >= 0) & (z < c)
    flat = x + a*(y + b*z)
    v = np.zeros(len(x), dtype=image.dtype)
    v[inside] = image.ravel(order="F")[flat[inside]]
    types = cuts["masks"](v)
    tally = [int((~inside).sum())] + [int(np.sum(inside & t)) for t in types]
    ok = types[3] & inside
    return v, ok, tally, flat[ok]


def groups(ids, t, k):
    uniq, freq = np.unique(ids, return_counts=True)
    rep = uniq[freq > 1]
    result = dict(unique=len(uniq), repeated=len(rep), extra=len(ids)-len(uniq))
    good = np.isin(ids, rep)
    m = np.zeros((len(rep), k), dtype=np.int64)
    np.add.at(m, (rep.searchsorted(ids[good]), t[good]), 1)
    need(np.array_equal(freq[freq > 1], m.sum(axis=1)), "frequency by voxel")
    result["minimum_errors"] = int(m.sum()-m.max(axis=1).sum())
    result["conflicting"] = int(((m > 0).sum(axis=1) > 1).sum())
    return result


def four(v):
    """Count ties in the original sample, including values never fitted."""
    ordered, counts = np.unique(v, return_counts=True)
    cdf = np.r_[0, counts.cumsum()]
    # Each gap in the ordered values has its own output. A tie gets its midpoint.
    labels = np.minimum(3, (4*cdf)//len(v))
    at = (2*(cdf[1:]+cdf[:-1]))//len(v)

    def label(z):
        pos = np.searchsorted(ordered, z)
        out = labels[pos]
        tie = ordered[np.minimum(pos, len(ordered)-1)] == z
        out[tie] = at[pos[tie]]
        return out

    return label


def mask_digest(x):
    return sha256(np.packbits(x).tobytes()).hexdigest()


def check_visit(images, base, obs):
    (u, _, _), (t, a, ax), (z, b, bx) = images
    need(np.isfinite(u).all() and np.isfinite(t).all(), "full finite reference")
    kept = t > 0
    n = int(kept.sum())
    need(mask_digest(kept) == base["mask"] and obs["n"] == n == base["n"], "mask")
    src = np.vstack(np.nonzero(kept))
    main, ties = translate(src, a, b)
    alt, qties = translate(src, ax, bx)
    need([ties, qties] == [obs["scanner"]["half_ties"], obs["alternate"]["half_ties"]],
         "rounding ties")
    need(int(np.sum(np.any(main != alt, axis=0))) == obs["differing_indices"], "coordinate changes")
    original, ok, freq, ids = values(z, main)
    need(freq == obs["states"] and freq[4] == obs["m"] and mask_digest(ok) == obs["covered_mask"],
         "availability")
    xx = a[:3, :3] @ src[:, ok] + a[:3, 3:]
    yy = b[:3, :3] @ main[:, ok] + b[:3, 3:]
    distance = np.sqrt(np.max(np.sum((xx-yy)**2, axis=0)))
    need(abs(distance - float(obs["max_mm"])) < 5.1e-9, "maximum distance")
    del xx, yy
    for k in (8, 4, 2):
        uni, _ = cuts["cut"](u[kept], k)
        time, _ = cuts["cut"](t[kept], k)
        mpm, qc = cuts["cut"](original[ok], k)
        cells = np.zeros((k,k,k), dtype=np.int64)
        np.add.at(cells, (uni[ok], time[ok], mpm), 1)
        missing = np.zeros((k,k), dtype=np.int64)
        np.add.at(missing, (uni[~ok], time[~ok]), 1)
        need((cells.sum(axis=2)+missing).tolist() == base["bands"][str(k)]["table"],
             "existing labels")
        need(obs["bands"][str(k)] == dict(quality=qc, covered=cells.tolist(), missing=missing.tolist(),
             groups=groups(ids, time[ok], k)), "tensor")
        if k == 4:
            target = time
    rule = four(original[ok])
    common = np.ones(n, dtype=bool)
    errors = {}
    choices = {"scanner":main, "alternate":alt}
    for i, d in itertools.product(range(3), (-1, 1)):
        shifted = main.copy()
        shifted[i] += d
        choices[str(i)+f"{d:+}"] = shifted
    need(len(choices) == 8 and choices.keys() == obs["variants"].keys(), "all shifts")
    for key, r in choices.items():
        data, avail, freq, _ = values(z, r)
        rec = obs["variants"][key]
        need(rec["states"] == freq and mask_digest(avail) == rec["mask"], "shift coverage")
        misses = np.zeros(n, dtype=bool)
        misses[avail] = rule(data[avail]) != target[avail]
        need(int(misses.sum()) == rec["covered_errors"], "frozen rule")
        errors[key] = misses
        common &= avail
    need(int(common.sum()) == obs["common"] and mask_digest(common) == obs["common_mask"],
         "common positions")
    for key in choices:
        need(int(errors[key][common].sum()) == obs["variants"][key]["common_errors"],
             "common errors")


def check():
    ref, extra, source = map(Path, sys.argv[1:])
    x = HERE.parent
    meta = get(x/"headers.json", "a47cc272036c76ebf30732471f6fa06bd70a53b78f5c1d8fcb259aba189ed70b")
    ext = get(HERE/"headers.json", "93db7fe2a2e3c06e935c5075cf80964a57613dbd9190efb47018d8725407758f")
    cases = get(x/"tables.json", "9318f8283b867b7537739f50f74e268790df2c4e874199e281ebfa78487fd189")
    image_list = get(x/"maps.json", "70424afb5ae7dd4bef37694c95352edb5880474d43423e8823966cda7a1c1203")
    extra_list = get(HERE/"images.json", "52d7f45884160a10fcd391b0e720fa6354311d59db6efb1a1276bf9d583fe7c2")
    out = json.loads(source.read_text())
    need({key + "/mpm_T1.nii.gz" for key in out} == set(ext) and len(out) == len(extra_list) == 12,
         "full input register")
    for row in extra_list:
        key = row[0].rsplit("/", 1)[0]
        names = {r[0]:r for r in image_list if r[0].startswith(key + "/")}
        images = [decode(ref, names[h["name"]], h) for h in meta[key]]
        need("uni" in meta[key][0]["name"] and "t1" in meta[key][1]["name"].lower(), "map order")
        images.append(decode(extra, row, ext[row[0]]))
        check_visit(images, cases[key]["primary"], out[key])
        print(key, "checked", flush=True)
    print("12 visits, 36 count arrays and 96 coordinate choices agree")


if __name__ == "__main__":
    check()
