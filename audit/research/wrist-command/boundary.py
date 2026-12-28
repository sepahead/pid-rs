"""Abstain only when necessary. Independent assignment and partial recovery tests."""
from __future__ import annotations

from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from decision import Decoder, clean_rows, refuse, report_fields

FIELDS = ((0, 1), (1, 2), (3,), ())  # D touches only a constant fifth field
EXPECTED = "6dc688cbb4a0fdb70cec3b9fff98b8e943179f020ec95aa5dc769deb88dabcfc"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def command(u, v):
    return min(100, 50 - u + 10 * v)


def support(which):
    require(which in ("limited", "broad"), "support")
    if which == "limited":
        # Traverse by the ordered, limited additions on the spike counts.
        pairs = set()
        for x, y, z in product(range(6), range(6), range(11)):
            a = max(-5000, -1000*z)
            b = max(-5000, a-100*x)
            last = min(5000, b+1000*y)
            pairs.add((-b//100, y, y, (last+5000)//100))
        require(len(pairs) == 186, "limited pairs")
        return sorted(pairs)
    return [(u, v, v, command(u, v)) for u, v in product(range(51), range(11))]


def reports(rows, scheme):
    # Direct generation by fault position. Keep the donor multiplicity.
    if scheme in ("one", "any"):
        for trajectory in rows:
            for i, now in enumerate(trajectory):
                for before in trajectory[i-1:i] if scheme == "one" else trajectory[:i]:
                    yield from substitutions(now, before)
    elif scheme == "donor":
        for now, before in product(rows, repeat=2):
            yield from substitutions(now, before)
    else:
        require(scheme == "all", "replacement scheme")
        for u, v, w, q in rows:
            for s, t in product(range(51), range(11)):
                yield q, (s, t, w, q)
            for s, t in product(range(11), repeat=2):
                yield q, (u, s, t, q)
            for n in range(101):
                yield q, (u, v, w, n)
            yield q, (u, v, w, q)


def substitutions(now, before):
    for group in FIELDS:
        yield now[3], tuple(before[i] if i in group else k for i, k in enumerate(now))


class Partial:
    """Compatibility test for the full single-group model with no extra label."""

    sizes = (51, 11, 11, 101)

    def __init__(self, rows):
        rows = clean_rows(rows, self.sizes)
        self.by_west = {(w, q) for _, _, w, q in rows}
        self.by_first = {(u, q) for u, _, _, q in rows}
        self.pairs = {(u, v) for u, v, _, _ in rows}
        require(len(self.pairs) == len(set(rows)) and
                all(v == w and q == command(u, v) for u, v, w, q in rows), "model")

    def options(self, record):
        report_fields(record, self.sizes)
        u, v, w, q = record
        eligible = set()
        if (w, q) in self.by_west or (u, q) in self.by_first:
            eligible.add(q)
        if v == w and (u, v) in self.pairs:
            eligible.add(command(u, v))
        return eligible

    def choose(self, record):
        possible = self.options(record)
        require(possible, "unattainable")
        return next(iter(possible)) if len(possible) == 1 else None


def audit(rows, scheme, decoders, size, names):
    # Independent reference, from the actual images of the allowed replacements.
    require(type(size) is int and size > 0 and decoders, "empty audit")
    require(tuple(decoders) == names, "decoder roster")
    require(scheme in ("all", "donor", "one", "any"), "replacement scheme")
    if scheme in ("all", "donor"):
        rows = clean = clean_rows(rows, Partial.sizes)
    else:
        rows = tuple(clean_rows(track, Partial.sizes) for track in rows)
        clean = [r for track in rows for r in track]
    require(clean, "empty design")
    support = {(u, v) for u, v, _, _ in clean}
    for rule in decoders.values():
        require(support <= rule.pairs, "missing clean pair")
        if scheme == "all":
            require(support == rule.pairs, "wrong support")
    exact = defaultdict(set)
    for record in clean:
        exact[record].add(record[3])
    count = 0
    for target, report in reports(rows, scheme):
        exact[report].add(target)
        count += 1
    require(count == size and all(1 <= len(s) <= 2 for s in exact.values()), "coverage")
    policies = ["agreement", "unequal_or_agreement", *decoders, "exact_for_this_scheme"]
    require(len(set(policies)) == len(policies), "duplicate policy")
    rejects = dict.fromkeys(policies, 0)
    wrong = dict.fromkeys(policies, 0)
    total = 0
    for truth, report in reports(rows, scheme):
        u, v, w, q = report
        recomputed = command(u, v)
        agreement = recomputed == q
        candidates = exact[report]
        require(truth in candidates, "lost truth")
        answers = [q if agreement else None, q if agreement or v != w else None]
        for rule in decoders.values():
            choices = rule.options(report)
            require(candidates <= choices, "lost explanation")
            if scheme == "all":
                require(choices == candidates, "unexpected explanation")
            answers.append(rule.choose(report))
        answers.append(next(iter(candidates)) if len(candidates) == 1 else None)
        for key, answer in zip(policies, answers, strict=True):
            if answer is not None:
                require(candidates == {answer}, "unsafe response")
            rejects[key] += int(answer is None)
            wrong[key] += int(answer is not None and answer != truth)
        total += 1
    require(total == count and not any(wrong.values()), "score counts")
    ordered = list(rejects.values())
    require(ordered == sorted(ordered, reverse=True), "report order")
    return {"assignments": count, "distinct_reports_including_clean": len(exact),
            "ambiguous_reports": sum(len(s) != 1 for s in exact.values()),
            "rejected": rejects, "wrong_acceptances": wrong}


def check_label(rows):
    # The label now sees BOTH clean inputs. The earlier label saw only the command.
    codes = [(*r, (r[0] + r[1]) % 51) for r in rows]
    require(len({c for *_, c in codes}) == 51 and codes[5][3] == codes[6][3] == 100
            and codes[5][-1] != codes[6][-1], "not command-only")
    decoder = Decoder(codes, 51)
    total = 0
    for row in codes:
        for i, group in enumerate((*FIELDS[:3], (4,))):
            require(group, "inactive group")
            for values in product(*(range((51, 11, 11, 101, 51)[k]) for k in group)):
                report = list(row)
                for k, value in zip(group, values, strict=True):
                    report[k] = value
                require(decoder.recover(tuple(report)) == row[3], "ambiguous input code")
                total += 1
    require(total == 467874, "missing input code")
    # At v=0 a 50-label sum merges commands 50 and 0.
    short = Decoder([(*r, (r[0]+r[1]) % 50) for r in rows], 50)
    bad = (0, 0, 0, 0, 0)
    require(short.candidates(bad) == {0, 50}, "shorter label")
    refuse("ambiguous", lambda: short.recover(bad))
    return {"assignments": total, "symbols": 51, "rejected": 0, "wrong": 0}


def check():
    data = (HERE / "boundaries.json").read_bytes()
    require(sha256(data).hexdigest() == EXPECTED, "plan")
    for name, value in json.loads(data)["data"].items():
        require(sha256((HERE / name).read_bytes()).hexdigest() == value, "input")
    observed = json.loads((HERE / "observations.json").read_bytes())
    all_rows = json.loads((HERE / "results.json").read_bytes())
    limited, broad = support("limited"), support("broad")
    controls = {"broad": Partial(broad), "limited": Partial(limited)}
    require(controls["limited"].choose((0, 1, 0, 50)) == 50 and command(0, 1) == 60, "unequal")
    require(controls["limited"].choose((1, 0, 0, 100)) == 49 and
            controls["broad"].choose((1, 0, 0, 100)) is None, "outside support")
    refuse("unattainable", lambda: controls["limited"].choose((9, 8, 7, 14)))
    out = {}
    for domain, rows, expected in (("limited", limited, (142370, 12510)), ("broad", broad, (401610, 50835))):
        available = {domain: controls[domain]}
        a = audit(rows, "all", available, len(rows)*784, (domain,))
        b = audit(rows, "donor", available, len(rows)*len(rows)*4, (domain,))
        counts = a["rejected"]
        require((counts["agreement"], counts[domain]) == expected, "different earlier answers")
        earlier = all_rows[domain]["codes"]["absent"]["replacements"]
        require(sum(x["ambiguous"] for x in earlier.values()) == counts[domain], "lost assignment")
        out[domain] = {"all": a, "clean_donor": b}
    schedules = []
    for i in range(10):
        left, right = [observed[f"{v}-{i:02}"]["ticks"] for v in ("3.10.0", "3.11.0")]
        require(left == right and len(left) == 64, "recordings")
        schedules.append([tuple(r[3:]) for r in left])
    for scheme, n in (("one", 2520), ("any", 80640)):
        result = audit(schedules, scheme, controls, n, ("broad", "limited"))
        require(result["rejected"]["exact_for_this_scheme"] ==
                all_rows["observed"]["codes"]["absent"]["same_run_stale"][scheme]["ambiguous"],
                "changed lag count")
        out[scheme] = result
    out["two_inputs"] = check_label(broad)
    return out


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True, indent=2))
