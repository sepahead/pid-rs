"""Recompute a sharp three-target sample for the original categorical rule registry."""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path
import re
import runpy


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def key(sources, target):
    return tuple((symbol,) for symbol in (*sources, target))


def make_rows(assignment, counts=None):
    """One common source anchor at each label; six proper agreement patterns."""
    labels = ('a', 'b', 'c')
    weighted = [(key('000', label), 1) for label in labels]
    for mask, target_index in enumerate(assignment, 1):
        if target_index is None:
            continue
        readings = tuple('0' if mask & (1 << axis) else '1' for axis in range(3))
        weight = counts[mask - 1] if counts is not None else 1
        weighted.append((key(readings, labels[target_index]), weight))
    return tuple(sorted(weighted))


def family_events(families):
    # Each set contains those agreement masks that pass the specified family.
    return tuple(frozenset(p for p in range(8) if any(all(not (m >> axis & 1) or p >> axis & 1
                                                            for axis in range(3)) for m in family))
                 for family in families)


def matrix(vectors):
    return tuple(tuple(all(x <= y for x, y in zip(a, b)) for b in vectors) for a in vectors)


def differences(actual, expected):
    return [(i, j) for i, row in enumerate(actual)
            for j, value in enumerate(row) if value != expected[i][j]]


def signatures(assignment, events):
    return tuple(tuple(1 + sum(target == k and mask in event for mask, target in enumerate(assignment, 1))
                       for k in range(3)) for event in events)


def observed(rows, families, oracle):
    output = []
    for family in families:
        one = []
        for label in ('a', 'b', 'c'):
            query = key('000', label)
            value = tuple(oracle['concrete'](rows, query, family))
            check(value == tuple(oracle['direct'](rows, query, family)), 'source vs occurrence')
            one.append(value)
        output.append(one)
    return output


def main():
    args = ArgumentParser()
    args.add_argument('contract', type=Path, help='unmodified counted-event stock/contract directory')
    args.add_argument('--word', type=Path, help='optional output for the canonical nine-row file')
    opt = args.parse_args()
    holder = opt.contract
    inputs = {
        'original/specification/conventions.md': '2d14bea9d6f0a2d07493ddaf7d89a130f4ad62680319cb9efba465590c2250c7',
        'original/wire.py': 'de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608',
        'original/arithmetic.py': 'b8e01525e86297b370b845c0d63be5a21b1bcccc702c9d172a9af3664cc9f6e2',
        'EventModel.lean': 'ec9a10a545bdb56fe1c7d5cadd227fe5501903ca3906808a47b22b003f2fa7e7',
        'reference.py': 'd5cba9a8686562669e64a13196e4613f26dc43cab39d4c275ba367c3270b2a3f',
    }
    for name, expected in inputs.items():
        check(digest((holder / name).read_bytes()) == expected, name)
    spec = (holder / 'original/specification/conventions.md').read_text()
    lines = re.findall(r'^\| (\d+) \| \x60([0-9a-f+]+)\x60 \| \x60([01]{18})\x60 \|$', spec, re.M)
    check([int(i) for i, _, _ in lines] == list(range(18)), '18 original ordered entries')
    keys = [name for _, name, _ in lines]
    families = tuple(tuple(int(mask, 16) for mask in name.split('+')) for name in keys)
    target = tuple(tuple(bit == '1' for bit in bits) for _, _, bits in lines)
    formal = (holder / 'EventModel.lean').read_text()
    masks = dict((name, int(number)) for name, number in re.findall(r'\| \.(s[123]+) => ([1-7])$', formal, re.M))
    section = formal.split('def registry : List (List Mask) :=', 1)[1].split('def readCounts', 1)[0]
    typed = tuple(tuple(masks[name] for name in re.findall(r'\.(s[123]+)', text))
                  for text in re.findall(r'\[([.a-z0-9,]+)\]', section))
    check(typed == families, 'actual seven constructor codes and 18 typed nodes')
    oracle = runpy.run_path(str(holder/'reference.py'))
    wire = runpy.run_path(str(holder/'original/wire.py'))
    arithmetic = runpy.run_path(str(holder/'original/arithmetic.py'))
    native_keys, native_zeta, _ = arithmetic['lattice']()
    check(families == oracle['FAMILIES'] == native_keys, 'original keyed registry')
    check(native_zeta == target, 'original zeta orientation')
    events = family_events(families)
    check(tuple(tuple(a <= b for b in events) for a in events) == target, 'all Boolean truth sets')
    # Mask order 1,2,3,4,5,6; target 0 has 1⊂3, target 1 has 2⊂6, target 2 has 4⊂5.
    assignment = (0, 1, 0, 2, 2, 1)
    rows = make_rows(assignment)
    word = wire['encode'](rows)
    decoded = wire['decode'](word)
    check(rows == decoded and wire['encode'](decoded) == word, 'exact original byte return')
    typed_rows, total, _ = arithmetic['typed_rows'](json.loads(word)['rows'])
    check(tuple(typed_rows) == rows and total == 9, 'original typed arithmetic intake')
    output = observed(rows, families, oracle)
    sig = tuple(tuple(q[3] for q in row) for row in output)
    check(sig == signatures(assignment, events) and matrix(sig) == target, '54 joint counts decide all 324')
    check(all(q[0] == 9 and q[2] == 3 and q[3] in (1, 2, 3) for row in output for q in row), 'target cells')
    check(len({k[:3] for k, _ in rows})==7 and len(rows)==9, 'occupied source and joint supports')
    single = wire['encode'](((key('000', 'a'), 1),))
    two = wire['encode'](((key('000', 'a'), 1), (key('000', 'b'), 1)))
    offset = 2*len(single)-len(two)
    step = len(two)-len(single)
    check((offset, step, len(word)) == (168, 71, 807), 'minimum-byte syntax for one-token unit rows')
    if opt.word:
        if opt.word.exists():
            check(opt.word.read_bytes() == word, 'prior exact word')
        else:
            opt.word.write_bytes(word)
    controls = {}
    for m in range(1, 7):
        without = list(assignment)
        without[m-1] = None
        bad = differences(matrix(signatures(without, events)), target)
        filters = frozenset(p for p in range(8) if (m & p) == m)
        i = events.index(filters)
        j = events.index(filters - {m})
        check((i, j) in bad, ('indispensable', m))
        controls['omit-pattern-'+str(m)] = dict(violations=len(bad), lost_pair=[keys[i],keys[j]])
    for k in range(3):
        vectors = tuple(tuple(x for j,x in enumerate(s) if j != k) for s in sig)
        bad = differences(matrix(vectors), target)
        check(bool(bad), ('dropped target', k))
        controls['omit-target-'+str(k)] = dict(violations=len(bad), example=[keys[t] for t in bad[0]])
    for name, wrong in [
        ('ignore-target',matrix(tuple(tuple(q[1] for q in row) for row in output))),
        ('transpose-original',tuple(zip(*target))),
    ]:
        bad = differences(wrong, target)
        check(bool(bad), name)
        controls[name] = dict(violations=len(bad), example=[keys[t] for t in bad[0]])
    check(matrix(tuple(tuple(q[3] for q in row) for row in observed(make_rows(assignment,(11,3,7,5,2,9)),families,oracle)))==target,
          'changed positive weights')
    # A simultaneous permutation of coordinates and rule masks preserves the labelled result.
    for perm in permutations(range(3)):
        permrows = tuple(sorted((tuple(k[j] for j in perm)+(k[3],),n) for k,n in rows))
        permfamilies = tuple(tuple(sum(1<<p for p,old in enumerate(perm) if m&(1<<old)) for m in fam) for fam in families)
        check(observed(permrows,permfamilies,oracle)==output, ('source permutation',perm))
    valid=[]; complete=sha256()
    for coloring in product(range(3),repeat=6):
        ok=matrix(signatures(coloring,events))==target
        by_target=[{m for m,k in enumerate(coloring,1) if k==i} for i in range(3)]
        chains=all(len(g)==2 and all((a & b) in (a,b) for a,b in combinations(g,2)) for g in by_target)
        check(ok==chains,('minimal-shape chain criterion',coloring))
        complete.update(bytes((*coloring,int(ok))))
        if ok:valid.append(coloring)
    check(len(valid)==12, 'two perfect matchings, six target labellings')
    summary=dict(source=inputs,canonical_word=dict(length=len(word),sha256=digest(word),unit_counts=9,occupied_keys=9,
        source_vectors=7,target_labels=['a','b','c'],minimum_row_bytes=step,fixed_wire_bytes=offset),
        rows=[[''.join(a[0] for a in k),n] for k,n in rows],
        signatures={key_:s for key_,s in zip(keys,sig)}, all_four_counts={key_:c for key_,c in zip(keys,output)},
        tested_pairs=324,true_pairs=sum(map(sum,target)),false_pairs=324-sum(map(sum,target)),panels_of_six_proper_patterns=729,
        admissible_three_target_assignments=valid,rejected_assignments=729-len(valid),ordered_assignment_census_sha256=complete.hexdigest(),
        changed_weight_and_source_permutations_pass=7,negative_controls=controls)
    print(json.dumps(summary,indent=2,sort_keys=True))


if __name__=='__main__':
    main()
