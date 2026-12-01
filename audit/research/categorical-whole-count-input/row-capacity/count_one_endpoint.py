"""Read the original encoder and decoder at the count-one byte threshold."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path


SIZE_LIMIT = 4_194_304
TOTAL_LIMIT = (1 << 8192) - 1


def shorten_preserving_keys(table, reduction):
    """Shorten tail tokens of the first source while preserving each ordering key."""
    rows = []
    for key, count in table:
        first = list(key[0])
        for index in range(1, len(first)):
            shortening = min(reduction, len(first[index]) - 1)
            first[index] = first[index][:len(first[index]) - shortening]
            reduction -= shortening
        rows.append(((tuple(first), *key[1:]), count))
    if reduction:
        raise ValueError("insufficient variable token bytes")
    return tuple(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("wire", type=Path)
    parser.add_argument("original_sha256")
    args = parser.parse_args()
    source = args.wire.read_bytes()
    if sha256(source).hexdigest() != args.original_sha256:
        raise ValueError("original source changed")

    helper = run_path(str(Path(__file__).with_name("endpoint_rows.py")))
    digit_bounds = run_path(str(Path(__file__).with_name("count_envelopes.py")))
    wire = run_path(str(args.wire))
    table = helper["state_table"]
    observe = helper["observe"]
    examples = [observe(wire, "unit-counts-124-maximal", table(124, 1, 0), 4_165_452, True)]
    base = table(125, 1, 0)
    for difference in (-1, 0, 1):
        reduced = shorten_preserving_keys(base, 4_199_043 - SIZE_LIMIT - difference)
        examples.append(observe(wire, f"unit-counts-125-{difference}", reduced,
                                SIZE_LIMIT + difference, difference <= 0))

    for rows, expected, admitted in ((116, 4_182_540, True), (117, 4_218_594, False)):
        total_digits = digit_bounds["exact_digit_budget"](rows)
        digits, extra = divmod(total_digits, rows)
        values = table(rows, digits, extra)
        if sum(n for _, n in values) > TOTAL_LIMIT:
            raise ValueError("count-width precondition")
        examples.append(observe(wire, f"maximal-global-digits-{rows}", values,
                                expected, admitted))

    print(json.dumps({"original_wire_sha256": args.original_sha256,
                      "first_possible_rows_with_unit_counts": 125,
                      "profiles": examples}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
