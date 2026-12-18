"""Causal rejections for the fixed-record reader. No Lean execution."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evidence as e


def encode(obj):
    return json.dumps(obj).encode()


def main():
    ref = e.Reference()
    archive = e.archive(e.read(e.HERE / "observed" / "linux-native-streams.tar.gz"), 177)
    rejected = set()

    def reject(test, reason, operation, *args):
        e.require(test not in rejected, "duplicate control " + test)
        try:
            operation(*args)
        except ValueError as exc:
            if str(exc) != reason:
                raise RuntimeError(f"{test} failed for a different reason: {exc}") from exc
        else:
            raise RuntimeError("incorrectly accepted " + test)
        rejected.add(test)

    def observation(test, reason, files):
        reject(test, reason, e.check_observation, files, ref.raw, "Linux")

    for mode in e.MODES:
        files = e.subset(archive, mode)
        result = e.decode(files["RESULT.json"])
        for key, value, reason in [
            ("terms", {}, "six declarations"),
            ("candidate_sha256", "invented", "selected candidate and toolchain"),
            ("kernel_commit", "invented", "selected candidate and toolchain"),
            ("mathlib_commit", "invented", "selected candidate and toolchain"),
            ("cache_files", 9715.0, "selected candidate and toolchain"),
            ("status", "running", "observation status or platform"),
            ("platform", "Darwin", "observation status or platform"),
        ]:
            observation(mode + key, reason, {**files, "RESULT.json": encode({**result, key: value})})

    def changed(test, reason, modify):
        data = deepcopy(result)
        modify(data)
        observation(test, reason, {**files, "RESULT.json": encode(data)})

    changed("extra", "real result fields", lambda x: x.update(untested=True))
    changed("missing", "six declarations", lambda x: x["terms"].pop(e.NAMES[1]))
    changed("skip", "fifteen commands", lambda x: x["commands"].pop("fresh-CoordinateProof"))
    changed("type", "term summary exact_sign", lambda x: x["terms"][e.NAMES[0]].update(type_root=103.0))
    changed("digest", "recorded digest fresh-CoordinateProof.stdout",
            lambda x: x["commands"]["fresh-CoordinateProof"].update(stdout="invented"))
    changed("zero", "command status fresh-CoordinateModel",
            lambda x: x["commands"]["fresh-CoordinateModel"].update(code=False))
    changed("false exit", "command status compile-ReversedSign",
            lambda x: x["commands"]["compile-ReversedSign"].update(code=True))
    changed("unmeasured", "duration fresh-CoordinateProof",
            lambda x: x["commands"]["fresh-CoordinateProof"].update(seconds=0.0))
    observation("missing log", "real file roster", {k: v for k, v in files.items() if k != "fresh-CoordinateProof.stderr"})
    observation("duplicate", "duplicate key status", {**files, "RESULT.json": b'{"status": "failed",' + files["RESULT.json"][1:]})
    reject("infinite", "nonfinite number", e.decode, b'1e99999')
    reject("NaN", "nonfinite number", e.decode, b'NaN')
    term = "term-exact_sign.stdout"
    observation("duplicate trust", "duplicate key trust", {**files, term: b'{"trust":0,' + files[term][1:]})

    def damaged(test, reason, modify):
        data = e.decode(files[term])
        modify(data)
        observation(test, reason, {**files, term: encode(data)})

    for k, value in (("axioms", []), ("name", e.NAMES[-1]), ("trust", 1025.0), ("owner", "unrelated")):
        damaged(k, "declaration identity exact_sign", lambda x: x.update({k: value}))
    damaged("string", "dependencies exact_sign", lambda x: x.update(closure=x["name"]))
    damaged("repeated", "dependencies exact_sign", lambda x: x["closure"].append(x["name"]))
    damaged("nodes", "expression nodes exact_sign", lambda x: x["frame"].update(nodes="x"))
    damaged("false root", "expression roots exact_sign", lambda x: x["frame"].update(typeRoot=False))
    damaged("equal roots", "expression roots exact_sign",
            lambda x: x["frame"].update(proofRoot=x["frame"]["typeRoot"]))
    damaged("index", "expression roots exact_sign", lambda x: x["frame"].update(proofRoot=len(x["frame"]["nodes"])))

    # Recompute the local digest and the term summary. The fixed stream must
    # still catch an altered declaration, message or signature.
    def substitute(test, key, raw):
        data = deepcopy(result)
        data["commands"][key]["stdout"] = e.sha(raw)
        if key == "term-exact_sign":
            data["terms"][e.NAMES[0]] = e.check_term("exact_sign", raw)
        name = key + ".stdout"
        e.require(files[name] != raw, "control changed no bytes")
        observation(test, "fixed stream " + name, {**files, name: raw, "RESULT.json": encode(data)})

    substitute("subterm", "term-exact_sign", files[term].replace(b"D1Whole", b"D2Whole", 1))
    substitute("partial", "compile-ReversedSign", b"ReversedSign.lean:7:2: error: Type mismatch exact_sign\n")
    substitute("direction", "compile-ReversedSign",
               files["compile-ReversedSign.stdout"].replace(b"1 < (make", b"1 > (make"))
    substitute("signature", "compile-CoordinateAudit", ("\n".join(e.NAMES) + "\n").encode())
    substitute("fresh noise", "fresh-CoordinateAudit", b"skipped\n")

    evidence = e.subset(archive, "evidence")
    model = ref.imports
    event = model["event"]
    work = Path(model["commands"]["download-release"]["cwd"])

    def prerequisite(test, reason, modify, logs=None):
        data = deepcopy(model)
        modify(data)
        altered = {**evidence, **(logs or {}), "RESULT.json": encode(data), "COMMANDS.json": encode(data["commands"])}
        reject(test, reason, e.check_acquisition, altered, model, event, work)

    prerequisite("skipped stage", "prerequisite stages", lambda x: x["stages"].pop("basic-fresh"))
    prerequisite("skipped process", "native command roster", lambda x: x["commands"].pop("fresh-JoinAudit"))
    prerequisite("stale", "prerequisite event", lambda x: x["event"].update(GITHUB_SHA="0"*40))
    prerequisite("modules", "prerequisite outputs", lambda x: x["facts"]["outputs"].pop("stock-objects/JoinProof.olean"))
    prerequisite("cache", "prerequisite verified_cache", lambda x: x["facts"]["verified_cache"].__setitem__(1, 1943.0))
    prerequisite("imported axioms", "prerequisite log_axioms", lambda x: x["facts"].update(log_axioms={}))
    prerequisite("failed", "native result compile-WrongRealValue",
                 lambda x: x["commands"]["compile-WrongRealValue"].update(returncode=True))
    prerequisite("not fresh", "command vector fresh-JoinAudit",
                 lambda x: x["commands"]["fresh-JoinAudit"]["argv"].remove("--fresh"))
    prerequisite("time", "duration compile-JoinProof",
                 lambda x: x["commands"]["compile-JoinProof"].update(elapsed_s=-1.0))
    for k in sorted(e.WRONG | {"compile-JointRead", "compile-BasicRead"}):
        fragment = b"Type mismatch Real Nat log make log 1 = 1 log 1 = 0\n"
        prerequisite("fragment " + k, "fixed native output " + k,
                     lambda x: x["commands"][k].update(stdout_sha256=e.sha(fragment)), {k + ".stdout": fragment})

    workers = e.subset(evidence, "real-verifier")
    argv = ref.workers["real-ordinary"]["argv"]

    def worker(test, reason, modify):
        data = deepcopy(ref.workers)
        modify(data)
        reject(test, reason, e.check_workers, {**workers, "COMMANDS.json": encode(data)}, ref.workers,
               work, Path(argv[4]).parent, argv[0])

    worker("single", "native command roster", lambda x: x.pop("real-optimized"))
    worker("flags", "command vector real-optimized", lambda x: x["real-optimized"]["argv"].remove("-O"))
    worker("wrong destination", "command vector real-ordinary",
           lambda x: x["real-ordinary"]["argv"].__setitem__(-1, x["real-optimized"]["argv"][-1]))
    worker("aborted", "native result real-ordinary", lambda x: x["real-ordinary"].update(reason="timed out"))
    worker("no samples", "resource samples", lambda x: x["real-optimized"].update(samples=False))

    # Disposable file fixtures only. There is no compiled-object credit here.
    with tempfile.TemporaryDirectory() as temp:
        directory = Path(temp).resolve()
        proof = directory / "CoordinateProof.olean"
        proof.write_bytes(b"fixture")
        wanted = {proof.name: e.sha(b"fixture")}
        e.check_folder(directory, wanted, "fixture")
        proof.write_bytes(b"changed")
        reject("changed bytes", "identity CoordinateProof.olean", e.check_folder, directory, wanted, "fixture")
        extra = directory / "ReversedSign.olean"
        extra.write_bytes(b"unexpected")
        reject("negative object", "fixture roster", e.check_folder, directory, wanted, "fixture")
        proof.unlink()
        proof.symlink_to(extra)
        reject("shadow", "regular input CoordinateProof.olean", e.read, proof)
        proof.unlink()
        extra.unlink()
        reject("absent", "fixture roster", e.check_folder, directory, wanted, "fixture")
    e.require(len(rejected) == 65, f"control count {len(rejected)}")
    print(f"Retained observations verified. Reader rejected {len(rejected)} alterations for the specified reasons.")


if __name__ == "__main__":
    main()
