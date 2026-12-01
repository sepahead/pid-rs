"""Read two original nine-row words and all breakpoints of the uniform replacement channel."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

def require(condition, reason):
    if not condition:
        raise ValueError(reason)

def eligible():
    patterns = range(8)
    rules = []
    for choices in product((0, 1), repeat=6):
        values = (0, *choices, 1)
        if all(values[a] <= values[b] for a in patterns for b in patterns if a & b == a):
            rules.append(values)
    require(len(rules) == 18, 'all monotone nonconstant source rules')
    return rules

def bind_counts(rows, rules):
    labels = sorted({label for _, label in rows})
    return [tuple(sum(rule[mask] for mask, target in rows if target == label)
                  for label in labels) for rule in rules]

def compare(raw):
    rows = []
    for item in json.loads(raw)['rows']:
        states = item['source_states']
        require(len(states) == 3 and all(x in (['0'], ['1']) for x in states), 'three binary coordinates')
        mask = sum((1 << i) for i, state in enumerate(states) if state == ['0'])
        require(item['count'] == '1' and len(item['target_state']) == 1, 'unit count and scalar label')
        rows.append((mask, item['target_state'][0]))
    target_counts = Counter(target for _, target in rows)
    require(len(rows)==9 and len(target_counts)==3 and set(target_counts.values())=={3}, 'target marginal')
    rules = eligible()
    exact = {(i,j) for i,a in enumerate(rules) for j,b in enumerate(rules)
             if all(u<=v for u,v in zip(a,b))}
    vectors = bind_counts(rows,rules)
    def numerical(vec):
        return {(i,j) for i,a in enumerate(vec) for j,b in enumerate(vec)
                if all(u<=v for u,v in zip(a,b))}
    require(exact == numerical(vectors) and len(exact)==129, 'original faithful table')
    candidates = Counter()
    worst = []
    for i, a in enumerate(vectors):
        for j, b in enumerate(vectors):
            if (i,j) in exact:
                continue
            diff = tuple(u-v for u,v in zip(a,b))
            m, total = max(diff), sum(diff)
            require(m>=1 and total>=-2, 'inclusion failure bound')
            if total <= 0:
                rate=Fraction(3*m,3*m-total)
                candidates[rate] += 1
                if rate == Fraction(3,5):
                    worst.append([a,b])
    breakpoints = sorted(set(candidates) | {Fraction(0),Fraction(1)})
    points = sorted(set(breakpoints)|{(left+right)/2 for left,right in zip(breakpoints,breakpoints[1:])})
    tests={}
    for rate in points:
        new = [tuple((1-rate)*entry + rate*sum(a)/3 for entry in a) for a in vectors]
        got=numerical(new)
        require(exact <= got, 'true inclusion every rate')
        disagreement=len(got-exact)
        require(disagreement==sum(count for r,count in candidates.items() if r<=rate), 'all evaluated breakpoints')
        tests[str(rate)]=disagreement
    require(min(candidates)==Fraction(3,5) and [(3,1,2),(2,3,3)] in worst, 'sharp pair')
    first = min(target_counts)
    assigned=[(mask,label if mask==7 else first) for mask,label in rows]
    wrong = numerical(bind_counts(assigned,rules)) - exact
    require(wrong and len(set(t for m,t in assigned if m==7))==3, 'failure while all required queries stay occupied')
    return {'rows':9,'logical_true':len(exact),'logical_false':324-len(exact),'first_missed':'3/5',
            'breakpoint_multiplicities':{str(k):candidates[k] for k in sorted(candidates)},
            'errors_at_exact_rates':tests, 'sharp_integer_vector_pairs':worst,
            'realized_single_target_for_all_proper_rows_false_positives':len(wrong)}

if __name__=='__main__':
    config=json.loads(Path(__file__).with_name('NUMERICAL-FIRST.json').read_bytes())
    require(len(sys.argv)==3,'two original files')
    observed={}
    for arg, expected in zip(sys.argv[1:],config['inputs']):
        raw=Path(arg).read_bytes(); require(sha256(raw).hexdigest()==expected,'observed source identity')
        observed[expected]=compare(raw)
    require(len(set(json.dumps(v,sort_keys=True) for v in observed.values()))==1,'both earlier tables')
    print(json.dumps(observed,sort_keys=True,indent=2))
