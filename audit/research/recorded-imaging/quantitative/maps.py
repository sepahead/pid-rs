"""Rebuild paired label counts from the selected 7 T brain maps.

Use the environment in ../face-task/lock1.txt. Read files in place. The
raw images, masks and voxel labels never form part of the output.
"""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import argparse
import itertools
import json
import math
import re
import sys
import zipfile

import nibabel as nib
import numpy as np


HERE = Path(__file__).resolve().parent
PIN = "70424afb5ae7dd4bef37694c95352edb5880474d43423e8823966cda7a1c1203"
TOC = "e043a298b4c379b616a356b62539fdcbd208e5d4b9e09455aeb20109775aa555"
TOTAL = 19_141_339_200
MISSING = {f"{site}/subject{p}" for site in ("LEI_20190115", "WIE_20190404") for p in (1, 2)}
MAX_VOXELS = 8_000_000


def need(test, message):
    if not test:
        raise ValueError(message)


def pinned():
    raw = (HERE / "maps.json").read_bytes()
    need(sha256(raw).hexdigest() == PIN, "source register")
    rows = json.loads(raw)
    need(len(rows) == len({row[0] for row in rows}) == 50, "member count")
    pairs = defaultdict(dict)
    for name, size, digest in rows:
        path = Path(name)
        visit = path.parent.as_posix()
        need(re.fullmatch(r"[A-Z]{2,3}_[0-9]{8}/subject[12]", visit), "visit")
        match = re.fullmatch(r"mp2rage_(uni|t1)_gdc_brain\.nii\.gz", path.name.lower())
        need(match and 0 < size < 9_000_000, "file specification")
        pairs[visit][match[1]] = name, size, digest
    need(len(pairs) == 25 and all(set(v) == {"uni", "t1"} for v in pairs.values()), "pair count")
    return pairs


def unpack(archive, directory):
    """Check the central directory and only the 50 selected members."""
    pairs = pinned()
    with archive.open("rb") as f:
        need(f.seek(0, 2) == TOTAL, "archive length")
        f.seek(-1_048_576, 2)
        need(sha256(f.read()).hexdigest() == TOC, "archive directory")
        with zipfile.ZipFile(f) as z:
            names = z.namelist()
            need(len(names) == len(set(names)) == 619, "archive roster")
            visits = {n[:-1] for n in names if re.fullmatch(r"[^/]+/subject[12]/", n)}
            need(visits == pairs.keys() | MISSING, "missing visits")
            directory.mkdir(parents=True, exist_ok=False)
            for pair in pairs.values():
                for name, size, digest in pair.values():
                    info = z.getinfo(name)
                    need(info.file_size == size, "member size")
                    data = z.read(info)
                    need(sha256(data).hexdigest() == digest, "member hash")
                    target = directory / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with target.open("xb") as out:
                        out.write(data)


def image(directory, record):
    name, size, digest = record
    path = directory / name
    need(path.stat().st_size == size and sha256(path.read_bytes()).hexdigest() == digest,
         "input bytes " + name)
    obj = nib.load(path)
    need(len(obj.shape) == 3 and min(obj.shape) > 1 and math.prod(obj.shape) <= 64_000_000,
         "map shape")
    need(obj.get_data_dtype().str == "<f4" and obj.dataobj.slope == 1
         and obj.dataobj.inter == 0, "data type and scaling")
    return obj


def geometry(first, second):
    """Check all four active transforms, including both within-file comparisons."""
    shape = first.shape
    need(shape == second.shape, "paired dimensions")
    corners = np.array(list(itertools.product(*[(0, n - 1) for n in shape])), dtype=float)
    points = []
    axis = nib.aff2axcodes(first.affine)
    for obj in (first, second):
        need(obj.header.get_xyzt_units()[0] == "mm", "distance unit")
        need(tuple(obj.header.get_zooms()) == (0.75,) * 3, "voxel sizes")
        for transform, code in (obj.get_sform(coded=True), obj.get_qform(coded=True)):
            need(code == 1 and transform is not None, "scanner coordinates")
            need(np.isfinite(transform).all() and np.linalg.matrix_rank(transform[:3, :3]) == 3,
                 "singular geometry")
            need(nib.aff2axcodes(transform) == axis, "transform orientation")
            points.append(nib.affines.apply_affine(transform, corners))
    delta = max(float(np.max(np.linalg.norm(a - b, axis=1)))
                for a, b in itertools.combinations(points, 2))
    need(delta <= 0.01, "corner displacement")
    return {"size": list(map(int, shape)), "axis": "".join(axis),
            "max_corner_mm": format(delta, ".9f")}


def ranks(values, k):
    n = len(values)
    need(values.ndim == 1 and 0 < n <= MAX_VOXELS and np.isfinite(values).all(), "rank data")
    need(k in (2, 4, 8), "number of labels")
    _, restore, counts = np.unique(values, return_inverse=True, return_counts=True)
    mid = 2 * np.cumsum(counts, dtype=np.int64) - counts
    band, rest = np.divmod(k * mid, 2 * n)
    result = band[restore]
    need(len(result) == n and result.min() >= 0 and result.max() < k, "rank labels")
    qc = {"distinct": len(counts), "boundary": int(counts[rest == 0].sum()),
          "tied": int(counts[counts > 1].sum()), "largest_tie": int(max(counts))}
    return result, qc


def histogram(x, y, k):
    need(x.shape == y.shape and x.ndim == 1, "paired vectors")
    u, a = ranks(x, k)
    v, b = ranks(y, k)
    counts = np.bincount(k * u + v, minlength=k * k).reshape(k, k)
    need(counts.sum() == len(u), "total")
    return {"contrast": a, "time": b, "table": counts.tolist()}


def classes(x):
    # First index is nonfinite, then negative, zero and positive.
    ids = np.zeros(x.size, dtype=np.int8)
    finite = np.isfinite(x)
    ids[finite & (x < 0)] = 1
    ids[finite & (x == 0)] = 2
    ids[finite & (x > 0)] = 3
    return ids


def measured(x, y):
    need(x.ndim == y.ndim == 1 and len(x) == len(y), "paired values")
    c, t = classes(x), classes(y)
    states = np.bincount(4 * c + t, minlength=16).reshape(4, 4)
    output = {"states": states.tolist()}
    for key, keep in (("primary", (c > 0) & (t == 3)),
                      ("nonzero", (c > 0) & (c != 2) & (t == 3))):
        n = int(keep.sum())
        need(0 < n <= MAX_VOXELS, "retained voxel count")
        digest = sha256(np.packbits(keep, bitorder="big").tobytes()).hexdigest()
        if key == "nonzero" and digest == output["primary"]["mask"]:
            need(states[2, 3] == 0, "mask equality")
            output[key] = "same"
            continue
        a, b = x[keep], y[keep]
        output[key] = {"n": n, "mask": digest,
                       "bands": {str(k): histogram(a, b, k) for k in (2, 4, 8)}}
    return output


def collect(directory):
    cases = {}
    for key, records in pinned().items():
        first, second = (image(directory, records[v]) for v in ("uni", "t1"))
        header = geometry(first, second)
        observed = measured(*(np.asanyarray(obj.dataobj).ravel(order="C")
                              for obj in (first, second)))
        cases[key] = {"geometry": header, **observed}
    need(len(cases) == 25, "all map pairs")
    return cases


def controls():
    def reject(expected, fn, *args):
        try:
            fn(*args)
        except ValueError as exc:
            if str(exc) != expected:
                raise
            return
        raise RuntimeError("accepted " + expected)

    simple = np.arange(5)
    need(histogram(simple, simple[::-1], 4)["table"] == [
        [0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 1, 0], [1, 0, 0, 0]
    ], "odd reversed")
    need(ranks(simple, 4)[1]["boundary"] == 1, "middle tied with boundary")
    need(ranks(np.ones(6), 4)[0].tolist() == [2] * 6, "constant")
    x = np.array([np.nan, -2, 0, 1, np.inf, 2, 3, 5])
    y = np.array([1, 1, 1, np.inf, 2, -1, 0, 1])
    small = measured(x, y)
    need(small["primary"]["n"] == 3 and small["nonzero"]["n"] == 2, "mask test")
    need(measured(np.ones(8), np.ones(8))["nonzero"] == "same", "equal masks")
    reject("rank data", ranks, np.array([np.nan]), 4)
    reject("number of labels", ranks, simple, 3)
    reject("paired vectors", histogram, simple, simple[1:], 2)
    reject("paired values", measured, x, x[:-1])
    reject("retained voxel count", measured, simple, -simple)
    reject("retained voxel count", measured, np.zeros(3), np.ones(3))
    print("Five rank and support controls, six expected rejections", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--archive", type=Path, help="first unpack only the selected inputs")
    parser.add_argument("--output", type=Path, help="write new counts in a new file")
    args = parser.parse_args()
    print(sys.version.split()[0], np.__version__, nib.__version__, flush=True)
    controls()
    if args.archive:
        unpack(args.archive, args.directory)
    raw = (json.dumps(collect(args.directory), sort_keys=True, indent=2, allow_nan=False)
           + "\n").encode()
    if args.output:
        with args.output.open("xb") as f:
            f.write(raw)
    else:
        need(raw == (HERE / "tables.json").read_bytes(), "retained tables")
    print("25 map pairs", sha256(raw).hexdigest())


if __name__ == "__main__":
    main()
