"""Check literal channels, label matching and activity on the same recordings.

A label is an entire ordered sequence of integer time ticks. Each position in
the two tuples is a channel. Neither the order nor the number of channels may
change. The label decision below requires all local labels to be distinct.
"""

from collections import Counter
import csv
from hashlib import sha256
from io import StringIO
from itertools import groupby, permutations, product
import json
import lzma
from pathlib import Path
import sys

SUMMARY = Path(__file__).resolve().parents[1] / "partition-agreement/observed.json"


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def domain(left, right, budget):
    need(type(left) is tuple and type(right) is tuple and len(left) == len(right) > 0, "channels")
    need(type(budget) is int and 0 <= budget <= len(left), "budget")
    need(
        all(
            type(train) is tuple and all(type(t) is int for t in train)
            for end in (left, right)
            for train in end
        ),
        "train",
    )
    need(len(set(left)) == len(left), "repeated local train")


def decide(left, right, budget):
    """Can any pairing of train names make at most 'budget' errors?

    Choose one channel as representative of each received train. A matched
    channel i pairs the received train at i with the recorded train at i.
    """
    domain(left, right, budget)
    order = sorted(range(len(right)), key=right.__getitem__)
    winners = tuple(next(indices) for _, indices in groupby(order, key=right.__getitem__))
    return len(left) - len(winners) <= budget, winners


def confirm(left, right, budget, record):
    """Check a matching and the bound on all possible matchings."""
    domain(left, right, budget)
    need(type(record) is tuple and len(record) == 2 and type(record[0]) is bool, "record")
    verdict, choices = record
    need(
        type(choices) is tuple
        and len(choices) <= len(left)
        and all(type(i) is int and 0 <= i < len(left) for i in choices),
        "channel indices",
    )
    pairs = {right[i]: left[i] for i in choices}
    need(len(choices) == len(pairs) == len(set(pairs.values())), "one-to-one")
    need(pairs.keys() == set(right), "incomplete matching")
    errors = sum(pairs[y] != x for x, y in zip(left, right, strict=True))
    lower = len(left) - len(set(right))
    need(errors == lower and verdict == (errors <= budget), "budget decision")
    return errors


def actions(cells):
    """Return all four rules on a received bit. Each pair counts false alarms and misses."""
    need(
        type(cells) is list
        and len(cells) == 4
        and all(type(v) is int and v >= 0 for v in cells)
        and sum(cells) > 0,
        "cells",
    )
    results = {}
    for zero, one in product((0, 1), repeat=2):
        bad = [0, 0]
        for (reference, received), mass in zip(product((0, 1), repeat=2), cells, strict=True):
            if (zero, one)[received] != reference:
                bad[reference] += mass
        results[zero, one] = tuple(bad)
    return results


def refuse(reason, f, *args):
    try:
        f(*args)
    except ValueError as exc:
        if exc.args != (reason,):
            raise
    else:
        raise RuntimeError(("accepted change", reason))


def examples():
    # A swap preserves all three labels. Copying one onto the others keeps only one.
    a, b, c = (1,), (2,), (3,)
    left = (a, b, c)
    for right, expected in [((b, a, c), 0), ((c, c, c), 2)]:
        need(sum(x == y for x, y in zip(left, right, strict=True)) == 1, "same intact count")
        need(confirm(left, right, 0, decide(left, right, 0)) == expected, "swap or copy")
    # These three labels are new. No permutation of channels recovers the old sequences.
    other = ((4,), (5,), ())
    need(confirm(left, other, 0, decide(left, other, 0)) == 0, "distinct foreign trains")
    received = (a, a, c)
    confirm(left, received, 1, (True, (1, 2)))
    refuse("one-to-one", confirm, left, received, 1, (True, (0, 1, 2)))
    refuse("one-to-one", confirm, left, received, 1, (True, (0, 0)))
    refuse("incomplete matching", confirm, left, received, 1, (True, (0,)))
    refuse("channel indices", confirm, left, received, 1, (True, (True, 2)))
    refuse("budget decision", confirm, left, received, 0, (True, (0, 2)))
    refuse("record", confirm, left, received, 1, (1, (0, 2)))
    refuse("budget", decide, left, received, True)
    refuse("channels", decide, left, (), 0)
    refuse("channels", decide, (), (), 0)
    refuse("train", decide, left, (a, b, (True,)), 0)
    refuse("repeated local train", decide, received, left, 0)
    refuse("cells", actions, [0, 0, 0, 0])
    refuse("cells", actions, [1, True, 0, 0])
    refuse("cells", actions, [1, 0, 0, 0, 1])


def small():
    examples()
    # Pad the local alphabet by one unused name. Every partial matching
    # extends to a permutation of this alphabet without losing a correct pair.
    count = budgets = 0
    for n in range(1, 5):
        labels = range(n + 1)
        left = tuple((i,) for i in range(n))
        for received in product(labels, repeat=n):
            best = min(
                sum(perm[j] != i for i, j in enumerate(received)) for perm in permutations(labels)
            )
            right = tuple((j,) for j in received)
            for budget in range(n + 1):
                need(
                    confirm(left, right, budget, decide(left, right, budget)) == best, "permutation"
                )
                budgets += 1
            count += 1
    need((count, budgets) == (700, 3412), "small coverage")
    print(count, "small label tables,", budgets, "budgets, examples and negative controls")


def read(path, expected):
    raw = path.read_bytes()
    need(sha256(raw).hexdigest() == expected, "archive input")
    return raw


def recording(channels):
    need(type(channels) is list and len(channels) == 1000, "record length")
    need(
        all(
            type(row) is list
            and row == sorted(row)
            and all(type(t) is int and 1 <= t <= 20000 for t in row)
            for row in channels
        ),
        "ordered ticks",
    )
    return tuple(map(tuple, channels))


def digest(end):
    rows = [[i, t, len(list(times))] for i, train in enumerate(end) for t, times in groupby(train)]
    return sha256(json.dumps(rows, separators=(",", ":")).encode("ascii")).hexdigest()


def differences(x, y):
    # The counts concern lists with repetitions. Subtract the size of their multiset intersection.
    a, b = Counter(x), Counter(y)
    shared = sum(min(v, b[t]) for t, v in a.items())
    return len(x) - shared, len(y) - shared


def binned(left, right):
    totals = [0] * 4
    for local, received in zip(left, right, strict=True):
        # Ticks 1 through 10 share the first millisecond. The upper endpoint is included.
        flags = [0] * 2000
        for times, bit in ((local, 2), (received, 1)):
            for tick in times:
                i = (tick + 9) // 10 - 1
                need(not flags[i] & bit, "duplicate in bin")
                flags[i] += bit
        for v in range(4):
            totals[v] += flags.count(v)
    return totals


def check_run(left, right, threads, expected, raw):
    bound = 1000 - 1000 // threads
    answer = decide(left, right, bound)
    best = confirm(left, right, bound, answer)
    need(answer[0] and best == bound, "attainment")
    if best:
        below = decide(left, right, best - 1)
        need(not below[0] and confirm(left, right, best - 1, below) == best, "strict refusal")
    for start in range(0, 1000, threads):
        need(right[start : start + threads] == (left[start + threads - 1],) * threads, "copy block")
    literal = sum(a == b for a, b in zip(left, right, strict=True))
    groups = len(set(right))
    need(
        groups == expected["train"]["groups"] and literal == expected["observed"][6],
        "different counts",
    )
    need(
        1000 - literal == best
        and expected["train"]["literal"] == expected["train"]["best"] == best / 1000,
        "literal optimal here",
    )
    deltas = [differences(x, y) for x, y in zip(left, right, strict=True)]
    x, y = ([t for row in end for t in row] for end in (left, right))
    numbers = [
        len(x),
        len(y),
        sum(a for a, _ in deltas),
        sum(b for _, b in deltas),
        *differences(x, y),
        literal,
    ]
    need(
        numbers
        == expected["observed"]
        == [
            int(raw[k])
            for k in (
                "recorded",
                "received",
                "missing",
                "extra",
                "missing_times",
                "extra_times",
                "equal_channels",
            )
        ],
        "all event counts",
    )
    need(
        [digest(left), digest(right)]
        == expected["ids"]
        == [raw["recorder_digest"], raw["peer_digest"]],
        "source digests",
    )
    cells = binned(left, right)
    bins = expected["bins"]
    need(cells == bins["cells"] and bins["duplicates"] == [0, 0], "bin counts")
    results = actions(cells)
    costs = {
        k: sum(results[rule])
        for k, rule in {
            "identity": (0, 1),
            "reversed": (1, 0),
            "silent": (0, 0),
            "active": (1, 1),
        }.items()
    }
    need(costs == bins["errors"] and results[0, 1] == (cells[1], cells[2]), "error types")
    return literal, groups, cells


def replay(folder):
    stream = read(
        folder / "trains.jsonl.xz",
        "b9228b8e50d2776788a640e0a8812957620c1a3b534617f7bafa9afc80b9483a",
    )
    raw = read(
        folder / "replay.csv", "3800af403c1ed707604b54393fc17b3577bcd6a186412c064242607f1a425cb5"
    )
    rows = json.loads(
        read(SUMMARY, "4cb17fbf4d37112acb1aeac87b7a48e5dce3d1987a48d0a81fa675c3bffee82b")
    )["runs"]
    order = product(range(20261025, 20261033), (1, 2, 4, 8), ("each", "list"))
    seen = set()
    counts = Counter()
    for planned, line, source in zip(
        order,
        lzma.decompress(stream).splitlines(),
        csv.DictReader(StringIO(raw.decode("ascii"))),
        strict=True,
    ):
        seed, n, form, a, b = json.loads(line)
        name = f"{seed}-{n}-{form}"
        need(
            type(seed) is int
            and type(n) is int
            and (seed, n, form)
            == planned
            == (int(source["seed"]), int(source["threads"]), source["form"])
            and name not in seen,
            "record identity",
        )
        seen.add(name)
        left, right = recording(a), recording(b)
        literal, groups, cells = check_run(left, right, n, rows[name], source)
        counts[n, literal, groups] += 1
        if form == "each":
            previous = left, right
        else:
            need(previous == (left, right), "same recordings for both forms")
        if name == "20261025-4-each":
            print(name, literal, "intact", groups, "distinct", cells, "activity", actions(cells))
    need(rows.keys() == seen and len(seen) == 64, "complete runs")
    need(counts == Counter({(n, 1000 // n, 1000 // n): 16 for n in (1, 2, 4, 8)}), "thread cases")
    for item, times in sorted(counts.items()):
        print(item, "threads, intact, distinct across", times, "runs")
    print("All 64 archived pairs checked, eight seeds, four thread counts and two forms")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        small()
    elif len(sys.argv) == 2 and not sys.argv[1].startswith("-"):
        replay(Path(sys.argv[1]))
    else:
        raise SystemExit("use --self-test or give the archived music-threads directory")
