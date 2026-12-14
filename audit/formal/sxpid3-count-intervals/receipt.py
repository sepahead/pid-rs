"""Read the fixed declaration and proof records. This does not run Lean."""
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent

# Published inputs at 0bac3cd9. Keep these separate from the proof calculations.
PINS = {
    "OddFalse.expected.txt": "d7a9f10ef7b38f64d5fad649a3aaee1b131be4a55c63a77221fe75b7a4d6cfba",
    "Rejected.expected.txt": "f374d604c763a6dcb3ffb8780b315f16b492d363b0e29e01d0552a3762822c2c",
    "terms.json": "4ba68560c4201874555a58ff3231b6ead164765e17aa81e1e060ecac43057932",
    "statements.json": "3b5768239cd4c04500bd74ca311e9f77533e4133528bec14b328e59e85373b57",
    "STATEMENTS.txt": "43249bcfc2d7a45ac2348f7fac9c81a8621c64591175f686dcafa1fc7aebdaee",
    "Rejected.lean.txt": "f7007aba753d1dd6840054f199e1869a80a8bb7ea0c407b1355da60374c1752c",
    "Terms.lean": "7b445f9414cbb8869177cfa90bcaa4ab44c4ff13ea0bd06115dfcece11f44d94",
    "CandidateAudit.lean": "a0345087cf6dd6db7267d22cba192a0536182a1dee2ed1447b953f1264c32822",
    "Controls.lean": "da29f3c40a5777c4d4b85358f9e81e09f56995d0bc19deced9ca297cd91392f0",
    "OddFalse.lean": "97ff5a2f848399e251b0c76afa7bc39ee4076d042e1982a609a3be7a108e4434",
    "OddCheck.lean": "0536bba9d3c8eea67c65d7ca54254648cf7e5b9748a8744a42aae31151dd42e8",
    "A2Rows.lean": "d77f3d917228dd151d0129200fdff00c69add2172fbd34c4e22104c86f0408ea",
    "RegistryData.lean": "8be251ddd8fc6ac3706f174dae53203990308fe6e7480fa3d961da99dd19a79a",
    "FROZEN.json": "4803012e8872ad434298c501daf4be0acaa2ae96672de0d513df4d7b667c0243",
    "origins.json": "52e2c92954af364b75aa188efa24648ed38594f02bbf15711ebdbdb1cebe3012",
}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def pinned(name, data):
    require(hashlib.sha256(data).hexdigest() == PINS[name], "bytes of " + name)
    return data


def unique(entries):
    data = dict(entries)
    require(len(data) == len(entries), "duplicate field")
    return data


def invalid_number(value):
    raise ValueError("nonfinite number " + value)


def load(raw):
    return json.loads(raw, object_pairs_hook=unique, parse_constant=invalid_number)


def validate(names, records):
    """Check all types before any equality comparison of decoded proof records."""
    require(type(names) is dict and type(records) is dict and len(names) == 41
            and names.keys() == records.keys(), "roster")
    require(all(type(k) is str and type(v) is str and k and v for k, v in names.items())
            and len({name.split(".")[-1] for name in names}) == 41, "declaration names")
    for name, row in records.items():
        require(type(row) is dict and set(row) == {"dependencies", "nodes", "sha256"}, "fields")
        require(type(row["nodes"]) is int and row["nodes"] > 0, "node count")
        require(type(row["sha256"]) is str and re.fullmatch("[0-9a-f]{64}", row["sha256"]),
                "term digest")
        parents = row["dependencies"]
        require(type(parents) is list and all(type(p) is str and p in names for p in parents)
                and parents == sorted(set(parents)) and name not in parents, "dependencies")
    for row in records.values():
        for parent in row["dependencies"]:
            require(set(records[parent]["dependencies"]) < set(row["dependencies"]),
                    "not a strict dependency order")
    require(sum(len(r["dependencies"]) for r in records.values()) == 242, "relation size")
    require(sum(r["nodes"] for r in records.values()) == 92208, "total node count")


def reference(root=HERE):
    names_raw = (root / "statements.json").read_bytes()
    terms_raw = (root / "terms.json").read_bytes()
    names, records = load(names_raw), load(terms_raw)
    validate(names, records)
    audit = (root / "CandidateAudit.lean").read_bytes()
    terms = (root / "Terms.lean").read_bytes()
    printed = (root / "STATEMENTS.txt").read_bytes()
    require(re.findall(r"^#check @(\S+)$", audit.decode(), re.M) == list(names)
            == re.findall(r"^#print axioms (\S+)$", audit.decode(), re.M)
            == re.findall(r"`([\w.]+)", terms.decode())
            == re.findall(r"^'(\S+)' depends on axioms:", printed.decode(), re.M), "declaration order")
    for key, raw in (("statements.json", names_raw), ("terms.json", terms_raw),
                     ("CandidateAudit.lean", audit), ("Terms.lean", terms), ("STATEMENTS.txt", printed)):
        pinned(key, raw)
    return names, records
