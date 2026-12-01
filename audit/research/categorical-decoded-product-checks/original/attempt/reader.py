"""Calculate six sets of categorical shared-exclusions quantities from a small count table."""
from fractions import Fraction
from itertools import combinations
import json
import re
import sys

def require(condition):
    if not condition:
        raise ValueError("input outside the bounded reader")

def unique_names(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result

def get_observations(data):
    require(0 < len(data) <= 65536)
    obj = json.loads(data, object_pairs_hook=unique_names)
    require(isinstance(obj, dict) and set(obj) == {"rows","sources","definition_revision","schema","units"})
    require((json.dumps(obj, sort_keys=True, separators=(",",":"))+"\n").encode("ascii") == data)
    require(obj["schema"] == "pid-rs/categorical-sxpid3-count-table/v1")
    require(obj["definition_revision"] == "makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1")
    require(type(obj["sources"]) is int and obj["sources"] == 3 and obj["units"] == "nats")
    require(isinstance(obj["rows"],list) and 0 < len(obj["rows"]) <= 64)
    observations = []
    previous = None
    for record in obj["rows"]:
        require(isinstance(record,dict) and set(record) == {"count","source_states","target_state"})
        codes = record["source_states"]
        require(isinstance(codes,list) and len(codes) == 3)
        states = codes + [record["target_state"]]
        for state in states:
            require(isinstance(state,list) and 0 < len(state) <= 64)
            require(all(type(token) is str and re.fullmatch(r"[A-Za-z0-9._:-]{1,128}",token,re.ASCII) for token in state))
        key = tuple(tuple(state) for state in states)
        require(previous is None or previous < key)
        previous = key
        digits = record["count"]
        require(type(digits) is str and re.fullmatch(r"[1-9][0-9]{0,2}",digits,re.ASCII))
        multiplicity = int(digits)
        require(len(observations)+multiplicity <= 128)
        observations.extend([key]*multiplicity)
    return observations

def bit_code(group):
    return sum(2**i for i in group)

def source_rules():
    groups = [frozenset(g) for size in (1,2,3) for g in combinations(range(3),size)]
    groups.sort(key=bit_code)
    rules = []
    for size in range(1,len(groups)+1):
        for rule in combinations(groups,size):
            if all(not(a.issubset(b) or b.issubset(a)) for a,b in combinations(rule,2)):
                rules.append(rule)
    return rules

def below(candidate, node):
    return all(any(smaller <= larger for smaller in candidate) for larger in node)

def matches(observation, reference, rule):
    return any(all(observation[i] == reference[i] for i in group) for group in rule)

def calculate(observations):
    rules = source_rules()
    keys = ["+".join(f"{bit_code(g):02x}" for g in rule) for rule in rules]
    lower = [[j for j in range(len(rules)) if below(rules[j],rule)] for rule in rules]
    sorted_indices = sorted(range(len(rules)),key=lambda i:len(lower[i]))
    totals = [[[Fraction(1) for _ in rules] for channel in range(3)] for scope in range(2)]
    count = len(observations)
    for ref in observations:
        target_matches = [rec for rec in observations if rec[3] == ref[3]]
        local = []
        for rule in rules:
            marginal = sum(matches(rec,ref,rule) for rec in observations)
            joint = sum(matches(rec,ref,rule) for rec in target_matches)
            positive = Fraction(count,marginal)
            negative = Fraction(len(target_matches),joint)
            local.append((positive,negative,positive/negative))
        for channel in range(3):
            atoms = {}
            for i in sorted_indices:
                value = local[i][channel]
                for j in lower[i]:
                    if j != i:
                        value /= atoms[j]
                atoms[i] = value
                totals[0][channel][i] *= local[i][channel]
                totals[1][channel][i] *= value
    entries = []
    for s, scope in enumerate(("cumulative","atom")):
        for c, component in enumerate(("informative","misinformative","net")):
            for key, fraction in zip(keys,totals[s][c]):
                entries.append([f"{scope}.{component}.{key}",str(fraction.numerator),str(fraction.denominator)])
    return {"keys":keys,"total":count,"values":entries,
            "zeta":["".join("1" if j in indices else "0" for j in range(len(rules))) for indices in lower]}

try:
    word = sys.stdin.buffer.read(65537)
    result = calculate(get_observations(word))
except (ValueError,KeyError,TypeError,UnicodeError,RecursionError):
    sys.stderr.write("REJECT\n")
    sys.exit(2)
print(json.dumps(result,separators=(",",":")))
