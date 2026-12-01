"""Frozen judge of the fixed finite categorical product panel."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
import json
from math import prod
import os
from pathlib import Path
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PY = "/opt/homebrew/bin/python3.14"
PROFILE = '(version 1)(allow default)(deny network*)(deny file-write*)(deny file-read* (subpath "/Users"))(deny process-fork)'
def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def check(test, label):
    if not test:
        raise ValueError(label)

def wire(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode()

def identity(seal):
    for rel, expected in seal["files"].items():
        check(digest(HERE / rel) == expected, "protected file " + rel)
    check(digest(Path(PY).resolve()) == seal["python"], "Python changed")
    check(digest(Path("/usr/bin/sandbox-exec")) == seal["sandbox"], "sandbox changed")

def qualified(doc, want, keys, zeta, total):
    check(type(doc) is dict and set(doc) == {"total","keys","zeta","values"}, "root")
    check(type(doc["total"]) is int and doc["total"] == total, "N")
    check(doc["keys"] == keys, "registry order")
    check(doc["zeta"] == zeta, "actual oriented order matrix")
    check(doc["values"] == want, "canonical products in order")
    return {n: Fraction(int(u), int(v)) for n,u,v in doc["values"]}

def expected(ar, word):
    tab,n,_ = ar["typed_rows"](json.loads(word)["rows"])
    base = ar["base_plans"](tab,n)
    ans = []
    for (scope,channel,key,_),plan in ar["projections"](base):
        f = ar["exact_product"](plan)
        ans.append([f"{scope}.{channel}.{key}",str(f.numerator),str(f.denominator)])
    return tab, n, ans

def controls(actual, keys, zeta, table, total):
    for scope in ("cumulative","atom"):
        for key in keys:
            a,b,c = (actual[f"{scope}.{ch}.{key}"] for ch in ("informative","misinformative","net"))
            check(a/b == c, "quotient")
    for row,key in zip(zeta,keys):
        for ch in ("informative","misinformative","net"):
            lower = prod((actual[f"atom.{ch}.{j}"] for j,bit in zip(keys,row) if bit == "1"), start=Fraction(1))
            check(lower == actual[f"cumulative.{ch}.{key}"], "recomposition")
    src,targ = Counter(),Counter()
    for k,c in table:
        src[k[:3]] += c
        targ[k[3]] += c
    direct = prod((Fraction(total*c,src[k[:3]]*targ[k[3]])**c for k,c in table),start=Fraction(1))
    check(direct == actual["cumulative.net.07"], "Shannon whole-source top")

def physical_controls(series, ar):
    a=series["asymmetric"]
    check(a["cumulative.informative.03"] == a["cumulative.net.03"] == Fraction(27,4), "asymmetric")
    check(a["cumulative.informative.04"] == a["cumulative.net.04"] == 1, "inactive independent coordinate")
    check(series["asymmetric-times-two"] == {k:v*v for k,v in a.items()}, "replication")
    constant=series["constant"]
    check(constant["cumulative.informative.03"] == constant["cumulative.misinformative.03"] == Fraction(27,4)
          and all(v==1 for k,v in constant.items() if ".net." in k), "separate nonsigned channels")
    bottom="01+02+04"
    nonunit={k:v for k,v in series["common"].items() if k.startswith("atom.") and v!=1}
    check(nonunit == {f"atom.informative.{bottom}":4, f"atom.net.{bottom}":4}, "only bottom survives")
    check(all(v==1 for v in series["one"].values()),"one observation")
    check(all(v==1 for k,v in series["product-full"].items() if ".net." in k), "independent target")
    check(any(v<1 for k,v in series["old-negative"].items() if k.startswith("atom.net.")), "strict negative atom")
    initial=series["tokens-123"]
    check(initial == series["token-target-renamed"],"target labels")
    for perm in permutations(range(3)):
        name = "tokens-"+ "".join(str(i+1) for i in perm)
        for k,v in series[name].items():
            scope,ch,node=k.split(".")
            converted=[]
            for mask in node.split("+"):
                n=int(mask,16)
                converted.append(sum(1<<perm[j] for j in range(3) if n & (1<<j)))
            old="+".join(format(i,"02x") for i in sorted(converted))
            check(initial[f"{scope}.{ch}.{old}"]==v,"source permutation")
    check(series["old-negative"] == series["old-relabel_negative"],"old relabel")
    check(series["old-replicate_unit"] == {k:v*v for k,v in series["old-unit"].items()},"old replication")

def main():
    attempt, mode, out = Path(sys.argv[1]).resolve(),sys.argv[2],Path(sys.argv[3]).resolve()
    check(mode in ("ordinary","optimized"),"mode")
    check((not __debug__) == (mode=="optimized"), "judge mode")
    out.mkdir(mode=0o700,exist_ok=False,parents=True)
    seal_path=HERE/"FROZEN.json"
    seal=json.loads(seal_path.read_bytes())
    reg=json.loads((attempt/"REGISTERED.json").read_bytes())
    check(reg["field"]==digest(seal_path) and reg["status"]=="registered before candidate","registration")
    payload=attempt/"reader.py"
    bound=json.loads((attempt/"PAYLOAD.json").read_bytes())["sha256"]
    check(digest(payload)==bound, "candidate identity")
    identity(seal)
    ar=runpy.run_path(str(HERE/"arithmetic.py"))
    keys0,matrix,_=ar["lattice"]()
    keys=["+".join(format(i,"02x") for i in k) for k in keys0]
    zeta=["".join(map(str,r)) for r in matrix]
    roster=json.loads((HERE/"ROSTER.json").read_bytes())
    raw=payload.read_text()
    series={}
    totals={}
    env={"PATH":"/usr/bin:/bin","LC_ALL":"C","TZ":"UTC"}
    command=["/usr/bin/sandbox-exec","-p",PROFILE,PY,"-I","-S","-B"]
    if mode=="optimized":
        command.append("-O")
    command.extend(["-c",raw])
    def call(word,kind):
        result=subprocess.run(command,input=word.read_bytes(),cwd="/",env=env,capture_output=True,timeout=10)
        for suffix, val in (("stdout", result.stdout),("stderr", result.stderr),("status",str(result.returncode).encode())):
            (out/f"{kind}-{word.stem}.{suffix}").write_bytes(val)
        return result
    for name, info in sorted(roster.items()):
        path=HERE/"words"/(name+".json")
        word=path.read_bytes()
        check(digest(path)==info["input"],"typed word digest")
        table,total,want=expected(ar,word)
        result=call(path,"accepted")
        check(result.returncode==0 and result.stderr==b"", name+" process")
        series[name]=qualified(json.loads(result.stdout),want,keys,zeta,total)
        totals[name]=total
        controls(series[name],keys,zeta,table,total)
        if "original_certificate" in info:
            old=HERE/"reports"/(name+".json")
            check(digest(old)==info["original_certificate"],"original certificate")
            fields=json.loads(old.read_bytes())["payload"]["coordinates"]
            check([[f["coordinate"],f["product"]["numerator"],f["product"]["denominator"]] for f in fields] == want, "original 108 fields")
    rejected=[]
    for path in sorted((HERE/"invalid").glob("*.json")):
        result=call(path,"rejected")
        check(result.returncode==2 and result.stdout==b"" and result.stderr==b"REJECT\n",path.name+" accepted")
        rejected.append(path.name)
    physical_controls(series,ar)
    check(totals["asymmetric-times-two"]==2*totals["asymmetric"] and len(series)==20 and len(rejected)==8, "roster size")
    check(digest(payload)==bound and digest(seal_path)==reg["field"],"identity on return")
    identity(seal)
    result={"field":reg["field"],"candidate":bound,"accepted":len(series),"refused":rejected,
            "weights":totals,"reduced_products":108*len(series),"reference_report_values":6*108,
            "ordered_binary_positions_per_word":324,"reconstructed_values":54*len(series),
            "source_permutations":6,"top_Shannon_products":len(series),"exposure":"all predetermined files visible"}
    (out/"ACCEPTED.json").write_bytes(wire(result))
    print(wire(result).decode(),end="")

if __name__=="__main__":
    main()
