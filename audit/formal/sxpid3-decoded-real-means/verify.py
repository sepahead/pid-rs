"""Check the frozen real-valued statements and retain native proof expressions.

Supply stock Lean 4.34.1, the pinned Mathlib checkout and the 25 rebuilt
original modules. The hosted driver establishes those prerequisites first.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
NAMES = ("sample_positive", "point_positive", "mean_from_counts", "exact_sign", "signed_atom", "returned_mean")
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}

def require(truth, detail):
    if not truth:
        raise ValueError(detail)

def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def validate_payload(path):
    fields = re.split(r"(@@[a-zA-Z_]+@@)", (HERE / "CoordinateProof.template").read_text())
    match = re.fullmatch("".join("(.*?)" if part.startswith("@@") else re.escape(part)
                                 for part in fields), path.read_text(), re.DOTALL)
    require(match is not None, "changed statement or header")
    forbidden = r"#|\b(?:sorry|sorryAx|admit|axiom|unsafe|partial|native_decide|ofReduceBool|ofReduceNat|implemented_by|extern|elab|macro|syntax|initialize|run_cmd|run_tac|set_option|set_option_linter|attribute|def|instance|import|end|IO|Lean)\b"
    for i, block in enumerate(match.groups()):
        require(block.strip() and not re.search(forbidden, block), "undeclared proof input")
        for line in block.splitlines():
            if line and not line[0].isspace():
                require(i == 0 and line.startswith("private theorem "), "payload declaration")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("toolchain","library","origin","candidate","output"):
        parser.add_argument("--"+name, type=Path, required=True)
    parser.add_argument("--objects", type=Path, action="append", required=True)
    args = parser.parse_args()
    args.output.mkdir(mode=0o700)
    out = args.output.resolve()
    src, obj = out / "source", out / "objects"
    src.mkdir(); obj.mkdir()
    records = {}
    summary = {"status":"incomplete","commands":records,"terms":{}}
    def save():
        (out/"RESULT.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
    try:
        frozen=json.loads((HERE/"FROZEN.json").read_bytes())
        for n,h in frozen["protected"].items():
            require(digest(HERE/n)==h,"frozen "+n)
        validate_payload(args.candidate)
        origin = args.origin.resolve()
        require(digest(origin/"origins.json")==frozen["origins_sha256"],"origin")
        pins=json.loads((origin/"origins.json").read_bytes())
        for n,h in (pins["linux_bins"] if platform.system()=="Linux" else frozen["darwin_bins"]).items():
            require(digest(args.toolchain/"bin"/n)==h,"stock "+n)
        binary=args.toolchain.resolve()/"bin"
        require(subprocess.check_output([binary/"lean","--githash"],text=True).strip()==pins["stock_commit"],"kernel commit")
        for root,rev in [(args.library,pins["source_commit"]),*((args.library/".lake/packages"/name,rev)
                          for name,rev in pins["package_revisions"].items())]:
            require(subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],text=True).strip()==rev,"source "+root.name)
        require(digest(args.library/"lake-manifest.json")==pins["manifest_sha256"],"library manifest")
        sys.path.insert(0,str(origin))
        import probe
        cache=probe.check_target_cache(args.library.resolve(),pins)
        roots=[obj,*[x.resolve() for x in args.objects],*[x for x in cache.values() if x.is_dir()]]
        require(all(root.is_dir() for root in roots),"compiled paths")
        for module in pins["stock_compile_order"]:
            require(sum((root/(module+".olean")).is_file() for root in roots)==1,"one compiled prerequisite "+module)
        env={"PATH":str(binary)+":/usr/bin:/bin","LEAN_PATH":os.pathsep.join(map(str,roots)),
             "LEAN_NUM_THREADS":"1","HOME":str(out),"LC_ALL":"C","TZ":"UTC"}
        def command(label,argv,expected=0,more=None):
            stdout, stderr=out/(label+".stdout"),out/(label+".stderr")
            start=time.monotonic()
            with stdout.open("xb") as so,stderr.open("xb") as se:
                run=subprocess.run(argv,env={**env,**(more or {})},cwd=src,stdin=subprocess.DEVNULL,
                                   stdout=so,stderr=se,timeout=600)
            records[label]={"code":run.returncode,"seconds":time.monotonic()-start,
                            "stdout":digest(stdout),"stderr":digest(stderr)}
            save()
            require(run.returncode==expected and stderr.stat().st_size==0,label)
            return stdout.read_bytes()
        def compile_(name,expected=0):
            return command("compile-"+name,[binary/"lean","-j","1","-DwarningAsError=true","-R",str(src),
                           "-o",str(obj/(name+".olean")),name+".lean"],expected)
        for name in ("CoordinateModel","FixedSourceControls","CoordinateProof","CoordinateAudit","ReversedSign","CoordinateRecords"):
            shutil.copyfile(args.candidate if name=="CoordinateProof" else HERE/(name+".lean"),src/(name+".lean"))
        for name in ("FixedSourceControls","CoordinateModel","CoordinateProof","CoordinateAudit"):
            raw=compile_(name)
            require((obj/(name+".olean")).is_file(),"missing "+name)
            if name=="CoordinateAudit":
                ax=probe.read_axioms(raw,tuple("A2.RealValues."+k for k in NAMES))
            else:
                require(not raw.strip(), "unexpected output "+name)
            require(not command("fresh-"+name,[binary/"leanchecker","--fresh",name]).strip(),"fresh "+name)
        bad=compile_("ReversedSign",1).decode()
        require(bad.count(": error:")==1 and re.search(r"ReversedSign\.lean:7:\d+: error:",bad)
                and "type mismatch" in bad.lower() and "unknown" not in bad.lower()
                and "exact_sign" in bad and not (obj/"ReversedSign.olean").exists(),"reversed inequality")
        for short in NAMES:
            name="A2.RealValues."+short
            raw=command("term-"+short,[binary/"lean","-j","1","-DwarningAsError=true","-R",str(src),"CoordinateRecords.lean"],
                        more={"A2_DECLARATION":name})
            data=json.loads(raw)
            frame=data["frame"]
            require(data["name"]==name and data["owner"]=="CoordinateProof" and data["trust"]==1025
                    and set(data["axioms"])<=ALLOWED and data["axioms"]==ax[name] and name in data["closure"], "theorem "+name)
            require(bool(frame["nodes"]) and all(isinstance(frame[k],int) and 0<=frame[k]<len(frame["nodes"])
                    for k in ("typeRoot","proofRoot")),"full expressions "+name)
            summary["terms"][name]={"nodes":len(frame["nodes"]),"type_root":frame["typeRoot"],"proof_root":frame["proofRoot"],
                "axioms":data["axioms"],"closure_count":len(data["closure"]),"full_record_sha256":hashlib.sha256(raw).hexdigest()}
        summary.update(status="passed",candidate_sha256=digest(args.candidate),kernel_commit=pins["stock_commit"],
                       mathlib_commit=pins["source_commit"],cache_files=9715,platform=platform.system())
        save()
    except BaseException as exc:
        summary["detail"]=str(exc);save();raise

if __name__=="__main__":
    main()
