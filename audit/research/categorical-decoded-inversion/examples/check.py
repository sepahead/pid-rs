"""Compare four complete count inputs to the 432 rational values in the original Lean controls."""
import argparse
from fractions import Fraction
import hashlib
import json
from math import prod
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
ORIGINAL = {
    "copy": "caca9815edb8ca9b970d7da395ec1e779bb95df72df9f732b87672673958c0de",
    "negative": "3c3e8c1779c7f30f07dcd75fbc37aca39eb78de0f4d7fbba1d18335c3bdc5c61",
    "revealing": "ab2014014194680451daa3b7fb1dc0bc94f0a40986518c4151e642c023e15284",
    "uneven": "a2283be441dbbd8709fe1132713b8db668e21700c66826577c370749d5a42d92",
}


def require(truth, description):
    if not truth:
        raise ValueError(description)


def hash_bytes(data):
    return hashlib.sha256(data).hexdigest()


def display(value):
    return str(Fraction(value))


def reference(rows, rules):
    total = sum(count for _, count in rows)
    signatures = [frozenset(p for p in range(8) if any(p & group == group for group in rule))
                  for rule in rules]
    ordered = sorted(range(18), key=lambda i: -len(signatures[i]))
    cumulative = [[Fraction(1) for _ in rules] for _ in range(3)]
    selected = []
    for i, signature in enumerate(signatures):
        for query, count in rows:
            target = sum(weight for other, weight in rows if other[3] == query[3])
            source = intersection = 0
            for other, weight in rows:
                pattern = sum(1 << pos for pos in range(3) if other[pos] == query[pos])
                if pattern in signature:
                    source += weight
                    if other[3] == query[3]:
                        intersection += weight
            require(0 < intersection <= min(source, target) <= total, "occupied event counts")
            plus = Fraction(total, source)
            minus = Fraction(target, intersection)
            for channel, factor in enumerate((plus, minus, plus / minus)):
                cumulative[channel][i] *= factor ** count
            if i == 2:
                selected.append({"key": [state[0] for state in query], "count": count,
                                 "N": total, "U": source, "T": target, "V": intersection,
                                 "plus": display(plus), "minus": display(minus)})
    atoms = []
    for channel in cumulative:
        component = [None] * len(rules)
        for i in ordered:
            proper_lower = [j for j in ordered if signatures[i] < signatures[j]]
            component[i] = channel[i] / prod(component[j] for j in proper_lower)
        atoms.append(component)
    for i in range(18):
        require(atoms[2][i] == atoms[0][i] / atoms[1][i], "signed atom ratio")
        for c in range(3):
            lower = [j for j in range(18) if signatures[i] <= signatures[j]]
            require(prod(atoms[c][j] for j in lower) == cumulative[c][i], "cumulative reconstruction")
    return selected, [q for layer in (cumulative, atoms) for channel in layer for q in channel]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=HERE)
    args = parser.parse_args()
    wire = HERE / "wire.py"
    require(hash_bytes(wire.read_bytes()) == "de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608", "original wire reader")
    decode = runpy.run_path(str(wire))["decode"]
    registry = (HERE.parent / "stock/prerequisite/RegistryData.lean").read_text()
    masks = registry.split("def registryMasks", 1)[1].split("def rowSignature", 1)[0]
    rules = [tuple(json.loads(s)) for s in re.findall(r"\| (?:\d+|_) => (\[[0-9, ]+\])", masks)]
    require(len(rules) == 18 and rules[2] == (3,) and rules[10] == (2,4), "original named nodes")
    controls = (HERE / "A2Controls.lean").read_text()
    output = {}
    for name, identity in ORIGINAL.items():
        raw = (args.inputs / (name + ".json")).read_bytes()
        require(hash_bytes(raw) == identity, "wrong selected input " + name)
        rows = decode(raw)
        selected, numbers = reference(rows, rules)
        printed = "copy" if name == "copy" else "A1.Examples." + name
        line = next(s for s in controls.splitlines() if s.startswith("#guard values " + printed + " == some ["))
        fields = re.fullmatch(r"#guard values .+? == some \[(.*)\]", line).group(1).split(", ")
        expected = []
        for field in fields:
            if field.startswith("(mkRat "):
                match = re.fullmatch(r"\(mkRat ([0-9]+) ([0-9]+)\)", field)
                expected.append(Fraction(int(match[1]), int(match[2])))
            else:
                expected.append(Fraction(int(field)))
        require(len(numbers) == 108 and numbers == expected, "all protected exact products " + name)
        output[name] = {"wire_sha256": identity, "bytes": len(raw), "N": sum(n for _, n in rows),
                        "source_1_and_2": selected, "products": list(map(display, numbers))}
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
