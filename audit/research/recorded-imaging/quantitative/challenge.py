"""Replay the released header fields and test the boundaries in recheck.md."""
from copy import deepcopy
from decimal import localcontext
from hashlib import sha256
import itertools
import json
from pathlib import Path
import runpy
import sys
import tempfile

import nibabel as nib
import numpy as np


HERE = Path(__file__).resolve().parent
maps, cuts, verify = [runpy.run_path(str(HERE / (stem+".py")))
                      for stem in ("maps", "cuts", "verify")]
need = maps["need"]


def reject(reason, call, *args):
    try:
        call(*args)
    except ValueError as exc:
        need(str(exc) == reason, f"expected {reason}, got {exc}")
        print("rejected", reason)
        return
    raise RuntimeError("accepted change to " + reason)


def inspect(directory):
    raw = (HERE / "headers.json").read_bytes()
    need(sha256(raw).hexdigest() ==
         "a47cc272036c76ebf30732471f6fa06bd70a53b78f5c1d8fcb259aba189ed70b", "header record")
    saved = json.loads(raw)
    pinned = maps["pinned"]()
    need(saved.keys() == pinned.keys(), "header visits")
    for key,pair in pinned.items():
        first, second = [maps["image"](directory, pair[v]) for v in ("uni","t1")]
        meta = maps["geometry"](first,second)
        for label, obj, hdr in zip(["uni","t1"], [first,second], saved[key], strict=True):
            name, _, digest = pair[label]
            need((name, digest) == (hdr["name"], hdr["digest"]), "file")
            need(hdr["shape"] == meta["size"] and "".join(hdr["axis"]) == meta["axis"], "axes")
            need(hdr["units"] == list(obj.header.get_xyzt_units()) and
                 hdr["spacing"] == list(obj.header.get_zooms()), "voxel metadata")
            need((hdr["dtype"], hdr["scale"], hdr["offset"]) ==
                 (obj.get_data_dtype().str, obj.dataobj.slope, obj.dataobj.inter), "calibration")
            for title, fn in (("sform",obj.get_sform), ("qform",obj.get_qform)):
                arr, code = fn(coded=True)
                need(hdr[title] == [int(code), arr.tolist()], "coordinates")
    print("50 headers and 25 paired geometries")
    name, size, digest = pair["uni"]
    reject("input bytes "+name, maps["image"], directory, (name,size,"0"*64))
    reject("map hash", cuts["read"], directory/name, size, "0"*64)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"bad.nii"
        copy = nib.load(directory/name)
        header = copy.header
        header.set_slope_inter(2.0, 3.0)
        # Reuse the header and extension bytes only. The reader stops at scaling.
        with path.open("xb") as f:
            header.write_to(f)
        reject("data type and scaling", maps["image"], path.parent,
               (path.name,path.stat().st_size,sha256(path.read_bytes()).hexdigest()))
    geo = maps["geometry"]
    crooked = nib.Nifti1Image(np.zeros((3,4,5)), np.eye(4))
    reject("paired dimensions", geo, first, crooked)
    for reason, changes in (("transform orientation","flip"), ("corner displacement","shift")):
        bad = nib.load(directory/name)
        t = bad.get_sform()
        if changes == "flip":
            t[:3,0] *= -1
        else:
            t[0,3] += 0.02
        bad.set_sform(t,code=1)
        reject(reason, geo, first, bad)
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp)/"bad.json"
        bad.write_text(json.dumps({next(iter(saved)): []}))
        reject(str(bad),verify["read"],str(bad),verify["TABLES"])


def ranks():
    done = 0
    for n in range(1,10):
        for v in itertools.combinations_with_replacement(range(4),n):
            for x in (v, v[::-1]):
                for k in (2,4,8):
                    expected = [k*sum(int(t <= a)+int(t < a) for t in x)//(2*n) for a in x]
                    first, p = maps["ranks"](np.array(x), k)
                    second, q = cuts["cut"](np.array(x), k)
                    need(first.tolist() == second.tolist() == expected and p == q, "cut levels")
                    done += 1
    need(done == 4284, "number of rank checks")
    print(done,"rank comparisons")
    x = np.arange(8).reshape((2,2,2))
    t = x+1
    result = maps["measured"](x.ravel(),t.ravel())
    result["geometry"] = {"size": list(x.shape)}
    need(cuts["verify"](x,t,result) == 6,"cut control")
    for field, reason in (("mask","retained positions"), ("table","exact paired counts"),
                          ("bands","band roster"),("boundary","ties")):
        bad = deepcopy(result)
        row = bad["primary"]
        if field == "mask":
            row[field] = "0"*64
        elif field == "table":
            row["bands"]["4"][field][0][0] -= 1
            row["bands"]["4"][field][0][2] += 1
        elif field == "bands":
            del row[field]["8"]
        else:
            row["bands"]["4"]["time"][field] += 1
        reject(reason, cuts["verify"], x,t,bad)


def arithmetic():
    example = verify["read"]("tables.json", verify["TABLES"])
    result = verify["read"]("results.json", verify["RESULTS"])
    key = sorted(example)[0]
    table = example[key]["primary"]["bands"]["4"]["table"]
    entry = result["visits"][key+"/primary/4"]
    verify["check_table"](table,entry)
    for reason, route, new in [
        ("loss", ("errors","optimal"), 0),
        ("labels", ("errors","assign"), [0,1,2,3]),
        ("arithmetic interval", ("upper_limits","G2"), [0,0]),
        ("all tolerances", ("certifies_percent","G2"), [20,30,50]),
        ("by band", ("errors","row_errors"), [0,1453,404,0])]:
        bad = deepcopy(entry)
        first, second = route
        bad[first][second] = new
        reject(reason, verify["check_table"], table,bad)
    omitted = dict(result["visits"])
    del omitted[key+"/primary/4"]
    reject("person visits", verify["pooled"], omitted, result["common"])


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 65
        arithmetic()
        ranks()
        inspect(Path(sys.argv[1]))
    print("Release challenges complete")
