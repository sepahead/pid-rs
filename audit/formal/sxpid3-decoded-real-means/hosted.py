"""Run the original acquisition and then the frozen six-declaration observer on Ubuntu."""
import argparse
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ORIGIN = HERE.parent / "decoded-real-log-import"
sys.path.insert(0,str(ORIGIN))
from bounded import Run, digest, require, save
import probe

PACKET = "4803012e8872ad434298c501daf4be0acaa2ae96672de0d513df4d7b667c0243"
PREREQUISITES = "cbee7f985ff7d4ac62eb5316f4160a641b20f70b881663694f7078ca8134bbfd"

def run(root):
    require(digest(HERE/"FROZEN.json")==PACKET and digest(ORIGIN/"BINDINGS.json")==PREREQUISITES,"protected input")
    for folder,files in ((ORIGIN,json.loads((ORIGIN/"BINDINGS.json").read_bytes())),
                         (HERE,json.loads((HERE/"FROZEN.json").read_bytes())["protected"])):
        for name,sha in files.items():
            require(Path(name).name==name and digest(folder/name)==sha,"registered source "+name)
    require(probe.main(root),"original imports, negative controls and fresh checks")
    work=root/"work"; evidence=root/"evidence"
    environment={"PATH":"/usr/local/bin:/usr/bin:/bin","TZ":"UTC","LC_ALL":"C.UTF-8","LEAN_NUM_THREADS":"1",
                 "GIT_CONFIG_NOSYSTEM":"1","GIT_CONFIG_GLOBAL":os.devnull,"GIT_TERMINAL_PROMPT":"0"}
    operations=evidence/"real-verifier"
    operations.mkdir()
    system=Run(operations,work,{})
    # The complete verifier runs in this one measured worker group. Child commands inherit its affinity.
    command=[sys.executable,"-I","-S","-B",HERE/"verify.py","--toolchain",work/"lean-4.34.1-linux",
             "--library",work/"mathlib","--objects",work/"stock-objects","--origin",ORIGIN,
             "--candidate",HERE/"CoordinateProof.lean","--output",root/"real-ordinary"]
    command=[str(arg) for arg in command]
    for mode in ("ordinary","optimized"):
        attempt=command.copy()
        if mode=="optimized":
            attempt.insert(2,"-O");attempt[-1]=str(root/"real-optimized")
        system.command("real-"+mode,attempt,work,environment,secs=1500)
    a=json.loads((root/"real-ordinary/RESULT.json").read_bytes())
    b=json.loads((root/"real-optimized/RESULT.json").read_bytes())
    require(a["status"]==b["status"]=="passed" and a["terms"]==b["terms"] and a["candidate_sha256"]==b["candidate_sha256"],"two native observations")
    save(evidence/"REAL-VALUES.json",{"status":"passed","names":list(a["terms"]),"candidate_sha256":a["candidate_sha256"],
        "kernel":a["kernel_commit"],"mathlib":a["mathlib_commit"],"event":os.environ.get("GITHUB_SHA")})

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,required=True)
    run(parser.parse_args().root.resolve(strict=True))
