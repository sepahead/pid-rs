"""Read the pinned NIfTI-1 floats directly. Reconstruct labels by testing cuts.

This second calculation uses the same files, NumPy and mask definition.
It checks the ranks and frequencies. The geometry check is in maps.py.
"""
from pathlib import Path
from hashlib import sha256
import gzip
import json
import math
import struct
import sys
import numpy as np

HERE = Path(__file__).resolve().parent


def need(test, why):
    if not test:
        raise ValueError(why)


def read(path, size, expected):
    compressed = path.read_bytes()
    need(len(compressed) == size and sha256(compressed).hexdigest() == expected, "map hash")
    data = gzip.decompress(compressed)
    need(data[344:348] == b"n+1\x00" and struct.unpack_from("<i", data)[0] == 348, "NIfTI-1")
    dim = struct.unpack_from("<8h", data, 40)
    shape = dim[1:4]
    need(dim[0] == 3 and min(shape) > 0 and math.prod(shape) <= 64_000_000, "dimensions")
    need(struct.unpack_from("<hh", data, 70) == (16, 32), "float type")
    start, slope, intercept = struct.unpack_from("<fff", data, 108)
    need((start, slope, intercept) == (352, 1, 0), "identity scale")
    need(len(data) == 352 + 4 * math.prod(shape), "byte size")
    return np.frombuffer(data, dtype="<f4", offset=352).reshape(shape, order="F")


def cut(v, k):
    n = len(v)
    need(0 < n <= 8_000_000 and np.isfinite(v).all(), "support")
    labels = np.zeros(n, dtype=np.uint8)
    ordered = np.sort(v)
    boundary = 0
    for j in range(1, k):
        value = ordered[(n * j) // k]
        start = int(ordered.searchsorted(value, side="left"))
        stop = int(ordered.searchsorted(value, side="right"))
        diff = (start + stop) * k - 2 * n * j
        labels += v > value if diff < 0 else v >= value
        if diff == 0:
            boundary += stop - start
    edges = np.flatnonzero(ordered[1:] != ordered[:-1]) + 1
    sizes = np.diff(np.concatenate(([0], edges, [n])))
    qc = {"distinct": len(sizes), "boundary": boundary, "largest_tie": int(sizes.max()),
          "tied": int(n - np.count_nonzero(sizes == 1))}
    return labels, qc


def masks(v):
    ok = np.isfinite(v)
    return ~ok, (v < 0) & ok, v == 0, (v > 0) & ok


def verify(x, y, item):
    need(x.shape == y.shape and list(x.shape) == item["geometry"]["size"], "shape")
    xm, ym = masks(x), masks(y)
    states = [[int(np.count_nonzero(a & b)) for b in ym] for a in xm]
    need(states == item["states"], "value classes")
    number = 0
    for key in ("primary", "nonzero"):
        if key == "nonzero" and states[2][3] == 0:
            need(item[key] == "same", "extra mask")
            continue
        keep = ym[3] & ~xm[0]
        if key == "nonzero":
            keep &= ~xm[2]
        group = item[key]
        bits = np.packbits(keep, axis=None)
        need(sha256(bits).hexdigest() == group["mask"], "retained positions")
        need(int(keep.sum()) == group["n"], "mask size")
        a, b = x[keep], y[keep]
        need(set(group["bands"]) == {"2", "4", "8"}, "band roster")
        for k in (2, 4, 8):
            row = group["bands"][str(k)]
            u, c = cut(a, k)
            v, t = cut(b, k)
            need((c, t) == (row["contrast"], row["time"]), "ties")
            table = np.zeros((k, k), dtype=np.int64)
            np.add.at(table, (u, v), 1)
            need(table.tolist() == row["table"], "exact paired counts")
            number += 1
    return number


def main():
    directory = Path(sys.argv[1])
    raw = (HERE / "maps.json").read_bytes()
    need(sha256(raw).hexdigest() ==
         "70424afb5ae7dd4bef37694c95352edb5880474d43423e8823966cda7a1c1203", "inputs")
    files = json.loads(raw)
    retained = Path(sys.argv[2]).read_bytes()
    need(sha256(retained).hexdigest() ==
         "9318f8283b867b7537739f50f74e268790df2c4e874199e281ebfa78487fd189", "release tables")
    cases = json.loads(retained)
    need(len(cases) == 25 and len(files) == 50, "roster")
    done = 0
    for visit in sorted(cases):
        names = [entry for entry in files if entry[0].startswith(visit + "/")]
        t, u = sorted(names, key=lambda a: a[0].lower())
        need("_uni_" in u[0] and "_t1_" in t[0].lower(), "source identity")
        x, y = [read(directory / p, n, h) for p, n, h in (u, t)]
        done += verify(x, y, cases[visit])
    need(done == 150, "all 150 tables")
    print("Direct float and cut comparison", len(cases), "pairs", done, "tables")


if __name__ == "__main__":
    main()
