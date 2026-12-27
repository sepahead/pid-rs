"""Numerical checks of the fault-tolerance reading of MGW shared exclusions.

Every probability is an exact rational. Logarithms are binary64 and used only for the
information values; the validity bound is checked in exact rational arithmetic. Fixed seed.

Checks:
  C1  For random laws with 2-4 sources, the averaged net cumulative of the threshold antichain
      alpha_f equals H(T) - E[-log q_f(T|S)], computed from the Hamming ball, and equals the sum
      of the atoms in the down-set of alpha_f (dense zeta solve).
  C2  I(S;T), computed directly as sum p log p(s,t)/(p(s)p(t)), equals the top-node cumulative;
      and I(S;T) minus the alpha_f cumulative equals the sum of the atoms not below alpha_f.
      The atoms come from the zeta solve, so the second part also checks the solve.
  C3  Validity: for every supported (s', t) and every report r within Hamming distance f of s',
      q_f(t | r) >= p(s', t), exactly.
  C4  The informative component E[-log p(ball_f(S))] never increases with f.
  C5  Exact profiles of two small examples (three-bit parity; a copied target with a duplicated
      noise pair), printed as rational ratios.
The script rejects failed and incomplete C1-C5 checks. The floating tolerance is 1e-12 nats.
The full report roster and example ratios are checked exactly.
"""
from collections import Counter
import hashlib
import itertools
import json
import math
import random
import sys
from fractions import Fraction

import numpy as np

TOLERANCE = 1e-12


def antichains(n):
    subs = [frozenset(c) for r in range(1, n + 1) for c in itertools.combinations(range(n), r)]
    out = []
    for r in range(1, len(subs) + 1):
        for combo in itertools.combinations(subs, r):
            if all(not (a < b or b < a) for a, b in itertools.combinations(combo, 2)):
                out.append(frozenset(combo))
    return out


def leq(a, b):
    return all(any(x <= y for x in a) for y in b)


def random_law(alphabet, support_probability):
    cells = list(itertools.product(*[range(k) for k in alphabet]))
    weights = {c: random.randint(1, 1000) ** random.choice([1, 2, 3])
               for c in cells if random.random() < support_probability}
    if not weights:
        weights[cells[0]] = 1
    total = sum(weights.values())
    return {c: Fraction(w, total) for c, w in weights.items()}


def net_cumulative(law, n, alpha):
    pt = {}
    for z, q in law.items():
        pt[z[n]] = pt.get(z[n], 0) + q
    total = 0.0
    for z, q in law.items():
        s, t = z[:n], z[n]
        pa = sum(w for y, w in law.items() if any(all(y[i] == s[i] for i in a) for a in alpha))
        pta = sum(w for y, w in law.items()
                  if y[n] == t and any(all(y[i] == s[i] for i in a) for a in alpha))
        total += float(q) * math.log(pta / (pt[t] * pa))
    return total


def ball(law, n, s, f):
    return [y for y in law if sum(y[i] != s[i] for i in range(n)) <= f]


def hamming_gain(law, n, f):
    pt = {}
    for z, q in law.items():
        pt[z[n]] = pt.get(z[n], 0) + q
    h_t = -sum(float(q) * math.log(q) for q in pt.values())
    loss = 0.0
    for z, q in law.items():
        members = ball(law, n, z[:n], f)
        pb = sum(law[y] for y in members)
        pbt = sum(law[y] for y in members if y[n] == z[n])
        loss += float(q) * -math.log(pbt / pb)
    return h_t - loss


def informative(law, n, f):
    return sum(float(q) * -math.log(sum(law[y] for y in ball(law, n, z[:n], f)))
               for z, q in law.items())


def require(valid, problem):
    if not valid:
        raise ValueError(problem)


def finite(number, name):
    require(isinstance(number, (float, np.floating)) and math.isfinite(number),
            f"nonfinite or invalid {name}")
    return number


def membership(alpha, n):
    """Truth set on all possible subsets of matching coordinates."""
    masks = tuple(sum(1 << i for i in a) for a in alpha)
    require(masks and all(0 < m < 1 << n for m in masks), "antichain domain")
    require(all(u & v not in (u, v) for u, v in itertools.combinations(masks, 2)),
            "antichain containment")
    return frozenset(r for r in range(1 << n) if any(m & r == m for m in masks))


def check_solution(n, acs, zeta, cumulative, atoms):
    size = {2: 4, 3: 18, 4: 166}[n]
    require(len(acs) == size, "missing antichain")
    truth = [membership(a, n) for a in acs]
    require(len(set(truth)) == size, "duplicate antichain")
    for data, shape, name in ((zeta, (size, size), "order"), (cumulative, (size,), "means"),
                              (atoms, (size,), "atoms")):
        require(type(data) is np.ndarray and data.dtype == np.float64 and data.shape == shape,
                f"shape or type of {name}")
        require(np.isfinite(data).all(), f"nonfinite {name}")
    for i, events in enumerate(truth):
        row = tuple(events <= e for e in truth)
        require(np.array_equal(zeta[i], row), "order disagrees with event inclusion")
        reconstructed = math.fsum(atoms[j] for j in range(size) if row[j])
        residual = finite(abs(reconstructed - cumulative[i]), "node residual")
        require(residual <= TOLERANCE, "node reconstruction")


def reverse_balls(law, alphabet, f):
    """Free all values at each f-subset. This includes fewer than f changes."""
    n = len(alphabet) - 1
    expected = {}
    for z in law:
        for free in itertools.combinations(range(n), f):
            columns = [range(k) if i in free else (z[i],)
                       for i, k in enumerate(alphabet[:-1])]
            for r in itertools.product(*columns):
                expected.setdefault(r, set()).add(z)
    return expected


def checked_ball(law, members, expected, target):
    require(set(members) == expected and len(members) == len(expected), "ball membership")
    pb = sum(law[y] for y in members)
    pbt = sum(law[y] for y in members if y[-1] == target)
    require(type(pb) is Fraction and type(pbt) is Fraction and 0 < pbt <= pb <= 1,
            "rational masses")
    return pb, pbt


def record_input(hasher, case, alphabet, law):
    require(law and all(type(p) is Fraction and 0 < p <= 1 for p in law.values())
            and sum(law.values()) == 1, "input distribution")
    payload = [case, alphabet, [[*z, p.numerator, p.denominator] for z, p in sorted(law.items())]]
    hasher.update(json.dumps(payload, separators=(",", ":")).encode("ascii") + b"\n")


def coverage(counters, hasher):
    require(counters == {2: 107, 3: 89, 4: 104, "nodes": 19294, "states": 11821,
                         "reports": 613270, "budgets": 897, "neighbours": 597},
            "incomplete check roster")
    require(hasher.hexdigest() ==
            "a4e46b5eaa44d1bb365fbca89146271f33e7221bc10759fdb0ecc7eeb1d02a66",
            "changed seeded laws")



def main():
    random.seed(7)
    hasher = hashlib.sha256()
    counters = Counter()
    examples = check_examples()
    worst_identity = 0.0
    worst_cost = 0.0
    worst_top = 0.0
    violations = []
    for case in range(300):
        n = random.choice([2, 3, 4])
        alphabet = [random.choice([2, 3]) for _ in range(n)] + [random.choice([2, 3])]
        law = random_law(alphabet, 0.75)
        record_input(hasher, case, alphabet, law)
        counters[n] += 1
        counters["states"] += len(law)
        acs = antichains(n)
        zeta = np.array([[1.0 if leq(b, a) else 0.0 for b in acs] for a in acs])
        cumulative = np.array([net_cumulative(law, n, a) for a in acs])
        atoms = np.linalg.solve(zeta, cumulative)
        check_solution(n, acs, zeta, cumulative, atoms)
        counters["nodes"] += len(acs)
        top = acs.index(frozenset([frozenset(range(n))]))
        ps, pt = {}, {}
        for z, q in law.items():
            ps[z[:n]] = ps.get(z[:n], 0) + q
            pt[z[n]] = pt.get(z[n], 0) + q
        mi = sum(float(q) * math.log(q / (ps[z[:n]] * pt[z[n]])) for z, q in law.items())
        finite(mi, "mutual information")
        worst_top = max(worst_top, abs(mi - cumulative[top]))
        require(finite(worst_top, "top error") <= TOLERANCE, "top cumulative")
        previous = {}
        informative_profile = []
        for f in range(n):
            alpha_f = frozenset(frozenset(c) for c in itertools.combinations(range(n), n - f))
            index = acs.index(alpha_f)
            down = sum(atoms[j] for j, b in enumerate(acs) if leq(b, alpha_f))
            # At f = 0 the complement is empty. The additive identity is then 0.0.
            not_below = sum((atoms[j] for j, b in enumerate(acs) if not leq(b, alpha_f)), 0.0)
            direct = hamming_gain(law, n, f)
            finite(direct, "Hamming gain")
            finite(down, "down-set sum")
            finite(not_below, "complement sum")
            worst_identity = max(worst_identity, abs(direct - cumulative[index]),
                                 abs(direct - down))
            worst_cost = max(worst_cost, abs((mi - cumulative[index]) - not_below))
            require(finite(worst_identity, "identity error") <= TOLERANCE, "threshold identity")
            require(finite(worst_cost, "cost error") <= TOLERANCE, "threshold cost")
            informative_profile.append(informative(law, n, f))
            finite(informative_profile[-1], "informative mean")
            expected = reverse_balls(law, alphabet, f)
            counters["budgets"] += 1
            by_truth = {z: set() for z in law}
            for r, members in expected.items():
                for z in members:
                    by_truth[z].add(r)
            # Check every reached truth, including all reports outside the support.
            current = {}
            covered = set()
            for z, q in law.items():
                require(z not in covered, "duplicate truth")
                covered.add(z)
                s, t = z[:n], z[n]
                observed = set()
                for r in itertools.product(*[range(k) for k in alphabet[:n]]):
                    if sum(r[i] != s[i] for i in range(n)) > f:
                        continue
                    members = ball(law, n, r, f)
                    require(r not in observed and r in by_truth[z], "unexpected or repeated report")
                    observed.add(r)
                    pb, pbt = checked_ball(law, members, expected[r], t)
                    counters["reports"] += 1
                    if pbt / pb < q:
                        violations.append(("validity", alphabet, z, r, f))
                    if r == s:
                        current[z] = pb
                require(observed == by_truth[z], "omitted report")
            require(covered == current.keys() == law.keys(), "omitted truth")
            if f:
                require(all(previous[z] <= current[z] for z in law), "decreased event mass")
                counters["neighbours"] += 1
            previous = current
        require(len(informative_profile) == n, "missing informative mean")
        if any(informative_profile[f + 1] > informative_profile[f] + TOLERANCE for f in range(n - 1)):
            violations.append(("informative monotonicity", alphabet, informative_profile))
    coverage(counters, hasher)
    validity_checks = counters["reports"]
    print(f"C1 max |Hamming gain - cumulative|, |Hamming gain - down-set atom sum| = {worst_identity:.3e}")
    print(f"C2 max |I(S;T) direct - top-node cumulative| = {worst_top:.3e}; "
          f"max |(I(S;T) - cumulative) - sum of atoms not below alpha_f| = {worst_cost:.3e}")
    print(f"C3 exact validity checks: {validity_checks}; violations: "
          f"{sum(1 for v in violations if v[0] == 'validity')}")
    print(f"C4 informative-component increases with f: "
          f"{sum(1 for v in violations if v[0] == 'informative monotonicity')}")

    for line in examples:
        print(line)
    failed = (worst_identity > TOLERANCE or worst_cost > TOLERANCE or worst_top > TOLERANCE
              or violations)
    print("result:", "FAIL" if failed else "PASS")
    return 1 if failed else 0


def check_examples():
    # C5: exact example profiles.
    bits = (0, 1)

    def uniform(rows):
        rows = list(rows)
        law = {}
        for row in rows:
            law[row] = law.get(row, 0) + Fraction(1, len(rows))
        return law

    examples = {
        "three-bit parity T = S1 xor S2 xor S3":
            uniform((a, b, c, a ^ b ^ c) for a in bits for b in bits for c in bits),
        "copy T = S1 with duplicated noise S2 = S3":
            uniform((a, b, b, a) for a in bits for b in bits),
    }
    exact = ((Fraction(2), Fraction(1, 2), Fraction(8, 7)),
             (Fraction(2), Fraction(1), Fraction(4, 3)))
    output = []
    for (name, law), target in zip(examples.items(), exact, strict=True):
        pieces = []
        for f in range(3):
            pt = {}
            for z, q in law.items():
                pt[z[3]] = pt.get(z[3], 0) + q
            ratios = {}
            for z, q in law.items():
                members = ball(law, 3, z[:3], f)
                pb = sum(law[y] for y in members)
                pbt = sum(law[y] for y in members if y[3] == z[3])
                ratio = pbt / (pb * pt[z[3]])
                ratios[ratio] = ratios.get(ratio, 0) + q
            require(ratios == {target[f]: Fraction(1)}, "exact example ratio")
            value = sum(float(m) * math.log(r) for r, m in ratios.items())
            finite(value, "example")
            pieces.append(f"f={f}: sum of mass x log({', '.join(f'{r}' for r in ratios)}) = {value:+.6f}")
        require(len(pieces) == 3, "missing example budget")
        output.append(f"C5 {name}: " + "; ".join(pieces))
    require(len(output) == 2, "missing example")
    return output


if __name__ == "__main__":
    sys.exit(main())
