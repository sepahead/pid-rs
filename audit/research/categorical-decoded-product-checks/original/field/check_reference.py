"""Qualify fixed evaluator predicates and show how false results are refused."""
import copy
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys

root=Path(__file__).resolve().parent
j=runpy.run_path(str(root/"judge.py"))
a=runpy.run_path(str(root/"arithmetic.py"))
nodes,z,_=a["lattice"]()
keys=["+".join(format(i,"02x") for i in k) for k in nodes]
zeta=["".join(map(str,k)) for k in z]
ret={}
for path in sorted((root/"words").glob("*.json")):
    table,n,expected=j["expected"](a,path.read_bytes())
    obj=dict(total=n,keys=keys,zeta=zeta,values=expected)
    ret[path.stem]=j["qualified"](obj,expected,keys,zeta,n)
    j["controls"](ret[path.stem],keys,zeta,table,n)
j["physical_controls"](ret,a)
rejected=[]
def refuses(label,fn):
    try:
        fn()
    except (ValueError,KeyError):
        rejected.append(label)
    else:
        raise RuntimeError("ineffective negative case "+label)
for label,field,mut in (
    ("bool-total","total",True),("unknown-field","excess",1),("reversed-names","keys",keys[::-1]),
    ("doubled-coefficient","zeta",["2"+zeta[0][1:]]+zeta[1:]),
    ("transposed-order","zeta",["".join(r[i] for r in zeta) for i in range(18)]),
    ("dropped-sign","values",[[name, str(max(int(num),int(den))),den] for name,num,den in expected]),
    ("unreduced","values",[[name,str(2*int(num)),str(2*int(den))] for name,num,den in expected]),
    ("permuted-fields","values",expected[::-1]),("truncated","values",expected[:-1])):
    bad=copy.deepcopy(obj)
    bad[field]=mut
    refuses(label,lambda:j["qualified"](bad,expected,keys,zeta,n))
probe="import pathlib,sys;\ntry: pathlib.Path(sys.argv[1]).read_bytes()\nexcept PermissionError: print('unreadable')\nelse: raise SystemExit(3)"
q=subprocess.run(["/usr/bin/sandbox-exec","-p",j["PROFILE"],j["PY"],"-I","-S","-B","-c",probe,str(root/"TASK.md")],capture_output=True,cwd="/",env={"PATH":"/usr/bin:/bin","LC_ALL":"C","TZ":"UTC"},timeout=10)
if (q.returncode,q.stdout,q.stderr)!=(0,b"unreadable\n",b""):
    raise RuntimeError((q.returncode,q.stdout,q.stderr))
print(json.dumps({"mutation_rejections":rejected,"sandbox_author_files":q.stdout.decode().strip(),"reference_panel":len(ret)}))
