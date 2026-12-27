"""Read all twelve additional MPM files, from the pinned zip directory.

A sparse work file reconstructs only the requested byte ranges. To
replay offline retain the cache. Use a fresh destination every time.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import runpy
import tempfile
import zipfile


HERE = Path(__file__).resolve().parent
load = runpy.run_path(str(HERE.parent / "retrieve.py"))
inputs = runpy.run_path(str(HERE / "measure.py"))
need = inputs["need"]


def extract(cache, dest, offline):
    pairs, extra = inputs["roster"]()
    cache.mkdir(exist_ok=True, parents=True)
    total = load["TOTAL"]
    tail = load["selected"](cache, total-2**20, 2**20, offline)
    need(sha256(tail).hexdigest() == load["API"]["TOC"], "archive directory")
    with tempfile.TemporaryFile(dir=cache) as f:
        f.seek(total-len(tail))
        f.write(tail)
        f.flush()
        with zipfile.ZipFile(f) as z:
            names = z.namelist()
            need(len(names) == len(set(names)) == 619, "archive roster")
            available = {name.rsplit("/", 1)[0] for name in names if name.endswith("/mpm_T1.nii.gz")}
            need(len(available) == 16 and available & pairs.keys() == extra.keys()
                 and available - pairs.keys() == load["API"]["MISSING"], "visits")
            print("No MPM among reference pairs", json.dumps(sorted(pairs.keys()-available)))
            print("No MP2RAGE pair", json.dumps(sorted(available-pairs.keys())))
            dest.mkdir(exist_ok=False, parents=True)
            for i, (name, size, digest) in enumerate(extra.values(), 1):
                info = z.getinfo(name)
                need(info.file_size == size and 0 < info.compress_size < 80_000_000, "file length")
                data = load["selected"](cache, info.header_offset, info.compress_size+1024,
                                        offline, max_length=80_001_024)
                f.seek(info.header_offset)
                f.write(data)
                f.flush()
                image = z.read(info)
                need(len(image) == size and sha256(image).hexdigest() == digest, "image bytes")
                target = dest / name
                target.parent.mkdir(exist_ok=True, parents=True)
                with target.open("xb") as out:
                    out.write(image)
                print(i, name, flush=True)
    print("Selected 12 members. Other image bytes were not validated.")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("cache", type=Path)
    args.add_argument("destination", type=Path)
    args.add_argument("--offline", action="store_true")
    req = args.parse_args()
    extract(req.cache, req.destination, req.offline)
