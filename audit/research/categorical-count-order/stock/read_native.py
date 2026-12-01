"""Compare a complete fresh judge output directory with the retained count-order proof sources."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import runpy
import shutil
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_regular(path):
    require(path.is_file() and not path.is_symlink(), "incomplete or indirect input " + path.name)
    return path.read_bytes()


def compare(output):
    reader = runpy.run_path(str(HERE / "replay.py"))
    expected = reader["exact_records"]()
    require(read_regular(output / "RESULT.json") == expected, "complete native return changed")
    record = json.loads(expected)
    streams = {}
    for command in record["commands"]:
        name = command["label"]
        for key in ("stdout", "stderr"):
            filename = name + "." + key
            require(filename not in streams, "duplicate native observation")
            data = read_regular(output / filename)
            digest = sha256(data).hexdigest()
            require(digest == command[key], "changed stream " + filename)
            if key == "stdout":
                require(len(data) == command["bytes"], "changed native output length")
            streams[filename] = digest
    actual_streams = {f.name for f in output.iterdir() if f.suffix in (".stdout", ".stderr")}
    require(len(streams) == 66 and set(streams) == actual_streams, "unexpected native stream roster")
    native_objects = output / "objects"
    require(native_objects.is_dir() and not native_objects.is_symlink(), "compiled object directory")
    objects = {entry.name: sha256(read_regular(entry)).hexdigest() for entry in native_objects.glob("*.olean")}
    require(objects == record["objects"] and len(objects) == 5, "compiled objects differ")
    require(sha256(read_regular(output / "src/OrderProof.lean")).hexdigest() == record["proof_sha"], "selected proof source")
    graph_lines = gzip.decompress(read_regular(HERE / "observed/complete-types-and-proofs.jsonl.gz")).splitlines(keepends=True)
    for original in graph_lines:
        declaration = json.loads(original)["name"]
        module, name = declaration.split(".")
        require(module == "CountOrder" and declaration in record["terms"], "known named declaration")
        require(read_regular(output / ("term-" + name + ".stdout")) == original, "actual type and proof of " + name)
    return {"scientific_sha256": sha256(expected).hexdigest(), "stream_files": len(streams),
            "compiled_objects": len(objects), "complete_named_proof_records": len(graph_lines)}


def self_test(output):
    mutations = (("term-universal_u.stdout", "changed stream"),
                 ("unexpected.stdout", "unexpected native stream roster"),
                 ("objects/OrderProof.olean", "compiled objects differ"),
                 ("RESULT.json", "complete native return changed"))
    with TemporaryDirectory(prefix="count-order-altered-replay-") as temporary:
        root = Path(temporary)
        for i, (name, message) in enumerate(mutations):
            changed = root / str(i)
            shutil.copytree(output, changed)
            with (changed / name).open("ab") as stream:
                stream.write(b" ")
            try:
                compare(changed)
            except ValueError as exc:
                require(str(exc).startswith(message), "wrong refusal for " + name)
            else:
                raise ValueError("altered native output passed at " + name)
    return len(mutations)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="accepted subdirectory made by the original stock judge")
    parser.add_argument("--self-test", action="store_true", help="check four altered copies after the true result")
    opts = parser.parse_args()
    output = opts.output.resolve(strict=True)
    record = compare(output)
    if opts.self_test:
        record["refused_altered_outputs"] = self_test(output)
    print(json.dumps(record, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
