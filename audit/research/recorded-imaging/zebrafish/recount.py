"""Recount the ZAPBench windows. Read selected rows of the published array only."""

from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import math
import struct
import sys

HERE = Path(__file__).resolve().parent
SCALE = 64 << 149
ORDER = (0, 1, 2, 4, 5, 6, 7, 8)
TIMES = (0, 649, 2422, 3078, 3735, 5047, 5638, 6623, 7279, 7879)
TRAIN = (446, 1232, 451, 909, 406, 681, 451, 412)
CHECK = (56, 169, 57, 123, 50, 90, 57, 51)
# Independent copy of the exact half-open ranges, including eight history rows.
RANGES = (
    (1, 455, 519),
    (650, 1890, 2067),
    (2423, 2882, 2947),
    (3736, 4653, 4784),
    (5048, 5462, 5520),
    (5639, 6328, 6426),
    (6624, 7083, 7148),
    (7280, 7700, 7759),
)


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def file_check(directory):
    manifest = (HERE / "INPUTS.sha256").read_bytes()
    need(
        sha256(manifest).hexdigest()
        == "a125e24c460890e3d1880697b6dd486915b1664df57359f961ffa6c1e6047e47",
        "input inventory",
    )
    for line in manifest.decode().splitlines():
        key, name = line.split("  ")
        need(
            sha256((directory / name).read_bytes()).hexdigest() == key, "chunk " + name
        )
    z = json.loads((directory / "zarr.json").read_bytes())
    need(
        z["shape"] == [7879, 71721]
        and z["data_type"] == "float32"
        and z["chunk_grid"]["configuration"]["chunk_shape"] == [512, 512]
        and z["codecs"] == [{"name": "bytes", "configuration": {"endian": "little"}}],
        "layout",
    )


def ranges():
    for k, condition in enumerate(ORDER):
        left, right = TIMES[condition] + 1, TIMES[condition + 1] - 1
        length = right - left
        bound = right - length // 5
        cut = bound - length // 10
        need((left, cut, bound) == RANGES[k], "boundary")
        need((cut - left - 8, bound - cut - 8) == (TRAIN[k], CHECK[k]), "target counts")
        yield condition, left, cut, bound


def to_integer(bits):
    # For normals, multiply the 24-bit significand by 2**(exponent-1).
    # Subnormals are already in units of 2**(-149).
    power = (bits >> 23) & 255
    need(power != 255, "nonfinite")
    mantissa = bits & 0x7FFFFF
    value = mantissa if power == 0 else ((1 << 23) + mantissa) << (power - 1)
    return -value if bits >> 31 else value


def alternate(x):
    need(math.isfinite(x), "nonfinite")
    a, b = x.as_integer_ratio()
    need((1 << 149) % b == 0, "scale")
    return a * ((1 << 149) // b)


def traces(root, second):
    file_check(root)
    wanted = {t for _, a, _, b in ranges() for t in range(a, b)}
    need(len(wanted) == 4988 + 653 + 16 * 8, "selected time count")
    result = {}
    for chunk in range(16):
        data = (root / f"c/{chunk}/0").read_bytes()
        need(len(data) == 512 * 512 * 4, "chunk length")
        for index in range(512):
            time = chunk * 512 + index
            if time not in wanted:
                continue
            if second:
                row = struct.unpack_from("<512f", data, index * 2048)
                totals = [
                    sum(map(alternate, row[j : j + 64])) for j in range(0, 512, 64)
                ]
            else:
                totals = [
                    sum(
                        map(
                            to_integer,
                            struct.unpack_from("<64I", data, index * 2048 + j * 256),
                        )
                    )
                    for j in range(8)
                ]
            result[time] = totals
    need(result.keys() == wanted, "row coverage")
    return result


def twice_median(values):
    seq = sorted(values)
    need(bool(seq), "empty median")
    return seq[(len(seq) - 1) // 2] + seq[len(seq) // 2]


def windows(seq, start, stop, cutoff):
    result = []
    for t in range(start + 8, stop):
        x = sum(seq[i] for i in range(t - 4, t))
        y = sum(seq[i] for i in range(t - 8, t - 4))
        v = seq[t]
        prev = seq[t - 1]
        result.append(
            (
                t,
                int(x > 2 * cutoff),
                int(y > 2 * cutoff),
                int(2 * v > cutoff),
                int(2 * prev > cutoff),
                v,
                prev,
                x,
                y,
            )
        )
    return result


def counts(rows, first=1):
    values = [0] * 8
    for row in rows:
        values[row[first] * 4 + row[2] * 2 + row[3]] += 1
    return values


def mae(train, test):
    # Integer numerator in units of 1 / (4 SCALE).
    output = [0] * 5
    centre = twice_median(r[5] for r in train)
    medians = {}
    for i, labels in enumerate((2, 4)):
        for b in range(labels):
            vals = [r[5] for r in train if (r[1] if i == 0 else r[1] * 2 + r[2]) == b]
            medians[i, b] = twice_median(vals) if vals else centre
    for _, x, y, _, _, v, prev, recent, _ in test:
        for i, estimate in enumerate(
            (4 * prev, recent, 2 * centre, 2 * medians[0, x], 2 * medians[1, 2 * x + y])
        ):
            output[i] += abs(4 * v - estimate)
    return [str(Fraction(x, len(test) * 4 * SCALE)) for x in output]


def build(root):
    data = traces(root, False)
    out = {}
    for condition, start, cut, stop in ranges():
        for group in range(8):
            seq = {i: data[i][group] for i in range(start, stop)}
            c = twice_median(seq[i] for i in range(start, cut))
            train = windows(seq, start, cut, c)
            test = windows(seq, cut, stop, c)
            need(train[-1][0] < test[0][0] - 8, "history overlap")
            item = {"twice_cutoff_units": str(c), "mae": mae(train, test)}
            for name, rows in (("train", train), ("test", test)):
                item[name] = counts(rows)
                item[name + "_last"] = counts(rows, 4)
                item[name + "_ties"] = [
                    sum(row[j] == w for row in rows)
                    for j, w in ((7, 2 * c), (8, 2 * c))
                ]
                item[name + "_ties"] += [
                    sum(2 * row[j] == c for row in rows) for j in (5, 6)
                ]
                item[name + "_rows"] = sha256(
                    bytes(b for r in rows for b in r[1:5])
                ).hexdigest()
            out[f"z{condition}{group}"] = item
    need(
        len(out) == 64
        and sum(sum(x["train"]) for x in out.values()) == 39904
        and sum(sum(x["test"]) for x in out.values()) == 5224,
        "study size",
    )
    return out, data


def verify(directory, records, data):
    # Separate decoding, time ranges, medians, classification and error calculations.
    from statistics import median
    from collections import Counter

    raw = traces(directory, True)
    need(data == raw, "binary32 decoding")
    checks = 0
    for cond, (a, b, d) in zip(ORDER, RANGES, strict=True):
        for g in range(8):
            rec = records[f"z{cond}{g}"]
            seq = [Fraction(raw[i][g], SCALE) for i in range(a, d)]
            cut = median(seq[: b - a])
            need(cut * 2 * SCALE == int(rec["twice_cutoff_units"]), "cutoff")
            samples = {}
            for part, values in (("train", seq[: b - a]), ("test", seq[b - a :])):
                counts1, counts2 = Counter(), Counter()
                samples[part] = []
                flat = bytearray()
                ties = [0] * 4
                for j in range(len(values) - 8):
                    old = sum(values[j : j + 4]) / 4
                    new = sum(values[j + 4 : j + 8]) / 4
                    answer, prev = values[j + 8], values[j + 7]
                    v = new, old, answer, prev
                    bits = tuple(int(z > cut) for z in v)
                    ties = [c + (z == cut) for c, z in zip(ties, v, strict=True)]
                    flat.extend(bits)
                    counts1[bits[:3]] += 1
                    counts2[bits[3], bits[1], bits[2]] += 1
                    samples[part].append((bits[:2], new, prev, answer))
                need(
                    ties == rec[part + "_ties"]
                    and sha256(flat).hexdigest() == rec[part + "_rows"],
                    "ties or order",
                )
                for counter, suffix in ((counts1, ""), (counts2, "_last")):
                    table = [counter[tuple(map(int, f"{i:03b}"))] for i in range(8)]
                    need(table == rec[part + suffix], "alternate counts")
            train, test = samples["train"], samples["test"]
            errors = [Fraction(0)] * 5
            forecasts = {}
            for width in range(3):
                for code, *_ in test:
                    key = code[:width]
                    if key not in forecasts:
                        hits = [v for k, _, _, v in train if k[:width] == key]
                        forecasts[key] = median(hits) if hits else forecasts[()]
            for key, new, prev, truth in test:
                predictions = [
                    prev,
                    new,
                    forecasts[()],
                    forecasts[key[:1]],
                    forecasts[key],
                ]
                errors = [
                    s + abs(p - truth) for p, s in zip(predictions, errors, strict=True)
                ]
            need([str(x / len(test)) for x in errors] == rec["mae"], "absolute errors")
            checks += 1
    need(len(records) == checks == 64, "group roster")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("use two input directories (these can be the same copy)")
    results, trace = build(Path(sys.argv[1]))
    verify(Path(sys.argv[2]), results, trace)
    print(json.dumps(results, sort_keys=True, indent=2))
