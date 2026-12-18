"""Check the six selected declarations and their observed commands (reader v1).

This is a fixed-record comparison. Only the separate live driver runs Lean.
The two original receipts and their r02 producer are historical inputs.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import math
from pathlib import Path
import tarfile

HERE = Path(__file__).resolve().parent
ORIGIN = HERE.parent / "decoded-real-log-import"
PACKET = "4803012e8872ad434298c501daf4be0acaa2ae96672de0d513df4d7b667c0243"
BINDINGS = "cbee7f985ff7d4ac62eb5316f4160a641b20f70b881663694f7078ca8134bbfd"
PROOF = "8cc3c3a0dc1d3e7a75f183d41824087ad25d512ad29a8b5838fa458329bc84f6"
OBSERVED = {
    "darwin-native-streams.tar.gz": "ad94773b22b5337d97c41dcfc259f903df2a2a7be3f4608e14bc414912f9a9f8",
    "darwin.json": "8e64f09add18ed50300aff670c5c5eccd5cb546fc384dd30ca248db65f73c138",
    "linux-native-streams.tar.gz": "78cee9eab437485b04676d430c5ce33cb17c23c016ead35ff8d490d722c48902",
    "linux.json": "2271fe14f15a49db55c7778a2ae2d702d6482787b36d34b59f35d2200b82f14a",
    "reversed-sign.txt": "9ab9d1c63246f0288800e827ee9a4ad6ca6377dc5d72a52487cfe10e7330b5a8",
    "statements-and-axioms.txt": "85cf886bd33851af14e53005f5dd6f69c8a78ef747ec0fc3ba059ee605ef2927",
}
# New Darwin observation of the four positive builds. The historical tar files
# contain streams, not these compiled files. A new platform must match separately.
OBJECTS = {
    "FixedSourceControls.olean": "b519034f4a4b4cbcbd56aaf0f8d7d69eb3a639b2ee5c96d88fa1848aa5e304fd",
    "CoordinateModel.olean": "668a644bf4273810c80018919b54e86e7101dca4d3d69adf895ac4741083db0e",
    "CoordinateProof.olean": "631a2705de473d9b648d5b8fc7a1e08ddafe29a63fb8911c1457db569cdfda36",
    "CoordinateAudit.olean": "357cf13a72feb2b6e7dc105e427469a94c6f37fc004bbfe3232779eab4a52e42",
}
SOURCES = {Path(k).stem + ".lean" for k in OBJECTS} | {"CoordinateRecords.lean", "ReversedSign.lean"}
SHORT = ("sample_positive", "point_positive", "mean_from_counts", "exact_sign", "signed_atom", "returned_mean")
NAMES = sorted("A2.RealValues." + k for k in SHORT)
AXIOMS = ["Classical.choice", "Quot.sound", "propext"]
MODES = ("real-ordinary", "real-optimized")
COMMANDS = ({stage + "-" + Path(obj).stem for obj in OBJECTS for stage in ("compile", "fresh")}
            | {"compile-ReversedSign"} | {"term-" + n for n in SHORT})
IDENTITY = {"candidate_sha256": PROOF, "cache_files": 9715,
            "kernel_commit": "5045d0056413266e57c625dcd7c365b10e377c52",
            "mathlib_commit": "d13f23b723b8a846827a245b89c10fc7d3f11612"}
WRONG = {"compile-WrongRealValue", "compile-WrongResultType", "compile-WrongSignedValue"}


def require(condition, label):
    if not condition:
        raise ValueError(label)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    require(path.is_file() and not path.is_symlink() and path.resolve() == path, "regular input " + path.name)
    return path.read_bytes()


def pinned(path, expected):
    data = read(path)
    require(sha(data) == expected, "identity " + path.name)
    return data


def decode(raw):
    def pairs(items):
        result = {}
        for k, v in items:
            require(k not in result, "duplicate key " + k)
            result[k] = v
        return result

    def finite(token):
        number = float(token)
        require(math.isfinite(number), "nonfinite number")
        return number

    return json.loads(raw.decode("utf-8"), object_pairs_hook=pairs, parse_float=finite, parse_constant=finite)


def same(value, expected, label):
    # Both sides are JSON values. Keep true, 1, 1.0 and "1" distinct.
    require(json.dumps(value, sort_keys=True, allow_nan=False) ==
            json.dumps(expected, sort_keys=True, allow_nan=False), label)


def fields(obj, keys, label):
    require(type(obj) is dict and obj.keys() == set(keys), label)


def preflight():
    manifest = decode(pinned(HERE / "FROZEN.json", PACKET))
    bindings = decode(pinned(ORIGIN / "BINDINGS.json", BINDINGS))
    for base, files in ((ORIGIN, bindings), (HERE, manifest["protected"])):
        for name, digest in files.items():
            require(Path(name).name == name, "manifest name")
            pinned(base / name, digest)
    pinned(HERE / "CoordinateProof.lean", PROOF)
    pinned(ORIGIN / "origins.json", manifest["origins_sha256"])


def archive(raw, number):
    members = {}
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as stream:
        for member in stream:
            name = member.name
            require(member.isfile() and name not in members and not Path(name).is_absolute()
                    and ".." not in Path(name).parts, "archive member")
            members[name] = stream.extractfile(member).read()
    require(len(members) == number, "archive size")
    return members


def subset(files, directory):
    return {key[len(directory) + 1:]: data for key, data in files.items() if key.startswith(directory + "/")}


def check_term(short, raw):
    name = "A2.RealValues." + short
    item = decode(raw)
    fields(item, {"name", "owner", "trust", "axioms", "closure", "frame"}, "declaration fields")
    same([item[k] for k in ("name", "owner", "trust", "axioms")],
         [name, "CoordinateProof", 1025, AXIOMS], "declaration identity " + short)
    closure = item["closure"]
    require(type(closure) is list and all(type(k) is str and k for k in closure)
            and name in closure and len(set(closure)) == len(closure), "dependencies " + short)
    frame = item["frame"]
    fields(frame, {"nodes", "typeRoot", "proofRoot"}, "expression fields")
    nodes = frame["nodes"]
    require(type(nodes) is list and nodes and all(type(row) is list and row for row in nodes),
            "expression nodes " + short)
    t, p = frame["typeRoot"], frame["proofRoot"]
    require(all(type(x) is int and 0 <= x < len(nodes) for x in (t, p)) and t != p, "expression roots " + short)
    return {"nodes": len(nodes), "type_root": t, "proof_root": p, "axioms": item["axioms"],
            "closure_count": len(closure), "full_record_sha256": sha(raw)}


def stream_names(commands):
    return {cmd + ext for cmd in commands for ext in (".stdout", ".stderr")}


def elapsed(seconds, budget, label):
    require(type(seconds) is float and 0 < seconds <= budget, "duration " + label)


def check_observation(files, reference, platform):
    """Compare every native byte, including the complete expression and the failed assertion."""
    require(files.keys() == stream_names(COMMANDS) | {"RESULT.json"}, "real file roster")
    result = decode(files["RESULT.json"])
    fields(result, IDENTITY.keys() | {"commands", "terms", "platform", "status"}, "real result fields")
    same({k: result[k] for k in IDENTITY}, IDENTITY, "selected candidate and toolchain")
    require(result["status"] == "passed" and result["platform"] == platform, "observation status or platform")
    fields(result["terms"], NAMES, "six declarations")
    fields(result["commands"], COMMANDS, "fifteen commands")
    for cmd in sorted(COMMANDS):
        record = result["commands"][cmd]
        fields(record, {"code", "seconds", "stdout", "stderr"}, "command fields " + cmd)
        elapsed(record["seconds"], 600, cmd)
        same(record["code"], int(cmd == "compile-ReversedSign"), "command status " + cmd)
        out = files[cmd + ".stdout"]
        if cmd.startswith("term-"):
            short = cmd[5:]
            term = check_term(short, out)
            same(result["terms"]["A2.RealValues." + short], term, "term summary " + short)
        for key in ("stdout", "stderr"):
            name = cmd + "." + key
            require(files[name] == reference[name], "fixed stream " + name)
            require(record[key] == sha(files[name]), "recorded digest " + name)
    return result["terms"]


def check_folder(root, hashes, label):
    require(root.is_dir() and not root.is_symlink() and {p.name for p in root.iterdir()} == hashes.keys(),
            label + " roster")
    for name, digest in hashes.items():
        pinned(root / name, digest)


def check_local(root, ref, platform):
    check_folder(root / "source", {k: sha(read(HERE / k)) for k in SOURCES}, "source")
    check_folder(root / "objects", OBJECTS, "positive objects")
    return check_observation({p.name: read(p) for p in root.iterdir() if p.name not in ("source", "objects")},
                             ref, platform)


def check_commands(files, expected, work, source=None, python=None):
    """Match the original command vectors with only the declared root substitutions."""
    observed = decode(files["COMMANDS.json"])
    fields(observed, expected, "native command roster")
    old_work = Path(expected["real-ordinary" if source else "download-release"]["cwd"])
    old_source = Path(expected["real-ordinary"]["argv"][4]).parent if source else None

    def relocate(arg):
        if arg.startswith(str(old_work.parent) + "/") or arg == str(old_work.parent):
            return str(work.parent / Path(arg).relative_to(old_work.parent))
        if old_source and arg.startswith(str(old_source.parent) + "/"):
            return str(source.parent / Path(arg).relative_to(old_source.parent))
        return arg

    for name, template in expected.items():
        cmd = observed[name]
        fields(cmd, template, "native fields " + name)
        argv = [relocate(arg) for arg in template["argv"]]
        if source:
            argv[0] = str(python)
            # Check mode even in the retained command record.
            flags = ["-I", *(["-O"] if name == "real-optimized" else []), "-S", "-B"]
            require(argv[1:len(flags)+2] == flags + [str(source / "verify.py")]
                    and argv[-2:] == ["--output", str(work.parent / name)], "verifier profile " + name)
        same([cmd["argv"], cmd["cwd"]], [argv, relocate(template["cwd"])], "command vector " + name)
        same([cmd[k] for k in ("returncode", "status", "reason", "limit_seconds")],
             [int(name in WRONG), "returned", None, template["limit_seconds"]], "native result " + name)
        elapsed(cmd["elapsed_s"], template["limit_seconds"], name)
        for k, minimum in (("samples", 1), ("free_bytes", 2**30), ("peak_sampled_group_rss", 0)):
            require(type(cmd[k]) is int and cmd[k] >= minimum, "resource " + k)
        require(cmd["peak_sampled_group_rss"] <= 4 * 2**30, "memory limit")
        for key in ("stdout", "stderr"):
            raw = files[name + "." + key]
            digest = sha(raw)
            require(len(raw) <= 16 * 2**20 and cmd[key + "_sha256"] == digest, "native stream " + name)
            # The cache and Git may report different progress. The checkout,
            # revisions and the cache contents are checked by the observer.
            if name not in ("targeted-cache", "mathlib-fetch", "mathlib-checkout"):
                require(digest == template[key + "_sha256"], "fixed native output " + name)
    return observed


def check_acquisition(files, model, event, work):
    receipt = decode(files["RESULT.json"])
    fields(receipt, model, "prerequisite fields")
    same(receipt["event"], event, "prerequisite event")
    same([receipt["scope"], receipt["status"]], [model["scope"], "passed"], "prerequisite result")
    require(len(model["stages"]) == 15 and len(model["commands"]) == 53, "prerequisite size")
    same(receipt["stages"], {k: {"status": "passed"} for k in model["stages"]}, "prerequisite stages")
    records = check_commands(files, model["commands"], work)
    same(receipt["commands"], records, "prerequisite command copy")
    facts = receipt["facts"]
    fields(facts, model["facts"], "prerequisite facts")
    cpus = facts["original_cpu_affinity"]
    require(type(cpus) is list and cpus and all(type(n) is int and n >= 0 for n in cpus)
            and sorted(set(cpus)) == cpus, "affinity")
    same(facts["active_cpu"], cpus[:1], "worker count")
    for key in model["facts"].keys() - {"original_cpu_affinity", "active_cpu"}:
        same(facts[key], model["facts"][key], "prerequisite " + key)
    require(len(facts["stock_objects"]) == 25 and len(facts["outputs"]) == 33, "original object counts")
    for stem, digest in facts["stock_objects"].items():
        require(facts["outputs"]["stock-objects/" + stem + ".olean"] == digest, "stock object " + stem)


def check_prerequisites(work, model):
    for directory in ("stock-objects", "joint-objects", "basic-objects"):
        check_folder(work / directory, subset(model["facts"]["outputs"], directory), directory)
    sources = model["facts"]["stock_sources"].copy()
    for name in ("BasicRead.lean", "JointRead.lean", "WrongRealValue.lean", "WrongResultType.lean"):
        sources[name] = sha(read(ORIGIN / name))
    check_folder(work / "source", sources, "original sources")


def check_workers(files, commands, work, source, python):
    fields(files, stream_names(MODES) | {"COMMANDS.json"}, "verifier files")
    fields(commands, MODES, "verifier modes")
    check_commands(files, commands, work, source, python)


def conclusion(event):
    return {"status": "passed", "names": NAMES, "candidate_sha256": PROOF, "event": event["GITHUB_SHA"],
            "kernel": IDENTITY["kernel_commit"], "mathlib": IDENTITY["mathlib_commit"]}


class Reference:
    """Check all retained inputs before any comparison with a new run."""

    def __init__(self):
        preflight()
        records = {k: pinned(HERE / "observed" / k, d) for k, d in OBSERVED.items()}
        self.raw = archive(records["darwin-native-streams.tar.gz"], 30)
        require(self.raw["compile-ReversedSign.stdout"] == records["reversed-sign.txt"]
                and self.raw["compile-CoordinateAudit.stdout"] == records["statements-and-axioms.txt"],
                "published statements and control")
        terms = check_observation({**self.raw, "RESULT.json": records["darwin.json"]}, self.raw, "Darwin")
        require(sum(t["nodes"] for t in terms.values()) == 4525, "retained nodes")
        for mode, digest in (
            ("ordinary", "31fbd92fbc992200e61f4ba590a7bebfebcf0638e0da3ef908c0c724735f0292"),
            ("optimized", "269724b8ebb3300d0db5b55e5d85f7bc53d5f30404a6b5782395fc81f710cf0c"),
        ):
            # Both fresh observations reproduced the 30 original streams byte for byte.
            receipt = pinned(HERE / "replay-20261218" / f"darwin-{mode}.json", digest)
            same(check_observation({**self.raw, "RESULT.json": receipt}, self.raw, "Darwin"), terms,
                 "repeated Darwin observation " + mode)
        index = decode(records["linux.json"])
        same(index["terms"], terms, "Linux declarations")
        same({k: index[k] for k in IDENTITY}, IDENTITY, "Linux identity")
        require(index["streams_sha256"] == OBSERVED["linux-native-streams.tar.gz"], "Linux archive")
        records = archive(records["linux-native-streams.tar.gz"], 177)
        for mode in MODES:
            files = subset(records, mode)
            same(check_observation(files, self.raw, "Linux"), terms, "matched records " + mode)
            same(index["modes"][mode], {"commands": 15, "native_result_sha256": sha(files["RESULT.json"]),
                                        "reversed_sign_exit": 1}, "retained mode " + mode)
        files = subset(records, "evidence")
        self.imports = decode(files["RESULT.json"])
        self.input_names = stream_names(self.imports["commands"]) | {"COMMANDS.json", "RESULT.json", "event.txt"}
        event = self.imports["event"]
        sha1 = index["run"]["headSha"]
        require(event["GITHUB_SHA"] == sha1 and files["event.txt"] == (sha1 + "\n" + index["event_tree"] + "\n").encode(),
                "retained event")
        work = Path(self.imports["commands"]["download-release"]["cwd"])
        check_acquisition(files, self.imports, event, work)
        workers = subset(files, "real-verifier")
        self.workers = decode(workers["COMMANDS.json"])
        argv = self.workers["real-ordinary"]["argv"]
        check_workers(workers, self.workers, work, Path(argv[4]).parent, argv[0])
        same(decode(files["REAL-VALUES.json"]), conclusion(event), "hosted conclusion")

    def live_inputs(self, root, event, tree, *, commit, finished):
        folder = root / "evidence"
        names = self.input_names | ({"real-verifier"} if finished else set())
        require({p.name for p in folder.iterdir()} == names, "acquisition files")
        files = {k: read(folder / k) for k in self.input_names}
        require(files["event.txt"] == (commit + "\n" + tree + "\n").encode(), "checkout event")
        check_acquisition(files, self.imports, event, root / "work")
        check_prerequisites(root / "work", self.imports)

    def complete(self, root, event, tree, python, *, commit):
        preflight()
        self.live_inputs(root, event, tree, commit=commit, finished=True)
        folder = root / "evidence" / "real-verifier"
        check_workers({p.name: read(p) for p in folder.iterdir()}, self.workers, root / "work", HERE, python)
        for mode in MODES:
            check_local(root / mode, self.raw, "Linux")
        return conclusion(event)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--darwin", type=Path, help="directory with real-{ordinary,optimized} and mac-{ordinary,optimized}")
    args = parser.parse_args()
    ref = Reference()
    print("Retained streams matched. Darwin and both Linux modes each contain 6 declarations, 4525 nodes and 15 commands.")
    if args.darwin:
        for mode in MODES:
            root = args.darwin.resolve(strict=True)
            originals = {name + ".olean": value for name, value in ref.imports["facts"]["stock_objects"].items()}
            check_folder(root / mode.replace("real-", "mac-"), originals, "original modules")
            check_local(root / mode, ref.raw, "Darwin")
            print("Checked the supplied Darwin files and objects for " + mode + ". No compiler invoked by this reader.")


if __name__ == "__main__":
    main()
