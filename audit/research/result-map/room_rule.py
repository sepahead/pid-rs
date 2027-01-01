"""Reconstruct the room forecasts from all recorded rows, including ties.

The earlier calculation bounds the logarithm of a product. This calculation
bounds each loss by a different series and then adds the bounds. All error
bounds concern rounding on these records. There is no random sampling here.
"""

from collections import Counter
import csv
from datetime import datetime
from decimal import Decimal
from functools import lru_cache
from hashlib import sha256
import io
from itertools import product
import json
from pathlib import Path
import sys
import zipfile


SOURCE = Path(__file__).resolve().parents[1] / "recorded-light-and-motion"
ARCHIVE = "a0db79ee96ea297c22458ac77a28fba20d41246e75d24b2655ca3ab624cc08fd"
CSV = "c090ee5c94b61762bfec9d22767864490b51030f98cca030f02822468db25d9c"
RECORD = "452bd766540d8bec7647b8961634b449ece6d35ccec61892c79df3700f7b679e"
SCALE = 2**96
GRID = 10**12
NAMES = ("none", "light", "light_motion")
DAYS = (
    "2017/12/22",
    "2017/12/23",
    "2017/12/24",
    "2017/12/25",
    "2017/12/26",
    "2018/01/10",
    "2018/01/11",
)


def require(ok, what):
    if ok is not True:
        raise ValueError(what)


def unique(pairs):
    x = dict(pairs)
    require(len(x) == len(pairs), "duplicate key")
    return x


def canonical(obj):
    return json.dumps(obj, sort_keys=True, allow_nan=False, separators=(",", ":"))


def fixed(path, h):
    data = (SOURCE / path).read_bytes()
    require(sha256(data).hexdigest() == h, "input identity")
    return data


def measurements():
    raw = fixed("data/uci864-original.zip", ARCHIVE)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        require(z.namelist() == ["Occupancy_Estimation.csv"], "file list")
        data = z.read(z.namelist()[0])
    require(sha256(data).hexdigest() == CSV, "donor")
    lines = csv.reader(io.StringIO(data.decode("utf-8"), newline=""), strict=True)
    titles = next(lines)
    require(len(titles) == len(set(titles)) == 19, "headings")
    cols = ("Date", "Time", "S1_Light", "S6_PIR", "S7_PIR", "Room_Occupancy_Count")
    indices = [titles.index(k) for k in cols]
    rows = []
    for line in lines:
        require(len(line) == 19, "columns")
        day, time, lum, a, b, t = (line[i] for i in indices)
        stamp = datetime.fromisoformat(day.replace("/", "-") + "T" + time)
        light = Decimal(lum)
        require(light.is_finite() and light >= 0, "illuminance")
        require(a in ("0", "1") and b in ("0", "1") and t in ("0", "1", "2", "3"), "classes")
        rows.append((stamp, day, (int(light > 0), int(a), int(b)), int(t)))
    return rows


def split(rows):
    by_day = Counter(d for _, d, _, _ in rows)
    require(list(by_day) == list(DAYS) and len(rows) == 10129, "periods")
    require(all(x[0] < y[0] for x, y in zip(rows, rows[1:])), "time order")
    fit, later = [], []
    for _, day, key, t in rows:
        (fit if day in DAYS[:2] else later).append((key, t))
    require((len(fit), len(later)) == (4241, 5888), "sizes")
    return by_day, fit, later


@lru_cache(maxsize=256)
def reduced(top, bottom):
    """Integer bounds at scale SCALE for ln(top/bottom) on [1,2]."""
    require(0 < bottom <= top <= 2 * bottom, "reduced domain")
    if top == bottom:
        return 0, 0
    # ln(top/bottom) = sum y^k/k for y=1-bottom/top, 0<=y<=1/2.
    # After 64 terms the positive tail is at most 2^-64/65.
    a, b = top - bottom, top
    lo = 0
    for k in range(1, 65):
        lo += (SCALE * a**k) // (k * b**k)
    return lo, lo + 64 + (SCALE + 65 * 2**64 - 1) // (65 * 2**64)


def loss(total, observed):
    require(type(total) is int and type(observed) is int and total >= observed > 0, "probability")
    count = 0
    while total >= 2 * observed:
        count += 1
        observed *= 2
    return tuple(
        count * q + s for q, s in zip(reduced(2, 1), reduced(total, observed), strict=True)
    )


def interval(pair, n):
    lo, hi = pair
    require(0 < n and lo <= hi, "interval")
    k = (lo * GRID) // (SCALE * n)
    require(k * SCALE * n < lo * GRID <= hi * GRID < (k + 1) * SCALE * n, "unresolved endpoints")
    return [k, k + 1]


def model(train, later, groups, twice_added):
    require(twice_added in (1, 2) and type(twice_added) is int, "smoothing")
    # Use the empty prefix, a single bit or all three bits in source order.
    keys = list(product((0, 1), repeat=groups))

    def table(data):
        counts = Counter((k[:groups], t) for k, t in data)
        return [[counts[p, y] for y in range(4)] for p in keys]

    learn = table(train)
    test = table(later)
    out = {"train_counts": learn, "later_counts": test}
    pred = {}
    acc = [0, 0]
    held_out = {}
    weights = {}
    for key, row in zip(keys, learn, strict=True):
        # Doubling removes the half. The first maximum is the lowest class.
        weights[key] = [2 * k + twice_added for k in row]
        pred[key] = weights[key].index(max(weights[key]))
        if sum(row) == 0:
            held_out[key] = 0
    correct = 0
    for x, y in later:
        key = x[:groups]
        if key in held_out:
            held_out[key] += 1
        correct += int(pred[key] == y)
        w = weights[key]
        for j, z in enumerate(loss(sum(w), w[y])):
            acc[j] += z
    out.update(
        guesses=list(pred.values()),
        correct=correct,
        empty_train_groups=len(held_out),
        later_rows_in_empty_train_groups=sum(held_out.values()),
        mean_log_loss=interval(acc, len(later)),
    )
    return out, acc


def derive(rows, twice_added=1):
    dates, fit, later = split(rows)
    estimates, spans = {}, {}
    for name, length in zip(NAMES, (0, 1, 3), strict=True):
        estimates[name], spans[name] = model(fit, later, length, twice_added)
    l0, l1 = spans["light"]
    m0, m1 = spans["light_motion"]
    change = estimates["light_motion"]["correct"] - estimates["light"]["correct"]
    return dict(
        forecasts=estimates,
        denominator=GRID,
        train=len(fit),
        test=len(later),
        fit_dates=list(DAYS[:2]),
        dates=dict(dates),
        source_csv=CSV,
        change_light_motion_minus_light={
            "correct": change,
            "mean_log_loss": interval((m0 - l1, m1 - l0), len(later)),
        },
    )


def compare(actual, expected):
    require(canonical(actual) == canonical(expected), "forecast record")


def altered(task, reason):
    try:
        task()
    except ValueError as exc:
        if exc.args != (reason,):
            raise
    else:
        raise RuntimeError("accepted change to " + reason)


def controls(rows, saved):
    def changes(v):
        if type(v) is list:
            for i, elem in enumerate(v):
                for replacement in changes(elem):
                    yield v[:i] + [replacement] + v[i + 1 :]
        elif type(v) is dict:
            for key, elem in v.items():
                for replacement in changes(elem):
                    yield {**v, key: replacement}
        elif type(v) is int:
            yield v + 1
            yield float(v)
        elif type(v) is str:
            yield v + " "
        else:
            raise TypeError(type(v))

    tests = 0
    data = canonical(saved)
    for bad in changes(saved):
        require(canonical(bad) != data, "inactive change")
        altered(lambda: compare(bad, saved), "forecast record")
        tests += 1
    wrong = derive(rows, 2)
    for name in NAMES:
        a, b = [d["forecasts"][name] for d in (wrong, saved)]
        require(
            a["guesses"] == b["guesses"]
            and a["correct"] == b["correct"]
            and a["mean_log_loss"] != b["mean_log_loss"],
            "unchanged action and changed score",
        )
    altered(lambda: compare(wrong, saved), "forecast record")
    for p in (1, 3, 200):
        for bad in [rows[:p] + rows[p + 1 :], rows + [rows[p]]]:
            altered(lambda: split(bad), "periods")
        bad = rows[:p] + [rows[p - 1]] + rows[p + 1 :]
        altered(lambda: split(bad), "time order")
    altered(lambda: loss(0, 0), "probability")
    altered(lambda: loss(2, True), "probability")
    altered(lambda: loss(1, 2), "probability")
    altered(lambda: reduced(3, 1), "reduced domain")
    altered(lambda: interval((0, 1), 1), "unresolved endpoints")
    require(loss(3, 3) == (0, 0) and loss(7, 1)[1] < loss(8, 1)[0], "monotone loss")
    # Tied nonempty groups and an unseen group. Predict the first maximum.
    fit = [((0, 0, 0), z) for z in (2, 1)]
    test = [((z, 0, 0), 1) for z in (0, 1)]
    for w in (1, 2):
        sample, _ = model(fit, test, 1, w)
        require(sample["guesses"] == [1, 0] and sample["correct"] == 1, "ties")
    print("altered fields refused", tests, "plus smoothing, damaged rows, domains and exact ties")
    print("one count per class", [wrong["forecasts"][name]["mean_log_loss"] for name in NAMES])


def main(args):
    require(args in ([], ["--self-test"]), "arguments")
    rows = measurements()
    calculated = derive(rows)
    expected = json.loads(fixed("RESULT.json", RECORD), object_pairs_hook=unique)
    saved = {k: expected[k] for k in calculated}
    compare(calculated, saved)
    for name in NAMES:
        f = calculated["forecasts"][name]
        print(name, f["correct"], f["mean_log_loss"])
    print("light with motion minus light", calculated["change_light_motion_minus_light"])
    if args:
        controls(rows, saved)


if __name__ == "__main__":
    main(sys.argv[1:])
