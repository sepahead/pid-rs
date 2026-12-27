"""Re-read both text members. Match by trace and allow all partial dictionaries."""
from collections import Counter, defaultdict
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
from itertools import permutations, product
import json
from math import fsum, log, prod
from pathlib import Path
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
ARCHIVE = "cdfbe0b260f4a21c5249fe0da4b1baf4041959663a9182253885ee1f41a4568e"
KEYS = [["normal", "front_col", "back_col", "right_col", "left_col"], ["ok", "slightly_moved", "moved", "lost"]]
FILES = (("lp2.data", 14606, "565096a67cc8b9e4cef299316b3ab769054215a6342636e208611eafa780f950"),
         ("lp3.data", 14512, "38e5cb0b22477772a03edee82599591375790cb945cf1256ed0a4b516cc30e1a"))


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def parse_bytes(raw, codes):
    stream = iter(raw.decode("ascii").splitlines())
    by_trace = defaultdict(list)
    for line in stream:
        if line.strip():
            require(line in codes, "unknown label")
            trace = []
            for _ in range(15):
                record = next(stream, "").split()
                require(len(record) == 6, "readings")
                trace.extend(map(int, record))
            by_trace[tuple(trace)].append(codes.index(line))
    require(len(by_trace) == 46 and sorted(map(len, by_trace.values())) == [1] * 45 + [2], "trace counts")
    return by_trace


def read(path):
    archive = path.read_bytes()
    require(len(archive) == 59365 and sha256(archive).hexdigest() == ARCHIVE, "archive")
    with ZipFile(BytesIO(archive)) as z:
        pairs = []
        for (name, size, digest), codes in zip(FILES, KEYS, strict=True):
            matches = [f for f in z.infolist() if f.filename == name]
            require(len(matches) == 1 and matches[0].file_size == size, "member")
            raw = z.read(matches[0])
            require(sha256(raw).hexdigest() == digest, "integrity")
            pairs.append(parse_bytes(raw, codes))
    a, b = pairs
    require({k: len(v) for k, v in a.items()} == {k: len(v) for k, v in b.items()}, "join")
    traces = sorted(a)
    alternatives = list(product(*(permutations(b[k]) for k in traces)))
    require(len(alternatives) == 2, "assignments")
    xs = [i for k in traces for i in a[k]]
    alternatives = [[j for group in part for j in group] for part in alternatives]
    duplicate = next(k for k in traces if len(a[k]) == 2)
    return xs, alternatives, [[codes[i] for i in obj[duplicate]] for obj, codes in zip(pairs, KEYS, strict=True)]


def assignments(x, y, rows, columns):
    # -1 means no partner. Enumerate partial, full and many-to-one choices.
    by_score = Counter()
    every = []
    directed = []
    for p in product(range(-1, rows), repeat=columns):
        selected = [k for k in p if k != -1]
        hits = sum(p[j] == i for i, j in zip(x, y, strict=True))
        if -1 not in p:
            directed.append(hits)
        if len(set(selected)) == len(selected):
            by_score[hits] += 1
            if len(selected) == columns:
                every.append((hits, list(p)))
    return by_score, every, max(directed)


def check_table(v, x, y):
    require(len(x) == len(y) == 47, "size")
    n = len(x)
    order = range(5)
    reported = range(4)
    joined = Counter(zip(x, y, strict=True))
    tab = [[joined[i, j] for j in reported] for i in order]
    require(tab == v["counts"], "joint counts")
    ax, by = Counter(x), Counter(y)
    require(v["rows"] == [ax[i] for i in order] and v["columns"] == [by[j] for j in reported], "margins")
    hist, full, inverse = assignments(x, y, 5, 4)
    trans, empty, forward = assignments(y, x, 4, 5)
    require(hist == trans and not empty and sum(hist.values()) == 501, "all partial matchings")
    winners = sorted(p for kept, p in full if kept == max(hist))
    require(v["optimal_rows_by_column"] == winners and n - v["errors"] == max(hist), "matching")
    require(v["full_matchings"] == len(full) == 120 and
            v["second_kept"] == sorted(set(s for s, _ in full))[-2], "second")
    require((n - v["row_to_column_errors"], n - v["column_to_row_errors"]) ==
            (forward, inverse), "directional choice")
    require([n - v[k] for k in ("always_one_row_errors", "always_one_column_errors")] ==
            [max(ax.values()), max(by.values())], "constant")
    lower = n - max(sum(min(ax[i], by[j]) for j, i in enumerate(p)) for _, p in full)
    require(lower == v["minimum_errors_from_margins"], "margin lower bound")

    first, second, conditional, allocated = [], [], [], []
    for i, j in reversed(list(zip(x, y, strict=True))):
        hits = {k for k, t in enumerate(x) if t == i}
        hits2 = {k for k, t in enumerate(y) if t == j}
        a, b, joint, either = len(hits), len(hits2), len(hits & hits2), len(hits | hits2)
        first.append(Fraction(either, a))
        second.append(Fraction(either, b))
        conditional.extend([Fraction(a, joint), Fraction(b, joint)])
        allocated.append(min(Fraction(joint, a), Fraction(joint, b)))
    terms = [first, second, first + second, conditional]
    exact = [prod(arr) for arr in terms]
    require(v["products"] == list(map(str, exact)), "exact products")
    for term, name in zip(terms, ("row", "column", "D", "V"), strict=True):
        observed = fsum(log(val) for val in term) / n
        require(abs(observed - float(v["nats"][name])) <= 1e-14, "log terms")
    require(str(sum(allocated)) == v["fractional_kept"], "fraction allocated")
    caps = v["maximum_errors"]
    for k in range(n + 1):
        for name, val in zip(("informative", "conditional"), exact[2:], strict=True):
            # Reject the next possible integer error. Equality with that next error does not suffice.
            require((caps[name] <= k) == (k == n or val.numerator < val.denominator << (2 * (k + 1))),
                    "threshold decision")
        require((caps["fractional"] <= k) == (sum(allocated) > n - k - 1), "cell threshold")
    return hist


def examples(records):
    names = (("AABC", "7789"), ("AABC", "7799"), ("AABC", "7894"), ("ABCD", "DABC"), ("ABCD", "EFGH"))
    for entry, (a, b) in zip(records, names, strict=True):
        require((a, b) == (entry["x"], entry["y"]), "toy words")
        x = [ord(letter) - 65 for letter in a]
        y = [sorted(set(b)).index(t) for t in b]
        hist, _, inv = assignments(x, y, len(set(x)), len(set(y)))
        other, _, fwd = assignments(y, x, len(set(y)), len(set(x)))
        require(hist == other and [4 - entry[key] for key in ("errors", "x_to_y", "y_to_x")] ==
                [max(hist), fwd, inv], "toy scores")
        common = set(a) & set(b)
        literal = sum(i != j for i, j in zip(a, b, strict=True)) if b.isalpha() else None
        require(entry["literal_errors"] == literal, "toy identities")
        if a == "ABCD":
            require(len(common) in (0, 4), "toy overlap")
        unions = [sum(k == i or l == j for k, l in zip(a, b, strict=True)) for i, j in zip(a, b, strict=True)]
        require(entry["products"] == [str(Fraction(prod(unions), prod(s.count(c) for c in s)))
                                     for s in (a, b)], "toy information")


def verify(data, vectors):
    x, ys, duplicate = vectors
    require(data["archive_sha256"] == ARCHIVE and data["labels"] == KEYS and data["repeated_labels"] == duplicate,
            "labels")
    for record, y in zip(("ordered", "exchanged"), ys, strict=True):
        check_table(data[record], x, y)
    examples(data["examples"])


def controls(data, vectors):
    changes = [("joint counts", ("counts", 1, 0), 1),
               ("matching", ("optimal_rows_by_column", 0, 2), 0),
               ("directional choice", ("row_to_column_errors",), 16),
               ("log terms", ("nats", "row"), "0.1"),
               ("exact products", ("products", 0), "1"),
               ("threshold decision", ("maximum_errors", "informative"), 20),
               ("cell threshold", ("maximum_errors", "fractional"), 19)]
    for reason, keys, change in changes:
        bad = deepcopy(data)
        obj = bad["ordered"]
        for k in keys[:-1]:
            obj = obj[k]
        obj[keys[-1]] = change
        try:
            check_table(bad["ordered"], vectors[0], vectors[1][0])
        except ValueError as exc:
            require(str(exc) == reason, "unexpected rejection")
        else:
            raise ValueError("missed " + reason)
    return len(changes)


if __name__ == "__main__":
    paired = read(Path(sys.argv[1]))
    data = json.loads((ROOT / "counts.json").read_bytes())
    verify(data, paired)
    print(json.dumps({"assignments": 2, "partial_per_assignment": 501, "tolerances": 48,
                      "toy_cases": len(data["examples"]), "rejections": controls(data, paired)}, sort_keys=True))
