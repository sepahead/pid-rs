#!/usr/bin/env python3
"""Check one freshly built pid-core-rs wheel in its build checkout.

Compare the files and the two local package references. This cannot
authenticate the build or prove which sources the compiler used.
"""

import argparse
from base64 import urlsafe_b64encode
from collections import Counter
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import subprocess
import zipfile


ROOT = Path(__file__).resolve().parents[1]
STUB = "pid_core_rs/__init__.pyi"
MARKER = "pid_core_rs/py.typed"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(items):
    result = {}
    for key, value in items:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def identities():
    state = json.loads(subprocess.check_output(
        ["cargo", "metadata", "--locked", "--format-version", "1", "--no-deps"], cwd=ROOT,
    ), object_pairs_hook=unique)
    entries = {}
    for name in ("pid-python", "pid-core"):
        pkg, = [p for p in state["packages"] if p["name"] == name]
        require(pkg["id"] in state["workspace_members"] and pkg["source"] is None
                and Path(pkg["manifest_path"]).resolve(strict=True)
                == ROOT / "crates" / name / "Cargo.toml", "workspace manifest")
        entries[name] = pkg
    root, core = entries["pid-python"], entries["pid-core"]
    require(root["version"] == core["version"] and root["id"] != core["id"],
            "workspace package pair")
    return root["version"], root["id"], core["id"]


def select(wheels, version):
    require(len(wheels) == 1, "expected exactly one wheel")
    wheel, = wheels
    require(wheel.name.startswith(f"pid_core_rs-{version}-") and wheel.is_file()
            and not wheel.is_symlink(), "wheel name or type")
    return wheel


def names_ok(names):
    require(len(names) == len(set(names)), "duplicate archive entry")
    require(all("\\" not in name and not {"", ".", ".."}.intersection(name.split("/"))
                for name in names), "noncanonical archive name")


def record(files, prefix):
    path = prefix + "RECORD"
    rows = list(csv.reader(io.StringIO(files[path].decode("utf-8"), newline=""), strict=True))
    expected = []
    for name, payload in files.items():
        digest = urlsafe_b64encode(sha256(payload).digest()).decode("ascii").rstrip("=")
        expected.append([name, "", ""] if name == path
                        else [name, "sha256=" + digest, str(len(payload))])
    require(sorted(rows) == sorted(expected), "file record")


def components(bom, ids):
    version, parent, child = ids
    require(bom["bomFormat"] == "CycloneDX", "bill format")
    root = bom["metadata"]["component"]
    require((root["name"], root["version"], root["bom-ref"]) ==
            ("pid-python", version, parent), "binding identity")
    core = [c for c in bom["components"] if c["name"] == "pid-core"]
    require(len(core) == 1 and (core[0]["version"], core[0]["bom-ref"]) ==
            (version, child), "core identity")
    refs = Counter(c["bom-ref"] for c in [root, *bom["components"]])
    require(refs[parent] == refs[child] == 1, "ambiguous package reference")
    edges = [row for row in bom["dependencies"] if row["ref"] == parent]
    require(len(edges) == 1 and type(edges[0]["dependsOn"]) is list
            and edges[0]["dependsOn"].count(child) == 1, "direct workspace dependency")


def contents(files, prefix, ids, stub):
    require(stub.strip() and files.get(STUB) == stub, "type stub")
    require(files.get(MARKER) in (b"", b"\n"), "type marker")
    name = prefix + "sboms/pid-python.cyclonedx.json"
    require(name in files and files[name].strip(), "component file")
    components(json.loads(files[name], object_pairs_hook=unique), ids)
    record(files, prefix)


def rejected(reason, function, *args, **kwargs):
    try:
        function(*args, **kwargs)
    except ValueError as exc:
        require(str(exc) == reason, f"unexpected refusal for {reason}: {exc}")
    else:
        raise ValueError(f"accepted a change to {reason}")


def controls(wheel, files, prefix, ids, stub):
    version, parent, child = ids
    rejected("expected exactly one wheel", select, [], version)
    rejected("expected exactly one wheel", select, [wheel, wheel], version)
    rejected("duplicate archive entry", names_ok, [*files, MARKER])
    rejected("noncanonical archive name", names_ok, [*files, "sub/../py.typed"])
    sbom = prefix + "sboms/pid-python.cyclonedx.json"
    for name, wrong, reason in ((STUB, b"# changed\n", "type stub"),
                                (MARKER, b"partial\n", "type marker"),
                                (sbom, b"", "component file")):
        elsewhere = files.copy()
        elsewhere["other/" + name] = elsewhere.pop(name)
        rejected(reason, contents, elsewhere, prefix, ids, stub)
        rejected(reason, contents, {**files, name: wrong}, prefix, ids, stub)
    rejected("file record", record, {**files, STUB: stub + b"\n"}, prefix)
    rejected("duplicate JSON key", json.loads, '{"test":1,"test":2}', object_pairs_hook=unique)
    bill = json.loads(files[sbom], object_pairs_hook=unique)
    rejected("bill format", components, {**bill, "bomFormat": "other"}, ids)
    rejected("binding identity", components, bill, (version, child, child))
    rejected("core identity", components, bill, (version, parent, "other"))
    core, = [c for c in bill["components"] if c["name"] == "pid-core"]
    rejected("core identity", components,
             {**bill, "components": [*bill["components"], core]}, ids)
    duplicate = dict(core, name="other")
    rejected("ambiguous package reference", components,
             {**bill, "components": [*bill["components"], duplicate]}, ids)
    root, = [d for d in bill["dependencies"] if d["ref"] == parent]
    root["dependsOn"].remove(child)
    rejected("direct workspace dependency", components, bill, ids)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory with one new wheel")
    args = parser.parse_args()
    ids = identities()
    wheel = select(list(args.directory.glob("*.whl")), ids[0])
    prefix = f"pid_core_rs-{ids[0]}.dist-info/"
    stub = (ROOT / "crates/pid-python/pid_core_rs.pyi").read_bytes()
    raw = wheel.read_bytes()
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        names_ok(archive.namelist())
        files = {item.filename: archive.read(item) for item in archive.infolist()}
    contents(files, prefix, ids, stub)
    controls(wheel, files, prefix, ids, stub)
    contents(files, prefix, ids, stub)
    require(wheel.read_bytes() == raw, "wheel changed during the check")
    print(wheel.name, sha256(raw).hexdigest())
    print(len(files), "files verified, including the stub, type marker and direct local pid-core edge")


if __name__ == "__main__":
    main()
