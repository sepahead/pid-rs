"""Recover exact file limits for the original categorical count wire profile."""
from hashlib import sha256
import argparse, json, runpy
from pathlib import Path


def check(condition, note):
    if not condition:
        raise ValueError(note)


def serialized(wire, table):
    value = {
        'definition_revision': wire['DEFINITION'], 'rows': [
            {'count': str(n), 'source_states': key[:3], 'target_state': key[3]}
            for key, n in table
        ], 'schema': wire['SCHEMA'], 'sources': 3, 'units': 'nats',
    }
    return json.dumps(value, ensure_ascii=True, separators=(',', ':'), sort_keys=True).encode('ascii') + b'\n'


def state_table(r, digits, larger):
    token = 'Z' * 128
    state = (token,) * 64
    rows = []
    for j in range(r):
        first = (str(j).zfill(3).ljust(128, 'A'),) + (token,) * 63
        rows.append(((first, state, state, state), 10 ** (digits - 1 + int(j < larger))))
    return tuple(rows)


def observe(wire, label, table, expected_size, accepted):
    raw = serialized(wire, table)
    check(len(raw) == expected_size, label + ' file size')
    def result(function, argument, expected):
        try:
            actual = function(argument)
        except ValueError as error:
            check(not accepted, label + ' unexpectedly refused: ' + str(error))
            return 'ValueError: ' + str(error)
        check(accepted and actual == expected, label + ' incorrect acceptance')
        return 'exact return'
    return {
        'name': label, 'rows': len(table), 'bytes': len(raw), 'sha256': sha256(raw).hexdigest(),
        'total_bits': sum(int(n) for _, n in table).bit_length(),
        'encode': result(wire['encode'], table, raw), 'decode': result(wire['decode'], raw, table),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('wire', type=Path)
    parser.add_argument('expected_source_sha256')
    arg = parser.parse_args()
    check(sha256(arg.wire.read_bytes()).hexdigest() == arg.expected_source_sha256, 'original wire identity')
    wire = runpy.run_path(str(arg.wire)); cap = 4_194_304
    basic = ((('A',), ('B',), ('C',), ('T',)), 1)
    maximal = state_table(1, 1, 0)[0][0], (1 << 8192) - 1
    check(len(str(maximal[1])) == 2_467, 'effective maximum digit length')
    samples = [observe(wire, 'smallest-complete-file', (basic,), 239, True),
               observe(wire, 'largest-one-row', (maximal,), 36_225, True)]
    for delta in (-1, 0, 1):
        rows = state_table(117, 2_257, 37 + delta)
        check(sum(n for _, n in rows) < (1 << 8192), 'positive total within input policy')
        samples.append(observe(wire, 'first-possible-row-count-' + str(delta), rows, cap + delta, delta <= 0))
    lower = 168 + 116 * (1 + 36_056)
    check(lower == 4_182_780 < cap, '116-row conservative upper bound')
    print(json.dumps({'source_sha256':arg.expected_source_sha256, 'min_row_bytes':70,
        'exact_max_row_bytes':36_056, 'fixed_file_bytes_before_rows_and_row_commas':169,
        'upper_bound_at_116_rows':lower, 'first_number_of_occupied_rows_at_four_MiB':117,
        'assumptions':'All four label states have at most 64 tokens of at most 128 bytes; positive counts total less than 2^8192; keys strictly sorted; exact original three-source fixed word. The maximum byte count is independent of the numerical-certificate field.', 'examples':samples}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
