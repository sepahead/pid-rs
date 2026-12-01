"""Rebuild four strict scientific controls and exercise the full three-table reader."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent.parent


def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(",",":"))+"\n").encode()


def main():
    py=[sys.executable,"-I","-S","-B"]+(["-O"] if sys.flags.optimize else [])
    reader=ROOT/"reference/judge.py"
    words=ROOT/"tables"
    native=ROOT/"observed/stock-108.txt"
    records={}
    with tempfile.TemporaryDirectory(prefix="product-table-controls-") as temp:
        directory=Path(temp)
        for name in ("duplicate","correlation","different-total"):
            shutil.copytree(words,directory/name)
        shutil.copyfile(words/"chain-2.json",directory/"duplicate/chain-3.json")
        changed=directory/"correlation/chain-1.json"
        obj=json.loads(changed.read_bytes())
        for i,d in ((0,1),(1,-1),(2,-1),(3,1)):
            r=obj['rows'][i];r['count']=str(int(r['count'])+d)
        changed.write_bytes(canonical(obj))
        scaled=directory/"different-total/chain-1.json"
        obj=json.loads(scaled.read_bytes())
        for r in obj["rows"]:r["count"]=str(2*int(r["count"]))
        scaled.write_bytes(canonical(obj))
        false_native=directory/"false-native.txt"
        lines=native.read_text().splitlines();s=lines[0].split();s[-1]=str(int(s[-1])+1);lines[0]=" ".join(s)
        false_native.write_text("\n".join(lines)+"\n")
        for name,base,point,error in (
            ("duplicate",directory/"duplicate",native,"all 324 comparisons"),
            ("correlation",directory/"correlation",native,"exact four-way factorization"),
            ("different-total",directory/"different-total",native,"total 256"),
            ("wrong-native-value",words,false_native,"all original 108 decoded source count evaluations")):
            p=subprocess.run(py+[str(reader),str(base),str(point)],capture_output=True,timeout=35)
            if p.returncode!=1 or error.encode() not in p.stderr or p.stdout:
                raise ValueError("Wrong original response for "+name)
            records[name]=error
    print(json.dumps(records,sort_keys=True,indent=2))


if __name__=="__main__":
    main()
