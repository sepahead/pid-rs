"""Use increasing truth tables and exact cell counts for independent categorical experiments."""
from itertools import product
import json


def bit(value, index):
    return (value >> index) & 1


def eligible(rule):
    if bit(rule,0) or not bit(rule,7):
        return False
    for mask in range(8):
        for other in range(8):
            if mask & other == mask and bit(rule,mask) > bit(rule,other):
                return False
    return True


def count(table, rules):
    targets = sorted({t for p,t in table})
    total = sum(table.values())
    separate = [[sum(c for (p,t),c in table.items() if bit(p,i) == v) for v in (0,1)] for i in range(3)]
    target = [sum(c for (p,t),c in table.items() if t == label) for label in targets]
    source = [sum(table.get((p,t),0) for t in targets) for p in range(8)]
    source_target = all(table.get((p,t),0)*total == source[p]*target[j]
                        for p in range(8) for j,t in enumerate(targets))
    factors_four = all(table.get((p,t),0)*total**3 ==
                       separate[0][bit(p,0)]*separate[1][bit(p,1)]*separate[2][bit(p,2)]*target[j]
                       for p in range(8) for j,t in enumerate(targets))
    pairwise=[]
    for i in range(3):
        ok=all(sum(c for (p,s),c in table.items() if s==t and bit(p,i)==v)*total
               == separate[i][v]*target[j] for j,t in enumerate(targets) for v in (0,1))
        pairwise.append(ok)
    profiles={f:tuple(sum(table.get((p,t),0) for p in range(8) if bit(f,p)) for t in targets)
              for f in rules}
    comparisons={(f,g) for f in rules for g in rules if all(a<=b for a,b in zip(profiles[f],profiles[g],strict=True))}
    truth={(f,g) for f in rules for g in rules if f & ~g == 0}
    all_zero_by_target=[all(total*row[j]==sum(row)*target[j] for row in profiles.values()) for j in range(len(targets))]
    singleton=[sum(1<<p for p in range(8) if bit(p,i)) for i in range(3)]
    summary={"N":total,"cells":len(table),"factors_into_four":factors_four,
             "separate_target_source_independences":pairwise,"source_target_factorizes":source_target,
             "incomparabilities_lost":len(comparisons-truth),"all_signed_zero":all(all_zero_by_target),
             "all_zero_by_target":all_zero_by_target,"singleton_counts":[profiles[r] for r in singleton],
             "full_counts":profiles[1<<7],
             "target_lowest_positive_event_weight":min(min(row) for row in profiles.values())}
    return summary,comparisons


def main():
    rules=[r for r in range(256) if eligible(r)]
    logical={(f,g) for f in rules for g in rules if f & ~g == 0}
    common=set(product(rules,rules))
    singles=[]
    for pattern in range(1,7):
        table={(p,t):7**(3-(pattern^p).bit_count()) for p in range(8) for t in ("a","b")}
        report,comparisons=count(table,rules)
        common.intersection_update(comparisons)
        report["favored_pattern"]=pattern
        singles.append(report)
    xor={(p,t):3 if (bit(p,0)^bit(p,1))==t else 1 for p in range(8) for t in (0,1)}
    partial={(p,t):c for p,weights in ((7,(2,3,1)),(6,(2,1,3))) for t,c in zip(("a","b","c"),weights,strict=True)}
    result={"rules":len(rules),"logical_true":len(logical),"logical_false":len(rules)**2-len(logical),
            "all_four_independent":singles,"simultaneous_wrong_pairs":len(common^logical),
            "noisy_xor":count(xor,rules)[0],"one_neutral_target":count(partial,rules)[0]}
    print(json.dumps(result,sort_keys=True,indent=2))

if __name__=="__main__":
    main()
