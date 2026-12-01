"""Count all fixed-row label assignments and the chance of observing all nine original keys."""
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb, factorial
from pathlib import Path
import argparse
import json

def require(test, message):
    if not test:
        raise ValueError(message)

def count_assignments(source):
    data = source.read_bytes()
    require(sha256(data).hexdigest() == "56078de1c0d8a693c2e109e4df342e2110f235e361078d513edba8a393144849", "original nine records")
    records = json.loads(data)["rows"]
    labels = [int(row["target_state"][0])-1 for row in records]
    matches = [sum(2**i for i, state in enumerate(row["source_states"]) if state == ["0"]) for row in records]
    require(len(matches) == 9 and all(row["count"] == "1" for row in records), "unit counts")
    full_rows = [i for i, match in enumerate(matches) if match == 7]
    require(len(full_rows) == 3, "three common-source rows")
    rules = []
    for table in range(256):
        predicate = tuple((table >> i) & 1 for i in range(8))
        increasing = all(predicate[i] <= predicate[j] for i in range(8) for j in range(8) if (i & j) == i)
        if increasing and not predicate[0] and predicate[7]:
            rules.append(predicate)
    # Each bit represents one ordered rule pair. Intersect the three
    # per-target relations to obtain the componentwise comparison.
    def relation(values):
        return sum(1 << (i*len(rules)+j)
                   for i,a in enumerate(values) for j,b in enumerate(values) if a <= b)
    true = sum(1 << (i*len(rules)+j) for i,f in enumerate(rules) for j,g in enumerate(rules)
               if all(a<=b for a,b in zip(f,g,strict=True)))
    require(len(rules)==18 and true.bit_count()==129, "Boolean order")
    at = []
    for mask in range(1<<len(records)):
        cs = [sum(f[m] for i,m in enumerate(matches) if mask & (1<<i)) for f in rules]
        at.append(relation(cs))
    counts = [0]*(len(records)+1)
    all_rows = (1<<len(records))-1
    for assigned in product(range(3),repeat=len(records)):
        if len({assigned[i] for i in full_rows}) != 3:
            continue
        masks = [0,0,0]
        for i,t in enumerate(assigned):
            masks[t] |= 1<<i
        require((masks[0]|masks[1]|masks[2])==all_rows, "row partition")
        if (at[masks[0]] & at[masks[1]] & at[masks[2]]) == true:
            h = sum(x!=y for x,y in zip(labels,assigned,strict=True))
            counts[h] += 1
    return counts

def probability(counts, replacement):
    original = 1-2*replacement/3
    other = replacement/3
    return sum(n*original**(9-i)*other**i for i,n in enumerate(counts))

def iid_coverage():
    # ways[k] counts ordered sequences containing exactly k of the keys.
    ways = [1]+[0]*9
    rows = []
    for m in range(81):
        all_nine = sum((-1)**j * comb(9,j) * (9-j)**m for j in range(10))
        require(sum(ways)==9**m and ways[9]==all_nine,"two different occupancy counts")
        prob = Fraction(all_nine,9**m)
        rows.append(prob)
        nxt = [k*ways[k] for k in range(10)]
        for k in range(9):
            nxt[k+1] += (9-k)*ways[k]
        ways = nxt
    require(rows[9]==Fraction(factorial(9),9**9) and all(a<=b for a,b in zip(rows,rows[1:])),"nine draws and monotonicity")
    firsts = {}
    for percent in (90,95,99):
        threshold = Fraction(percent,100)
        m = next(m for m,value in enumerate(rows) if value>=threshold)
        require(rows[m-1]<threshold<=rows[m],"first sample size")
        firsts[str(percent)] = dict(draws=m,before=str(rows[m-1]),at=str(rows[m]))
    return dict(complete_sequences_at_m9=factorial(9),all_sequences_at_m9=9**9,probability_at_m9=str(rows[9]),first_percent=firsts)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",type=Path,default=Path(__file__).with_name("nine-rows.json"))
    args=parser.parse_args()
    counts=count_assignments(args.input)
    fixed = {str(e):str(probability(counts,e)) for e in [Fraction(0),Fraction(1,2),Fraction(3,5),Fraction(3,4),Fraction(1)]}
    out=dict(label_assignments=3**9,pass_assignments=sum(counts),by_changed_label_count=counts,fixed_row_probabilities=fixed,independent_sample=iid_coverage())
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__ == "__main__":
    main()
