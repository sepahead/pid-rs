"""Recompute the signed binary64 results in the categorical rounding example."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import re
import struct

RECORDS = Path(__file__).with_name("exchange-records.txt")
DIGEST = "80cea8a0b3772da5df8957c5c73c356d1d3cb5f72f06252050442b248b9709c1"
ORIGINAL = (0, 1, 1, 1, 2, 1, 5, 1)
SWAPPED = (0, 1, 2, 1, 1, 1, 5, 1)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def bits(number):
    return struct.pack(">d", float(number)).hex()


def rational(word):
    require(re.fullmatch("[0-9a-f]{16}", word), "noncanonical payload")
    return Fraction(struct.unpack(">d", bytes.fromhex(word))[0])


def compensated(terms):
    total = correction = 0.0
    for term in map(float, terms):
        updated = total + term
        if abs(total) >= abs(term):
            correction += (total - updated) + term
        else:
            correction += (term - updated) + total
        total = updated
    return total + correction


def binding(counts):
    import numpy as np
    import pid_core_rs as pid

    states = [i for i, count in enumerate(counts) for _ in range(count)]
    matrix = np.array([[(i >> shift) & 1 for shift in (2, 1, 0)] for i in states],
                      dtype=np.int64)
    result = pid.compute_categorical_sxpid2(*(matrix[:, i:i+1].copy() for i in range(3)))
    atom = result.synergy
    return [bits(v) for v in (atom.informative_nats, atom.misinformative_nats, atom.net_nats)]


def exact_product(counts):
    """Exponential of row count times the exact categorical MGW synergy."""
    rows = [(i >> 2, (i >> 1) & 1, i & 1)
            for i, count in enumerate(counts) for _ in range(count)]
    result = Fraction(1)
    for x, y, t in rows:
        def target_rate(event):
            labels = [r for a, b, r in rows if event(a, b)]
            return Fraction(labels.count(t), len(labels))

        either = target_rate(lambda a, b: a == x or b == y)
        both = target_rate(lambda a, b: a == x and b == y)
        first = target_rate(lambda a, b: a == x)
        second = target_rate(lambda a, b: b == y)
        result *= both * either / (first * second)
    return result


def law_rounding(centre):
    product = exact_product(ORIGINAL)
    require(product == exact_product(SWAPPED) == Fraction(76441190400, 29774625727),
            "empirical product")
    require(exact_product((1, 0, 1, 0, 1, 0, 0, 0)) == 1, "constant target")
    z = (product - 1) / (product + 1)
    require(0 < z < 1 and sum(ORIGINAL) == 12, "log series domain")
    lower = sum(2 * z ** j / j for j in range(1, 57, 2)) / 12
    upper = lower + 2 * z ** 57 / (57 * (1 - z * z)) / 12
    value = rational(centre)
    radius = Fraction(1, 1 << 57)
    require(Fraction(1, 16) < value - radius and value + radius < Fraction(1, 8),
            "spacing range")
    require(value - radius < lower < upper < value + radius, "rounding cell")


def compare(line, index, compiled=False):
    key, positive, negative, net, *words = line.split()
    require(key == str(index), "table order")
    counts = (tuple((index >> i) & 1 for i in range(8)) if index <= 255
              else {256: ORIGINAL, 257: SWAPPED}[index])
    support = [str(i) for i, n in enumerate(counts) if n]
    require(len(words) == 3 * len(support) and words[::3] == support, "occupied states")
    plus, minus = [list(map(rational, words[k::3])) for k in (1, 2)]
    p, m = sum(plus), sum(minus)
    require((bits(p), bits(m)) == (positive, negative), "component rounding")
    require(net == bits(rational(positive) - rational(negative)), "signed subtraction")
    if compiled:
        require(binding(counts) == [positive, negative, net], f"binding at {index}")
    if index > 255:
        require(net == "3fb41d4d04f468e3", "published two-source result")
        historical = bits(compensated(plus) - compensated(minus))
        require(historical == ("3fb41d4d04f468e3" if index == 256 else "3fb41d4d04f468e4"),
                "historical order dependence")
    return net, bits(p - m)


def verify(raw, compiled=False):
    lines = raw.decode("ascii").splitlines()
    require(len(lines) == 257, "table count")
    differences = []
    for index, line in enumerate(lines, 1):
        actual, single = compare(line, index, compiled)
        if actual != single:
            require(index <= 255, "unexpected mismatch at twelve rows")
            differences.append((index.bit_count(), index, actual, single))
    require(len(differences) == 84, "number of different results")
    require(min(differences) == (3, 21, "bc98000000000000", "bc96aaaaaaaaaaaa"),
            "first separation by size and mask")
    require(sha256(raw).hexdigest() == DIGEST, "unreviewed table bytes")
    return lines


def check_paper(lines, paper):
    """Check all four printed blocks, in order, against observed cell products."""
    _, start, rest = paper.partition("The seven weighted informative operands")
    sample, end, _ = rest.partition("For the original misinformative order")
    require(bool(start and end), "printed example")
    groups = re.findall(r"^```text\n([^`]*)^```$", sample, re.MULTILINE)
    expected = [line.split()[offset::3] for line in lines[-2:] for offset in (5, 6)]
    require([block.split() for block in groups] == expected, "printed products")


def reject(reason, test):
    try:
        test()
    except ArithmeticError as error:
        if str(error) != reason:
            raise
    else:
        raise ArithmeticError("missing rejection for " + reason)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--compiled", action="store_true",
                        help="also compare all results with the installed stable extension")
    args = parser.parse_args()
    law_rounding("3fb41d4d04f468e6")
    reject("rounding cell", lambda: law_rounding("3fb41d4d04f468e5"))
    rows = verify(RECORDS.read_bytes(), args.compiled)
    paper = (RECORDS.parents[3] / "NUMERICAL_ASSURANCE.md").read_text(encoding="utf-8")
    check_paper(rows, paper)
    reject("printed products",
           lambda: check_paper(rows, paper.replace("3fad9303fea2f7e9", "3fad9303fea2f7e8", 1)))
    original = rows[20]
    wrong = original.replace("bc98000000000000", "bc96aaaaaaaaaaaa")
    reject("signed subtraction", lambda: compare(wrong, 21))
    reject("component rounding", lambda: compare(original.replace("cf6a", "cf6b", 1), 21))
    reject("table order", lambda: compare(original, 22))
    reject("occupied states", lambda: compare(original[:-51], 21))
    reject("table count", lambda: verify(b""))
    print("255 subsets, 84 differences, first by size and mask 21, both historical orders,",
          "7 rejections, exact law 3fb41d4d04f468e6, binding comparisons", 257 if args.compiled else 0)
