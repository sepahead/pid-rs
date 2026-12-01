"""Read the complete kernel evidence or run the fixed count-order proof judge."""
import argparse
from hashlib import sha256
import gzip
import json
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
FIELD = "f41998317fecdbd7b1cbac20c281b6af137e2483985584e335fafd96675b49a5"
OFFER = "bdfa3896f86a8716be50e7cf936a9bd2f725cf9400d0eed48c8abe48e31c6fb4"
SCIENCE = "802b0056e4c87b45830a77e832bf809ba3e2bee658e9a627f8b5b099f907b0a0"
GRAPH = "d9e62d02ff4122d5cbd94fcfeb4d60677f1a9ed3f2c159a2a966b0f8642246fc"


def require(test, detail):
    if not test:
        raise ValueError(detail)


def digest(b):
    return sha256(b).hexdigest()


def restore(destination):
    source = HERE / "contract"
    manifest = (source/"FROZEN.json").read_bytes()
    require(digest(manifest) == FIELD, "fixed native field")
    (destination/"FROZEN.json").write_bytes(manifest)
    for name, expected in json.loads(manifest).items():
        path = source / (name+".source" if name == "TASK.md" else name)
        data = path.read_bytes()
        require(digest(data)==expected, "original protected file "+name)
        (destination/name).write_bytes(data)


def exact_records():
    canonical = (HERE/"observed/scientific.json").read_bytes()
    require(digest(canonical)==SCIENCE, "original complete scientific return")
    result = json.loads(canonical)
    require(result["pass"] is True and result["field"]==FIELD and result["candidate"]==OFFER, "accepted proof subject")
    selected=(HERE/"selected.json").read_bytes()
    require(digest(selected)==OFFER,"selected payload")
    program=runpy.run_path(str(HERE/"contract/interface.py"))["build"](
        (HERE/"contract/OrderProof.template").read_text(),json.loads(selected))
    require(program.encode()==(HERE/"OrderProof.lean").read_bytes() and digest(program.encode())==result["proof_sha"],"actual checked proof source")
    raw=gzip.decompress((HERE/"observed/complete-types-and-proofs.jsonl.gz").read_bytes())
    require(digest(raw)==GRAPH,"complete stored expressions")
    seen=set()
    for line in raw.splitlines(keepends=True):
        entry=json.loads(line)
        name=entry["name"]
        require(name not in seen and name in result["terms"],"unique known declaration")
        seen.add(name)
        m=result["terms"][name]
        frame=entry["frame"]
        require(digest(line)==m["sha256"] and len(line)==m["bytes"] and
                len(frame["nodes"])==m["nodes"] and frame["typeRoot"]==m["typeRoot"] and
                frame["proofRoot"]==m["proofRoot"] and entry["owner"]=="OrderProof" and
                entry["trust"]==1025 and entry["axioms"]==result["axioms"][name],
                "stored type, proof body, owner, trust and axioms "+name)
    require(len(seen)==len(result["terms"])==16,"complete theorem roster")
    return canonical


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean-root",type=Path,help="pinned Lean 4.34.1 Apple Silicon distribution")
    parser.add_argument("--event-objects",type=Path,help="13 original compiled inputs from the preceding count proof")
    parser.add_argument("--output",type=Path,help="new output directory for the selected native subject")
    parser.add_argument("--history",action="store_true",help="also rerun the three original rejected stock proposals")
    args=parser.parse_args()
    native_inputs=(args.lean_root,args.event_objects,args.output)
    require(all(native_inputs) or not any(native_inputs),"supply all three native paths together")
    require(not args.history or args.output,"history replay needs native paths")
    original=exact_records()
    with TemporaryDirectory(prefix="count-order-stock-") as scratch:
        field=Path(scratch)
        restore(field)
        if args.output:
            out=args.output.resolve()
            require(not out.exists(),"new native output required")
            out.mkdir(parents=True)
            prefix=[sys.executable,"-I","-S","-B"]
            if sys.flags.optimize:
                prefix.append("-O")
            command=[*prefix,str(field/"stock_judge.py"),FIELD]
            def run_subject(source, expected, folder, success):
                expected_bytes=expected.read_bytes()
                subject=digest(source.read_bytes())
                received=subprocess.run([*command,subject,str(source),str(folder),
                                         str(args.lean_root.resolve()),str(args.event_objects.resolve())],
                                        capture_output=True)
                (out/(folder.name+"-stdout")).write_bytes(received.stdout)
                (out/(folder.name+"-stderr")).write_bytes(received.stderr)
                require(received.returncode==(0 if success else 1) and (folder/"RESULT.json").read_bytes()==expected_bytes,
                        "full original native predicate "+folder.name)
            if args.history:
                for label in ("01","02","03"):
                    data=HERE/"history"/label
                    run_subject(data/"candidate.json",data/"original-result.json",out/("failed-"+label),False)
            run_subject(HERE/"selected.json",HERE/"observed/scientific.json",out/"accepted",True)
            require((out/"accepted/RESULT.json").read_bytes()==original,"exact selected return")
    print("PASS 16 stored theorem identities and complete expressions"+(" and selected native replay" if args.output else ""))


if __name__=="__main__":
    main()
