"""Retrieve only the selected zip entries. Never validate the other member data.

A range-capable server, curl and a sparse-file-capable work volume are useful
here. The work directory is a cache, not a complete archive. Use --offline
to repeat with only saved ranges. The destination directory must be new.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import runpy
import subprocess
import tempfile
import zipfile


HERE = Path(__file__).resolve().parent
API = runpy.run_path(str(HERE / "maps.py"))
URL = "https://zenodo.org/records/4590281/files/TH2_alldata.zip?download=1"
TOTAL = API["TOTAL"]
need = API["need"]


def selected(cache, start, length, offline, *, max_length=9_004_999):
    end = start+length-1
    need(0 <= start <= end < TOTAL and 0 < length <= max_length <= 80_001_024, "range bounds")
    name = f"{start}-{end}"
    target = cache/name
    if not target.is_file():
        need(not offline, "missing range")
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            head, body = Path(tmp)/"headers", Path(tmp)/"part"
            subprocess.run(
                ["curl", "-q", "--fail", "--show-error", "--silent", "--location",
                 "--proto", "=https", "--range", name, "--max-filesize", str(length),
                 "--max-time", "210", "--dump-header", head, "--output", body, URL],
                check=True, timeout=220)
            need(f"content-range: bytes {name}/{TOTAL}" in
                 head.read_text(errors="replace").lower().splitlines(), "HTTP range")
            need(body.stat().st_size == length, "server length")
            body.rename(target)
    need(target.stat().st_size == length, "cached range length")
    return target.read_bytes()


def extract(cache, dest, offline):
    pairs = API["pinned"]()
    cache.mkdir(exist_ok=True, parents=True)
    tail = selected(cache, TOTAL-2**20, 2**20, offline)
    need(sha256(tail).hexdigest() == API["TOC"], "archive directory")
    with tempfile.TemporaryDirectory(dir=cache) as temp:
        path = Path(temp)/"partial.zip"
        with path.open("x+b") as f:
            f.seek(TOTAL-len(tail))
            f.write(tail)
            f.flush()
            with zipfile.ZipFile(f) as z:
                names = {item[0] for row in pairs.values() for item in row.values()}
                candidates = {n for n in z.namelist() if n.lower().split("/")[-1] in
                              ("mp2rage_t1_gdc_brain.nii.gz","mp2rage_uni_gdc_brain.nii.gz")}
                need(candidates == names and len(names) == 50, "member set")
                for i,name in enumerate(sorted(names), 1):
                    info = z.getinfo(name)
                    data = selected(cache,info.header_offset,info.compress_size+1024,offline)
                    f.seek(info.header_offset)
                    f.write(data)
                    print(i, name, flush=True)
        API["unpack"](path, dest)
    print("Selected 50 members only. Original full archive not verified.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    extract(args.cache, args.directory, args.offline)
