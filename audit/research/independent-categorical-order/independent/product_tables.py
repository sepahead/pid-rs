"""Check positive product tables against all increasing event rules for n = 2, 3, 4."""
import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
import runpy


def require(value, message):
    if not value:
        raise ValueError(message)


def maximal_chains(n):
    chains = [[0]]
    for bit in range(n):
        flag = 1 << bit
        expanded = []
        for chain in chains:
            expanded.append([*chain, chain[-1] | flag])
            if len(chain) > 1:
                expanded.append([element | flag for element in chain[:-1]])
        chains = expanded
    require(sorted(itertools.chain.from_iterable(chains)) == list(range(1 << n)), "partition")
    out = []
    for chain in chains:
        prefix = 0
        order = []
        for mask in [*chain, (1 << n) - 1]:
            for bit in range(n):
                if mask & (1 << bit) and not prefix & (1 << bit):
                    order.append(bit)
                    prefix |= 1 << bit
        require(sorted(order) == list(range(n)), "maximal chain extension")
        middle = next(mask for mask in chain if mask.bit_count() == n // 2)
        out.append((middle, order))
    return out


def monotone_rules(n):
    size = 1 << n
    # A rule stores the accepted agreement patterns in a bit set.
    upper_edges = [(mask, mask | (1 << bit)) for mask in range(size)
                   for bit in range(n) if not mask & (1 << bit)]
    rules = []
    for choices in range(1 << (size - 2)):
        rule = (1 << (size - 1)) | (choices << 1)
        if all(not (rule >> a & 1) or (rule >> b & 1) for a, b in upper_edges):
            rules.append(rule)
    return rules


def selected(mask, rule):
    return bool(rule & (1 << mask))


def cell_table(ordered_rates, order):
    n = len(order)
    rates = dict(zip(order, ordered_rates))
    weights = {}
    for mask in range(1 << n):
        factors = []
        for bit in range(n):
            numerator, denominator = rates[bit]
            factors.append(numerator if mask & (1 << bit) else denominator - numerator)
        for label in (0, 1):
            weights[mask, label] = math.prod(factors)
    source_total = math.prod(r[1] for r in ordered_rates)
    require(min(weights.values()) > 0 and sum(weights.values()) == 2 * source_total, "total and positive cells")
    for bit, (num, den) in rates.items():
        marginal = sum(c for (mask, label), c in weights.items() if mask & (1 << bit))
        require(marginal * den == num * 2 * source_total, "source marginal")
    for mask in range(1 << n):
        require(weights[mask, 0] == weights[mask, 1], "independent fair target")
    return weights


def native_word(weights, wire):
    keyed = []
    for (mask, label), count in weights.items():
        states = tuple(("0" if mask & (1 << bit) else "1",) for bit in range(3))
        keyed.append(((*states, (str(label),)), count))
    rows = tuple(sorted(keyed))
    data = wire["encode"](rows)
    require(wire["decode"](data) == rows and wire["encode"](wire["decode"](data)) == data, "wire bytes and positive counts")
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def check_table_family(n, rates, orders, wire):
    rules = monotone_rules(n)
    tables = [cell_table(rates, order) for _, order in orders]
    coordinates = [[sum(c for (mask, label), c in table.items() if label == 0 and selected(mask, rule))
                    for table in tables] for rule in rules]
    expected = {(i, j) for i, a in enumerate(rules) for j, b in enumerate(rules) if a & ~b == 0}

    def ordered(columns):
        return {(i, j) for i, a in enumerate(coordinates) for j, b in enumerate(coordinates)
                if all(a[h] <= b[h] for h in columns)}

    columns = tuple(range(len(tables)))
    require(ordered(columns) == expected, "logical and observed order")
    dropped = [len(ordered([i for i in columns if i != h]) - expected) for h in columns]
    require(all(dropped), "every omitted table loses a separation")
    for h, (middle, order) in enumerate(orders):
        principal = sum(1 << mask for mask in range(1 << n) if mask & middle == middle)
        rejecting = sum(1 << mask for mask in range(1 << n) if mask & ~middle)
        a, b = coordinates[rules.index(principal)], coordinates[rules.index(rejecting)]
        require([i for i in columns if a[i] > b[i]] == [h], "distinct lower-bound witnesses")
        for rule, by_table in zip(rules, coordinates):
            v = by_table[h]
            u = sum(value for (mask, _), value in tables[h].items() if selected(mask, rule))
            require(v > 0 and 2 * v == u, "signed target information is log one")
    scalar_sizes = {len(ordered([i]) - expected) for i in columns}
    equal_table = cell_table([(1, 2)] * n, list(range(n)))
    equal_weights = [sum(c for (mask, label), c in equal_table.items() if label == 0 and selected(mask, rule))
                     for rule in rules]
    equal_order = {(i, j) for i, a in enumerate(equal_weights) for j, b in enumerate(equal_weights) if a <= b}
    require(equal_order > expected and any((j, i) not in expected for i, j in expected), "equal marginal and reversed direction controls")
    return {
        "sources": n, "laws": len(tables), "rule_count": len(rules), "ordered_comparisons": len(rules) ** 2,
        "true": len(expected), "false": len(rules) ** 2 - len(expected),
        "occupied_cells_per_law": len(tables[0]), "observations_per_law": sum(tables[0].values()),
        "losses_after_dropping_a_law": dropped, "one_law_extra_comparisons": sorted(scalar_sizes),
        "all_half_extra_comparisons": len(equal_order - expected),
        "middle_sets_and_orders": orders,
        "three_source_words": [native_word(t, wire) for t in tables] if n == 3 else [],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wire", type=Path, help="the original three-source count-table wire.py")
    args = parser.parse_args()
    wire = runpy.run_path(str(args.wire))
    output = []
    for n in (2, 3, 4):
        rates = [(1, 2 ** (2 ** i)) for i in range(n)]
        output.append(check_table_family(n, rates, maximal_chains(n), wire))
    cyclic = [(1, [0, 1, 2]), (2, [1, 2, 0]), (4, [2, 0, 1])]
    report = {"dyadic_prefix": output, "three_source_9_10": check_table_family(
              3, [(9, 10), (1, 2), (1, 10)], cyclic, wire),
              "wire": hashlib.sha256(args.wire.read_bytes()).hexdigest()}
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
