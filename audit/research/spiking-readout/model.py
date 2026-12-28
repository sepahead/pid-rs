"""Control decisions for the finite experiment. No physical actuator interface."""
from __future__ import annotations

import hashlib
from itertools import permutations
import json
from math import gcd, isfinite
from pathlib import Path

HERE = Path(__file__).resolve().parent
REVISION = "bec2fb161356dd8b2a5d9e91bf917196d035f33525127a1aa77408f9ba65902c"
ENGINES = {"3.10.0": ("3.14.10", "1.0.0"), "3.11.0": ("3.11.15", "1.1.0")}
ROSTER = ("low_p", "low_n", "low_brake", "low_drive", "high_p", "high_n", "high_brake", "high_drive")
ACTIONS = (-1, 0, 1)
MAPS = tuple(permutations(ACTIONS))
FIT = ("bound", "variation", "information", "error")
POLICIES = ("teacher", *FIT, "majority", "pair", "eight", "mode", "zero", "sign", "continuous", "observer")
MISSES = frozenset(range(40, 50)) | frozenset(range(110, 120)) | frozenset(range(180, 190))
CONDITIONS = ("clean", "drop", "mask")
SETTINGS = ((0, 0, 0), *sorted(
    ((i, j, h) for i in range(5) for j in range(5) if gcd(i, j) == 1 for h in range(6*max(i,j)+1)),
    key=lambda t: (t[0]+t[1], *t),
))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def unique(rows):
    obj = dict(rows)
    need(len(obj) == len(rows), "duplicate key")
    return obj


def decode(data):
    def invalid(_):
        raise ValueError("nonfinite JSON")
    return json.loads(data, object_pairs_hook=unique, parse_constant=invalid)


def pack(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False, ensure_ascii=True)


def save(path, data):
    with path.open("x", encoding="ascii") as handle:
        handle.write(pack(data)+"\n")


def design():
    path = HERE / "revision.json"
    need(digest(path) == REVISION, "revision")
    rev = decode(path.read_bytes())
    original = HERE / "packet.json"
    need(digest(original) == rev["parent_sha256"] and
         digest(HERE/"PLAN.md") == rev["plan_sha256"], "parent files")
    goal = decode(original.read_bytes())
    need(len(SETTINGS) == goal["settings"] == 224 and MAPS[0] == ACTIONS and
         list(POLICIES) == goal["policies"] and list(CONDITIONS) == goal["conditions"] and
         goal["steps"] == 300 and goal["seed"] == 42 and goal["tick_ms"] == 20 and
         {k for a, b in goal["missing_steps_inclusive"] for k in range(a, b+1)} == MISSES,
         "design")
    return goal, rev


def finite(x):
    return type(x) in (int, float) and isfinite(x)


def quantize(signal):
    return int(signal > 1) - int(signal < -1)


def currents(x, v):
    if x is None:
        need(v is None, "partial measurement")
        return (0.0,)*8
    need(finite(x) and finite(v), "measurement")
    raw = []
    for bias, gain in ((600., 180.), (1000., 350.)):
        raw.extend((bias-gain*x, bias+gain*x, bias-2*gain*v, bias+2*gain*v))
    return tuple(min(2500., max(0., c)) for c in raw)


def features(counts):
    need(len(counts) == 8 and all(type(n) is int and 0 <= n <= 10 for n in counts),
         "spike counts")
    a,b,c,d,e,f,g,h = counts
    return a-b+e-f, c-d+g-h


def sign_symbol(setting, p, q):
    i,j,h = setting
    value = i*p+j*q
    return int(value > h) - int(value < -h)


def move(x, v, action):
    new = v+0.02*action
    return x+0.01*(v+new), new


def key(values):
    return ",".join(map(str, values))


class ControllerRule:
    """The observer initializes once. No other rule receives the hidden state."""

    def __init__(self, policy, fit):
        need(policy in POLICIES, "policy")
        self.name = policy
        self.observer = None
        self.rule = None
        if policy in FIT or policy in ("majority", "pair", "eight", "mode"):
            self.rule = fit["rules"][policy]
        self.steps = 0

    def choose(self, x, v, counts):
        p, q = features(counts)
        name = self.name
        self.steps += 1
        if name == "observer" and self.observer is None:
            need(self.steps == 1 and finite(x) and finite(v), "observer start")
            self.observer = (x, v)
        if x is None:
            need(v is None and self.steps > 1, "invalid gap")
            output = 0.
        elif name == "teacher":
            output = 2.*quantize(-x-2.*v)
        elif name == "observer":
            pos, speed = self.observer
            output = 2.*quantize(-pos-2.*speed)
        elif name == "continuous":
            output = max(-2., min(2., -x-2.*v))
        elif name == "zero":
            output = 0.
        elif name == "mode":
            output = 2.*self.rule["mode"]
        elif name == "sign":
            output = 2.*(int(p+q > 0) - int(p+q < 0))
        elif name in ("pair", "eight"):
            value = key((p,q) if name == "pair" else counts)
            output = 2.*self.rule["table"].get(value, self.rule["mode"])
        else:
            setting = SETTINGS[self.rule["setting"]]
            symbol = sign_symbol(setting, p, q)
            output = 2.*self.rule["actions"][symbol+1]
        need(finite(output) and abs(output) <= 2, "acceleration")
        if name == "observer":
            self.observer = move(*self.observer, output)
        return output+0.
