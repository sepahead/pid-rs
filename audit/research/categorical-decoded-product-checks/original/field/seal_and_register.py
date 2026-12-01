from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import subprocess
import sys
root=Path(__file__).resolve().parent
def sha(p):
    return sha256(p.read_bytes()).hexdigest()
def put(p, v):
    with p.open("x") as f:
        json.dump(v,f,indent=2,sort_keys=True)
        f.write("\n")
qualification=[]
for opts in ([],["-O"]):
    r=subprocess.run([sys.executable,"-I","-S","-B",*opts,str(root/"check_reference.py")],capture_output=True,timeout=30,check=True)
    if r.stderr:
        raise RuntimeError(r.stderr)
    qualification.append(json.loads(r.stdout))
if qualification[0]!=qualification[1] or len(qualification[0]["mutation_rejections"])!=9:
    raise RuntimeError("preflight mismatch")
put(root/"QUALIFICATION.json",qualification)
protected=[p for p in root.rglob("*") if p.is_file()]
seal={"purpose":"exposed finite comparison of two ways to compute 108 categorical products","created_utc":datetime.now(timezone.utc).isoformat(),
      "files":{p.relative_to(root).as_posix():sha(p) for p in sorted(protected)},
      "toolchain":sys.version,"python":sha(Path(sys.executable).resolve()),"sandbox":sha(Path("/usr/bin/sandbox-exec")),
      "first_routes":sha(root.parent/"ROUTES-BEFORE-CANDIDATES.md"),"primary_sources":sha(root.parent/"READ-SOURCES.json"),
      "write_scope":"one reader.py per registered attempt","judge":"judge.py","limits":"300 s monitored group, 1 GiB total sampled resident memory, 10 s per word, 4 attempts",
      "selection":"first two-mode pass; retain every attempt; no selection-unbiased empirical or independent human inference"}
put(root/"FROZEN.json",seal)
d=root.parent/"finite-attempts"/"A01"
d.mkdir(parents=True,mode=0o700)
put(d/"REGISTERED.json",{"field":sha(root/"FROZEN.json"),"status":"registered before candidate","route":"independent source-coordinate antichains, invert single-observation products, then multiply","created_utc":datetime.now(timezone.utc).isoformat()})
print(sha(root/"FROZEN.json"),sha(d/"REGISTERED.json"))
