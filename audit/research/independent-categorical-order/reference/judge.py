"""Read original categorical words and test exact order and the two-coordinate obstruction."""
from fractions import Fraction
from hashlib import sha256
from itertools import product
from pathlib import Path
import importlib.util
import json
import sys


def load(name):
    path=Path(__file__).with_name(name+".py")
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def require(t,msg):
    if not t:raise ValueError(msg)


def finite_lower():
    # Six real coordinates can have at most six distinct ordered ranks. Enumerate ties as well.
    masks={}
    valid=canonical=0
    for values in product(range(6),repeat=6):
        if set(values)!=set(range(max(values)+1)):continue
        canonical+=1
        left,right=values[:3],values[3:]
        if any(left[i]>right[j] for i in range(3) for j in range(3) if i!=j):continue
        mask=sum(1<<i for i in range(3) if left[i]>right[i])
        masks[mask]=masks.get(mask,0)+1
        valid+=1
    require(set(masks)=={0,1,2,4} and all((a|b)!=7 for a in masks for b in masks),"two arbitrary tied scalar coordinates wrongly suffice")
    return {"six-object-total-preorders":canonical,"obey-six-cross-inequalities":valid,
            "reversed-diagonal-masks":dict(sorted(masks.items())),"two_can_reverse_all_three":False}


def main(word_dir,native_path):
    w=load("wire")
    arithmetic=load("arithmetic")
    keys,_,_=arithmetic.lattice()
    require(len(keys)==18 and len(set(keys))==18,"original registry domain")
    bitsets=[{p for p in range(8) if any((p&m)==m for m in family)} for family in keys]
    expected={(i,j) for i,S in enumerate(bitsets) for j,T in enumerate(bitsets) if S<=T}
    require(len(expected)==129,"source order orientation")
    raw=[]
    native_lines=[]
    details=[]
    for ix,name in enumerate(["chain-1.json","chain-2.json","chain-3.json"]):
        payload=(word_dir/name).read_bytes()
        rows=w.decode(payload)
        require(w.encode(rows)==payload,"original wire canonical round trip")
        decoded=json.loads(payload)
        typed=arithmetic.typed_rows(decoded["rows"])
        require(len(rows)==16,"exactly sixteen positive cells")
        table={(tuple(s[0] for s in key[:3]),key[3][0]):c for key,c in rows}
        N=sum(table.values())
        require(N==256 and len(table)==16,"total 256, unique complete cells")
        require(typed[1]==N and len(typed[0])==16,"original independent six-table typed_rows")
        source_levels=tuple(product("01",repeat=3))
        require(set(table)==set(product(source_levels,"01")),"all sixteen keys")
        source=[[sum(c for (s,t),c in table.items() if s[i]==v) for v in "01"] for i in range(3)]
        target=[sum(c for (s,t),c in table.items() if t==v) for v in "01"]
        require(target==[128,128],"independent fair target")
        require(sorted(m[0] for m in source)==[32,128,224],"exact three source marginal roles")
        for (s,t),c in table.items():
            prod=target[int(t)]
            for i,v in enumerate(s):prod*=source[i][int(v)]
            require(c*N**3==prod,"exact four-way factorization")
        profiles=[]
        for i,S in enumerate(bitsets):
            row=[]
            for tj,t in enumerate("01"):
                v=sum(c for (s,u),c in table.items()
                      if u==t and sum(1<<j for j,val in enumerate(s) if val=="0") in S)
                row.append(v)
            u=sum(row)
            require(all(k>0 and k*N==u*target[j] for j,k in enumerate(row)),"signed local neutral")
            for tj,v in enumerate(row):native_lines.append(f"{ix} {i} {tj} {N} {u} {target[tj]} {v}")
            profiles.append(row[0])
        raw.append(profiles)
        details.append({"file":name,"bytes":len(payload),"sha256":sha256(payload).hexdigest(),"source-marginals":source,
                        "target-marginal":target,"N":N,"first-target-counts":profiles,
                        "direct-true-pairs":sum(1 for u in profiles for v in profiles if u<=v)})
    def comparisons(which):
        return {(i,j) for i in range(18) for j in range(18) if all(raw[k][i]<=raw[k][j] for k in which)}
    actual=comparisons((0,1,2))
    require(actual==expected,"all 324 comparisons on three independent files")
    missing=[]
    for ix in range(3):
        observed=comparisons([j for j in range(3) if j!=ix])
        extra=sorted(observed-expected)
        require(bool(extra) and not expected-observed,"two distinct count files cannot recover the complete order")
        missing.append({"omitted":ix+1,"new-false-positions":extra})
    worst=min(max(row[i]-row[j] for row in raw) for i in range(18) for j in range(18) if (i,j) not in expected)
    require(worst>=19,"lower-bound-in-numerator")
    native="\n".join(native_lines)+"\n"
    require(native==native_path.read_text(),"all original 108 decoded source count evaluations")
    lower=finite_lower()
    print(json.dumps({"admitted":details,"registry":keys,"true":len(actual),"false":324-len(actual),"worst-certificate-count-margin":worst,
         "deletions":missing,"finite_lower":lower,"stock_called":len(native_lines),"stock_numeric_lines_sha256":sha256(native.encode()).hexdigest()},
         sort_keys=True,indent=2))


if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
