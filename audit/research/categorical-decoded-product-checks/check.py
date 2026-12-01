"""Replay the twenty bounded categorical count files with the installed Python standard library."""
import copy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
FIELD = ROOT / "original" / "field"
ATTEMPT = ROOT / "original" / "attempt"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def read_json(path):
    return json.loads(path.read_bytes())

def check():
    frozen = FIELD / "FROZEN.json"
    claim = read_json(ATTEMPT / "REGISTERED.json")
    program = ATTEMPT / "reader.py"
    require(digest(frozen) == claim["field"] == "c3cb8e12bb324a9888de0710ac2255dd0e4bfd641cb07effe4f2eee2597dbc35", "field identity")
    require(digest(program) == read_json(ATTEMPT / "PAYLOAD.json")["sha256"] == "70999f014400dc3d44d1aec9465b3ded7a7421ebb7ad48db231921badad2a5a4", "reader identity")
    for name, expected in read_json(frozen)["files"].items():
        require(digest(FIELD / name) == expected, f"changed field file {name}")
    tools = runpy.run_path(str(FIELD / "judge.py"))
    arithmetic = runpy.run_path(str(FIELD / "arithmetic.py"))
    nodes, order, _ = arithmetic["lattice"]()
    keys = ["+".join(f"{mask:02x}" for mask in node) for node in nodes]
    matrix = ["".join(map(str, row)) for row in order]
    mode = "ordinary" if __debug__ else "optimized"
    args = [sys.executable, "-I", "-S", "-B"]
    if not __debug__:
        args.append("-O")
    args.append(str(program))
    roster = read_json(FIELD / "ROSTER.json")
    originals = ATTEMPT / mode
    series, totals, certificates = {}, {}, 0

    def execute(path, category):
        prefix = f"{category}-{path.stem}"
        result = subprocess.run(args, input=path.read_bytes(), timeout=10, capture_output=True)
        for extension, content in (("stdout", result.stdout), ("stderr", result.stderr), ("status", str(result.returncode).encode())):
            require((originals / f"{prefix}.{extension}").read_bytes() == content, f"historical {prefix}.{extension}")
        return result

    for name, metadata in sorted(roster.items()):
        path = FIELD / "words" / (name + ".json")
        require(digest(path) == metadata["input"], name + " input")
        result = execute(path, "accepted")
        require(result.returncode == 0 and result.stderr == b"", name + " execution")
        table, total, expected = tools["expected"](arithmetic, path.read_bytes())
        observed = json.loads(result.stdout)
        series[name] = tools["qualified"](observed, expected, keys, matrix, total)
        tools["controls"](series[name], keys, matrix, table, total)
        if "original_certificate" in metadata:
            old = FIELD / "reports" / (name + ".json")
            require(digest(old) == metadata["original_certificate"], name + " certificate")
            coords = read_json(old)["payload"]["coordinates"]
            certified = [[c["coordinate"], c["product"]["numerator"], c["product"]["denominator"]] for c in coords]
            require(certified == expected, name + " original products")
            certificates += len(coords)
        totals[name] = total
    tools["physical_controls"](series, arithmetic)
    refused = []
    for path in sorted((FIELD / "invalid").glob("*.json")):
        result = execute(path, "rejected")
        require((result.returncode, result.stdout, result.stderr) == (2, b"", b"REJECT\n"), path.name)
        refused.append(path.name)

    example = "old-negative"
    sample = read_json(originals / f"accepted-{example}.stdout")
    _, total, expected = tools["expected"](arithmetic, (FIELD / "words" / (example + ".json")).read_bytes())
    dropped = [[name, str(max(int(n), int(d))), d] for name, n, d in expected]
    changes = [
        ("Boolean observation count", "total", True),
        ("unannounced field", "other", 0),
        ("reversed enumeration", "keys", list(reversed(keys))),
        ("transposed order", "zeta", ["".join(row[i] for row in matrix) for i in range(18)]),
        ("doubled first coefficient", "zeta", ["2" + matrix[0][1:]] + matrix[1:]),
        ("removed negative sign", "values", dropped),
        ("unreduced fractions", "values", [[name, str(2*int(n)), str(2*int(d))] for name, n, d in expected]),
        ("swapped coordinate order", "values", list(reversed(expected))),
        ("missing coordinate", "values", expected[:-1]),
    ]
    for label, key, value in changes:
        changed = copy.deepcopy(sample)
        changed[key] = value
        try:
            tools["qualified"](changed, expected, keys, matrix, total)
        except ValueError:
            continue
        raise ValueError("ineffective rejection: " + label)
    receipt = read_json(originals / "ACCEPTED.json")
    require(totals == receipt["weights"] and len(series) == receipt["accepted"] == 20, "complete source coverage")
    require(refused == receipt["refused"] and len(refused) == 8, "invalid inputs")
    require(certificates == receipt["reference_report_values"] == 648, "earlier report coverage")
    require(receipt["reduced_products"] == 2160 and receipt["reconstructed_values"] == 1080, "field accounting")
    print(f"Checked {len(series)} files, {len(keys)} source rules and {len(series)*6*len(keys)} exact products.")
    print(f"Matched {certificates} earlier report values. Refused {len(refused)} invalid inputs and {len(changes)} altered outputs.")

if __name__ == "__main__":
    check()
