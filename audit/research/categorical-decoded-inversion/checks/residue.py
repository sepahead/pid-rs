"""Select the constant-target example from a complete, already checked Rust trace."""
from hashlib import sha256
import json
from pathlib import Path
import struct
import sys


HERE = Path(__file__).resolve().parent
COLUMNS = ["000", "001", "010", "000"]


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def recover(lines):
    block = None
    selected = {}
    columns = None
    for line in lines:
        if line.startswith("R "):
            _, block, *keys = line.split()
        if block not in ("s3", "g3"):
            continue
        if line.startswith("C "):
            columns = line.split()[1:]
        if columns == COLUMNS and line.startswith("A "):
            name = "6,0,0" if block == "s3" else "6"
            values = line.split()[1:]
            require(len(keys) == len(set(keys)) == len(values) == 18 and name in keys,
                    "rule labels")
            require(block not in selected, "duplicate example")
            selected[block] = values[keys.index(name)]
            columns = None
    require(set(selected) == {"s3", "g3"}, "both calculations")
    require(selected["s3"] == selected["g3"], "different results")
    token = selected["s3"]
    a, b, d = struct.unpack(">ddd", bytes.fromhex(token))
    require(a > 0 and b > 0 and d == a-b < 0 and abs(d) < 1e-12, "signed residue")
    require(len(set(COLUMNS[3])) == 1, "constant target")
    return {"columns": COLUMNS, "rule": [6], "bits": token}


def main(path):
    identity = json.loads((HERE / "observations.json").read_bytes())
    raw = path.read_bytes()
    require(len(raw) == identity["bytes"] and sha256(raw).hexdigest() == identity["sha256"],
            "require the complete checked trace")
    sample = recover(raw.decode("ascii").splitlines())
    print(json.dumps(sample, sort_keys=True, indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
