"""Check the existing light atom from one event sum and a two-sided tolerance."""
from collections import Counter
from fractions import Fraction
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DENOMINATOR = 10**12
LIMIT = Fraction(1, 20)

spec = importlib.util.spec_from_file_location("recorded_prime_arithmetic", HERE / "audit.py")
prime = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prime)


def require(holds, message):
    if not holds:
        raise ValueError(message)


def within(bounds):
    lo, hi = (Fraction(v, DENOMINATOR) for v in bounds)
    if -LIMIT <= lo <= hi <= LIMIT:
        return True
    if lo <= hi < -LIMIT or LIMIT < lo <= hi:
        return False
    raise ValueError("The cell overlaps a tolerance endpoint or has invalid order.")


def event_product(counts, matches):
    """Return prime exponents of the signed redundancy product for one rule."""
    target_counts = Counter()
    for (x, a, b, t), weight in counts.items():
        target_counts[t] += weight
    total = sum(target_counts.values())
    exponents = Counter()
    for anchor, weight in counts.items():
        u = v = 0
        for row, c in counts.items():
            if matches(anchor, row):
                u += c
                if anchor[3] == row[3]:
                    v += c
        require(0 < weight <= v <= u <= total, "A supported anchor disappeared.")
        prime.add(exponents, prime.exp_ratio(total*v, u*target_counts[anchor[3]]), weight)
    return exponents


def negated(exponents):
    return Counter({p:-v for p, v in exponents.items()})


def check_period(period, training, later, originals, measured, products):
    counts = {}
    for i, (earlier, after) in enumerate(zip(training, later, strict=True)):
        for t, (e, l) in enumerate(zip(earlier, after, strict=True)):
            c = e+l if period == "whole" else l
            if c:
                counts[(i >> 2, (i >> 1) & 1, i & 1, t)] = c
    total = sum(counts.values())
    require(total == originals[period]["rows"], "Source count differs.")
    matches_x = lambda anchor, row: anchor[0] == row[0]
    def matches_lower(anchor, row):
        return matches_x(anchor,row) or anchor[1:3] == row[1:3]
    retained = event_product(counts, matches_x)
    lower = event_product(counts, matches_lower)
    old = prime.quotient(retained, lower)
    after = retained
    change = negated(lower)
    result = [prime.interval(e, total) for e in (old,after,change)]
    require(result == measured[period]["nodes"]["X"], "Direct singleton intervals differ.")
    exact = products[period]["before_after_change"]["X"]
    for e, seen in zip((old,after,change),exact,strict=True):
        require(e == Counter({int(k):v for k,v in seen.items()}), "Stored prime exponents differ.")
    # Replacing the OR between the two branches by AND picks one different event.
    wrong = event_product(counts, lambda x,y: x[:3] == y[:3])
    require(wrong != lower, "The measured data did not distinguish the erroneous conjunction.")
    require(negated(change) != change, "The measured change did not distinguish reversed subtraction.")
    changes = {"first shared":originals[period]["A_or_B"],
               "second shared":originals[period]["X_or_A_or_B"],
               "light alone":result[2]}
    passes = {key:within(z) for key,z in changes.items()}
    require(not passes["light alone"] and result[2][1]<0, "A two-sided failure must be a signed increase here.")
    require(Fraction(result[2][1],DENOMINATOR)<LIMIT, "The incorrect upper-only check should accept this witness.")
    return {"rows":total,"light_atom_before_after_before_minus_after":result,
            "signed_changes":changes,"within_one_twentieth_nat":passes,
            "wrong_AND_event_rejected":True,"reversed_difference_rejected":True,
            "upper_only_test_falsely_accepts_light":True}


def main():
    def read(name):
        return json.loads((HERE/name).read_bytes())
    originals, measured, products = (read(n) for n in ("RESULT.json","DETAILS.json","EXACT-PRODUCTS.json"))
    forecast = originals["forecasts"]["light_motion"]
    require(originals["denominator"]==DENOMINATOR, "Interval scale differs.")
    require(within([-50_000_000_000]*2) and within([50_000_000_000]*2),
            "Equality at each end belongs to the closed tolerance.")
    out = {key:check_period(key,forecast["train_counts"],forecast["later_counts"],
                            originals,measured,products) for key in ("whole","later")}
    for key, want in (("whole",(True,False)),("later",(True,True))):
        actual = out[key]["within_one_twentieth_nat"]
        require((actual["first shared"],actual["second shared"])==want,"The two shared positions changed.")
    out.update(interval_denominator=DENOMINATOR,tolerance_nats="1/20",sense="old minus after setting both PIR bits to zero")
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
