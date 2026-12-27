"""Compare every requested coordinate and label. See positions.md."""
from pathlib import Path
import runpy
import sys
import json
import numpy as np


HERE = Path(__file__).resolve().parent
x = runpy.run_path(str(HERE/"measure.py"))
y = runpy.run_path(str(HERE/"cross.py"))
need = x["need"]


def same(a,b,what):
    need(np.array_equal(a,b), "changed " + what)


def controls():
    for what, a, b in (("mask", [True,False], [False,True]),
                       ("coordinate", [[0,1,1]], [[1,0,1]]),
                       ("label", [1,2], [2,1]),
                       ("size", [0], [0,0])):
        try:
            same(a,b,what)
        except ValueError as exc:
            need(str(exc) == "changed " + what, "refusal reason")
        else:
            raise ValueError("unrefused " + what)
    print("four changed inputs refused", flush=True)


def check(ref, extra, records, rec, heads, meta):
    obj = [x["REF"]["image"](ref, records[v]) for v in ("uni","t1")]
    obj.append(x["REF"]["image"](extra, rec))
    raw = [y["decode"](ref, records[k], h) for k,h in zip(("uni","t1"), heads, strict=True)]
    raw.append(y["decode"](extra, rec, meta))
    data = [np.asanyarray(o.dataobj) for o in obj]
    mask = np.isfinite(data[0]) & np.isfinite(data[1]) & (data[1]>0)
    pos = np.argwhere(mask)
    other = np.vstack(np.nonzero(raw[1][0]>0))
    same(pos.T,other,"coordinate")
    for d in (0,1):
        a,b = data[d][mask],raw[d][0][tuple(other)]
        same(a,b,"sample")
        for k in (2,4,8):
            same(x["REF"]["ranks"](a,k)[0],y["cuts"]["cut"](b,k)[0],"label")
    for j,key in ((1,"sform"),(2,"qform")):
        f, g = [getattr(o,"get_"+key)() for o in obj[1:]]
        i,_ = x["indices"](pos, x["conversion"](f,g))
        h,_ = y["translate"](other,raw[1][j],raw[2][j])
        same(i.T,h,"coordinate")
        if j==1:
            main,second = i,h
        else:
            alt,alt2 = i,h
    attempts = 0
    for name, shift in x["TWEAKS"].items():
        i = alt if name=="alternate" else main+np.array(shift,dtype=np.int32)
        h = alt2.copy() if name=="alternate" else second.copy()
        if name[0].isdigit():
            h[int(name[0])] += int(name[1:])
        same(i.T,h,"coordinate")
        ok, v, _ = x["samples"](data[2],i)
        w, good, _, _ = y["values"](raw[2][0],h)
        same(ok,good,"mask")
        a,b = v[ok],w[good]
        same(a,b,"value")
        if name=="scanner":
            rule = x["thresholds"](a,4)
            compare = y["four"](b)
            for k in (2,4,8):
                same(x["REF"]["ranks"](a,k)[0],y["cuts"]["cut"](b,k)[0],"label")
        same(x["assign"](a,rule),compare(b),"label")
        attempts += 1
    need(attempts==8, "all variants")
    return len(pos)


def main():
    x["read"](HERE/"positions.md", "fa451862e2fb1866c86e66ac22a3a250159ce4a678720d8f04009c9427889de0")
    controls()
    ref, extra = map(Path, sys.argv[1:])
    pairs, roster = x["roster"]()
    heads = y["get"](HERE.parent/"headers.json","a47cc272036c76ebf30732471f6fa06bd70a53b78f5c1d8fcb259aba189ed70b")
    meta = json.loads(x["read"](HERE/"headers.json", x["HEAD"]))
    total = 0
    for key, rec in sorted(roster.items()):
        n = check(ref,extra,pairs[key],rec,heads[key],meta[rec[0]])
        need(0<n<=8_000_000, "size")
        print(key, n, flush=True)
        total += n
    need(total==41_329_843, "total")
    print("12 visits, 41329843 reference positions and 96 ordered comparisons")


if __name__=="__main__":
    main()
