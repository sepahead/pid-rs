"""Replay both resolutions from the checked NEST recorder and MUSIC receiver files."""

import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from itertools import product
import json
import lzma
from math import exp, fsum, log
from pathlib import Path
import runpy
from statistics import median, stdev

HERE = Path(__file__).resolve().parent
COMMON = runpy.run_path(str(HERE / "check.py"))
need, reject, terms, compare_rust = [
    COMMON[k] for k in ("need", "reject", "terms", "compare_rust")
]
THREADS = (1, 2, 4, 8)
FORMS = ("each", "list")
CASES = tuple(product(range(20261025, 20261033), THREADS, FORMS))
N = 2_000_000
TRAIN = "b9228b8e50d2776788a640e0a8812957620c1a3b534617f7bafa9afc80b9483a"
CSV = "3800af403c1ed707604b54393fc17b3577bcd6a186412c064242607f1a425cb5"


def validate(trains):
    need(type(trains) is list and len(trains) == 1000, "channel count")
    for train in trains:
        need(
            type(train) is list
            and all(type(t) is int and 1 <= t <= 20000 for t in train),
            "grid",
        )
        need(train == sorted(train), "time order")


def case(expected, row):
    seed, n, form, a, b = row
    need(
        type(seed) is int and type(n) is int and (seed, n, form) == expected,
        "run order",
    )
    validate(a)
    validate(b)
    return a, b


def digest(trains):
    c = Counter((i, t) for i, times in enumerate(trains) for t in times)
    rows = [[i, t, w] for (i, t), w in sorted(c.items())]
    return sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest(), c


def source(a, b, expected):
    u, x = digest(a)
    v, y = digest(b)
    need(u == expected["recorder_digest"], "recorder")
    need(v == expected["peer_digest"], "receiver")
    s, t = (Counter(k for times in trains for k in times) for trains in (a, b))
    numbers = (
        x.total(),
        y.total(),
        (x - y).total(),
        (y - x).total(),
        (s - t).total(),
        (t - s).total(),
        sum(i == j for i, j in zip(a, b, strict=True)),
    )
    need(
        numbers
        == tuple(
            int(expected[key])
            for key in (
                "recorded",
                "received",
                "missing",
                "extra",
                "missing_times",
                "extra_times",
                "equal_channels",
            )
        ),
        "original counts",
    )
    return numbers


def matching_train(a, b, thread):
    left, right = map(tuple, a), map(tuple, b)
    index = {x: i for i, x in enumerate(left)}
    need(len(index) == 1000, "train uniqueness")
    ids = [index.get(y, -1) for y in right]
    need(ids == [(i // thread + 1) * thread - 1 for i in range(1000)], "mapping")
    groups = Counter(ids)
    need(len(groups) * thread == 1000 and set(groups.values()) == {thread}, "copies")
    cells = {(i, v): 1 for i, v in enumerate(ids)}
    red, ux, uy, syn = terms(cells)
    d = ux + uy
    error = 1 - len(groups) / 1000
    literal = sum(i != j for i, j in enumerate(ids)) / 1000
    need(
        max(
            abs(literal - error),
            abs(1 - exp(-d) - error),
            abs(red - log(len(groups))),
            abs(d - log(thread)),
            abs(uy),
            abs(syn),
        )
        <= 1e-12,
        "train identity",
    )
    return cells, {
        "groups": len(groups),
        "literal": literal,
        "best": error,
        "D": d,
        "bound": d / log(4),
        "conditional_bound": 1 - exp(-d),
    }


def occupied(trains):
    return {(i, (t - 1) // 10) for i, row in enumerate(trains) for t in row}


def blocks(a, b):
    # Independently allocate one bit per interval, marking right-closed bins.
    totals = [0] * 4
    for left, right in zip(a, b, strict=True):
        packed = bytearray(2000)
        for label, seq in ((2, left), (1, right)):
            for tick in seq:
                quotient, residue = divmod(tick, 10)
                packed[quotient - (residue == 0)] |= label
        for j in range(4):
            totals[j] += packed.count(j)
    return totals


def binary_table(a, b):
    x, y = occupied(a), occupied(b)
    values = [N - len(x | y), len(y - x), len(x - y), len(x & y)]
    need(values == blocks(a, b) and sum(values) == N, "one millisecond table")
    s0, s1, s2, s3 = values
    counts = [s1 + s2, s0 + s3, s2 + s3, s0 + s1]
    names = ["identity", "reversed", "silent", "active"]
    errors = dict(zip(names, counts, strict=True))
    table = {divmod(i, 2): v for i, v in enumerate(values) if v}
    _, ux, uy, syn = terms(table)
    d = ux + uy

    def h(w):
        return -fsum((v / N) * log(v / N) for v in w if v)

    vi = 2 * h(values) - h([s0 + s1, s2 + s3]) - h([s0 + s2, s1 + s3])
    need(abs(vi - (d + 2 * syn)) <= 1e-12, "variation")
    loss = min(counts[:2]) / N
    need(loss <= d / log(4) + 1e-12 and d <= vi + 1e-12, "activity bound")
    need(min(s2 + s3, s0 + s1) > 0, "both classes")
    return table, {
        "cells": values,
        "duplicates": [sum(map(len, a)) - len(x), sum(map(len, b)) - len(y)],
        "best_permutation": loss,
        "D": d,
        "VI": vi,
        "first": ux,
        "second": uy,
        "bound": d / log(4),
        "VI_bound": vi / log(4),
        "miss_rate": s2 / (s2 + s3),
        "false_rate": s1 / (s0 + s1),
        "errors": errors,
        "best": [k for k in names if errors[k] == min(counts)],
    }


def forms(records):
    need(list(records) == list(CASES), "roster")
    for s, t, _ in CASES[::2]:
        need(records[s, t, "each"] == records[s, t, "list"], "forms")


def self_test():
    sample = [[i + 1] for i in range(1000)]
    validate(sample)
    reject(lambda: validate([[0]] + sample[1:]), "grid")
    reject(lambda: validate([[20001]] + sample[1:]), "grid")
    reject(lambda: validate([[2, 1]] + sample[1:]), "time order")
    reject(lambda: validate(sample[1:]), "channel count")
    reject(lambda: case(CASES[0], [*CASES[1], sample, sample]), "run order")
    reject(lambda: case(CASES[0], [*CASES[2], sample, sample]), "run order")
    reject(lambda: forms(dict.fromkeys(CASES[:-1])), "roster")
    reject(lambda: forms(dict.fromkeys(CASES) | {CASES[1]: 1}), "forms")
    key = digest(sample)[0]
    expected = {"recorder_digest": key, "peer_digest": key}
    swapped = [sample[1], sample[0], *sample[2:]]
    reject(lambda: source(sample, swapped, expected), "receiver")
    reject(lambda: source([[], *sample[1:]], sample, expected), "recorder")
    reject(lambda: matching_train(sample, swapped, 1), "mapping")
    need(occupied([[1]]) == occupied([[10]]) == occupied([[10, 10]]) == {(0, 0)}, "bin")
    need(
        occupied([[11]]) == {(0, 1)} and len(occupied([[11]]) ^ occupied([[10]])) == 2,
        "bin edge",
    )
    rotated = sample[-1:] + sample[:-1]
    need(
        all(a != b for a, b in zip(sample, rotated, strict=True))
        and set(map(tuple, rotated)) == set(map(tuple, sample)),
        "rotation",
    )
    need(
        terms({(i, (i - 1) % 1000): 1 for i in range(1000)})[1:] == [0, 0, 0],
        "rotation terms",
    )
    print("11 adverse inputs, bin-edge, multiplicity and permutation controls")


def summary(records):
    out = {}
    for thread, form in product(THREADS, FORMS):
        sets = defaultdict(list)
        for (s, t, f), row in records.items():
            if (t, f) != (thread, form):
                continue
            for field, value in row["train"].items():
                sets["train_" + field].append(value)
            for field, value in row["bins"].items():
                if field == "best":
                    continue
                if isinstance(value, dict):
                    for name, v in value.items():
                        sets["count_" + name].append(v)
                elif isinstance(value, list):
                    for j, v in enumerate(value):
                        sets[field + str(j)].append(v)
                else:
                    sets[field].append(value)
        need(sets and all(len(v) == 8 for v in sets.values()), "eight seeds")
        out[f"{thread}-{form}"] = {
            k: [fsum(v) / 8, stdev(v), median(v), min(v), max(v)]
            for k, v in sets.items()
        }
    return out


def calculate(folder, reader):
    paths = (folder / "trains.jsonl.xz", folder / "replay.csv")
    for path, stamp in zip(paths, (TRAIN, CSV), strict=True):
        need(sha256(path.read_bytes()).hexdigest() == stamp, "data " + path.name)
    records = {}
    feed = {}
    with lzma.open(paths[0]) as trains, paths[1].open(newline="") as stream:
        for expected, line, reference in zip(
            CASES, trains, csv.DictReader(stream), strict=True
        ):
            need(
                (int(reference["seed"]), int(reference["threads"]), reference["form"])
                == expected,
                "reference order",
            )
            a, b = case(expected, json.loads(line))
            counts = source(a, b, reference)
            local, label = matching_train(a, b, expected[1])
            bins, act = binary_table(a, b)
            rotated = a[-1:] + a[:-1]
            need(
                all(a[i] != rotated[i] for i in range(1000))
                and set(map(tuple, rotated)) == set(map(tuple, a)),
                "rotation",
            )
            records[expected] = {
                "train": label,
                "bins": act,
                "observed": counts,
                "ids": [reference["recorder_digest"], reference["peer_digest"]],
            }
            key = "-".join(map(str, expected))
            feed[key + "-trains"] = local
            feed[key + "-bits"] = bins
    forms(records)
    need(len(feed) == 128, "record count")
    checked = set()
    for seed in range(20261025, 20261033):
        group = {k: v for k, v in feed.items() if k.startswith(f"{seed}-")}
        need(len(group) == 16 and checked.isdisjoint(group), "seed group")
        print(seed, flush=True)
        compare_rust(reader, group, "constant")
        checked.update(group)
    need(checked == set(feed), "complete check")
    return {
        "runs": {"-".join(map(str, k)): r for k, r in records.items()},
        "summary": summary(records),
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive_directory", type=Path)
    p.add_argument("reader", type=Path)
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    self_test()
    result = calculate(args.archive_directory, args.reader.resolve(strict=True))
    raw = json.dumps(result, sort_keys=True, allow_nan=False, indent=1).encode() + b"\n"
    if args.output:
        with args.output.open("xb") as f:
            f.write(raw)
    else:
        need(raw == (HERE / "observed.json").read_bytes(), "retained results")
    print("64 recorded runs, two resolutions", sha256(raw).hexdigest())
