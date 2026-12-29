"""Separate a complete projection into one file per simulator release."""
import argparse
from pathlib import Path
import runpy

lib = runpy.run_path(str(Path(__file__).with_name("histories.py")))
need = lib["need"]
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("source", type=Path)
p.add_argument("destination", type=Path)
args = p.parse_args()
data = lib["read"](args.source)
need(len(data) == 80, "run count")
args.destination.mkdir()
for build in lib["BUILDS"]:
    group = {name: entry for name, entry in data.items() if name.startswith(build+"-")}
    need(len(group) == 40, "per build")
    result = args.destination / f"returns-{build}.json"
    result.write_bytes((lib["encode"](group)+"\n").encode())
    print(build, lib["digest"](result))
runs = lib["load"](args.destination)
print("Same histories across builds", runs["3.10.0"] == runs["3.11.0"])
