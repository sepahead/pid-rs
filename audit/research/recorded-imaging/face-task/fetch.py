"""Read the public version 2.0.0 records and check the Git object for each one."""

from concurrent.futures import ThreadPoolExecutor
from hashlib import md5, sha1, sha256
from pathlib import Path
import json
import re
import subprocess
import sys
import tempfile

REV = "74fb8db3352f0cf425f11ebeba6c7a2aa1974c0e"
GIT = "https://raw.githubusercontent.com/OpenNeuroDatasets/ds000117/" + REV
STORE = "https://s3.amazonaws.com/openneuro.org/ds000117"
HERE = Path(__file__).resolve().parent


def need(test, why):
    if not test:
        raise ValueError(why)


def paths():
    yield from (
        "README",
        "CHANGES",
        "dataset_description.json",
        "task-facerecognition_meg.json",
        "task-facerecognition_bold.json",
    )
    for p in range(1, 6):
        label = f"sub-{p:02d}"
        for suffix in ("T1w.json", "T1w.nii.gz"):
            yield f"{label}/ses-mri/anat/{label}_ses-mri_{suffix}"
        for mode, directory, runs, suffixes in (
            ("mri", "func", 9, ("events.tsv", "bold.json", "bold.nii.gz")),
            (
                "meg",
                "meg",
                6,
                ("events.tsv", "events.json", "channels.tsv", "meg.json", "meg.fif"),
            ),
        ):
            for run in range(1, runs + 1):
                prefix = f"{label}/ses-{mode}/{directory}/{label}_ses-{mode}_task-facerecognition_run-{run:02d}_"
                for tail in suffixes:
                    yield prefix + tail


def get(url, dest):
    subprocess.run(
        [
            "curl",
            "--retry",
            "4",
            "--max-time",
            "1200",
            "--proto",
            "=https",
            "-fsSL",
            url,
            "-o",
            str(dest),
        ],
        check=True,
    )


def digest(path):
    value = sha256()
    old = md5(usedforsecurity=False)
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            value.update(chunk)
            old.update(chunk)
    return value.hexdigest(), old.hexdigest()


def read(root, rel, oid, fetch):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    obj = (
        path.with_name(path.name + ".annex")
        if rel.endswith((".nii.gz", ".fif"))
        else path
    )
    if not obj.exists() and fetch:
        with tempfile.TemporaryDirectory(dir=root) as work:
            tmp = Path(work) / "blob"
            get(GIT + "/" + rel, tmp)
            need(tmp.stat().st_size <= 2000000, rel + " blob size")
            tmp.replace(obj)
    raw = obj.read_bytes()
    blob = b"blob %d\0" % len(raw) + raw
    need(sha1(blob, usedforsecurity=False).hexdigest() == oid, "Git object " + rel)
    if obj != path:
        match = re.fullmatch(
            r"MD5E-s([0-9]+)--([0-9a-f]{32})\.(?:fif|nii\.gz)",
            raw.decode().strip().split("/")[-1],
        )
        need(match is not None, "annex name " + rel)
        size, key = int(match[1]), match[2]
        if not path.exists() and fetch:
            with tempfile.TemporaryDirectory(dir=root) as work:
                tmp = Path(work) / "payload"
                get(STORE + "/" + rel, tmp)
                need(tmp.stat().st_size == size, "payload length " + rel)
                value, old = digest(tmp)
                need(old == key, "annex payload " + rel)
                tmp.replace(path)
        else:
            need(path.stat().st_size == size, "existing length " + rel)
            value, old = digest(path)
            need(old == key, "existing payload " + rel)
    else:
        value = sha256(raw).hexdigest()
    return f"{value}  {rel}\n"


def index(tree):
    need(tree["sha"] == REV and tree["truncated"] is False, "source tree")
    blobs = [x for x in tree["tree"] if x["type"] == "blob"]
    entries = {item["path"]: item["sha"] for item in blobs}
    need(len(entries) == len(blobs), "duplicate source path")
    names = list(paths())
    need(len(names) == len(set(names)) == 300, "path roster")
    return {path: entries[path] for path in names}


def manifest():
    data = Path(__file__).with_name("INPUTS.sha256").read_bytes()
    need(
        sha256(data).hexdigest()
        == "9afe95b25fd26f703b176f245369929d18c39104411c7154bc824c5e8a17adec",
        "input manifest",
    )
    return data.decode().splitlines(keepends=True)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("download", "verify"):
        raise SystemExit("use download or verify and a local data directory")
    folder = Path(sys.argv[2]).resolve()
    folder.mkdir(exist_ok=True, parents=True)
    tree = folder / "tree.json"
    if not tree.exists() and sys.argv[1] == "download":
        get(
            f"https://api.github.com/repos/OpenNeuroDatasets/ds000117/git/trees/{REV}?recursive=1",
            tree,
        )
    files = index(json.loads(tree.read_bytes()))

    def one(name):
        return read(folder, name, files[name], sys.argv[1] == "download")

    with ThreadPoolExecutor(max_workers=3) as pool:
        for record, pinned in zip(pool.map(one, files), manifest(), strict=True):
            need(record == pinned, "input digest " + record[66:].strip())
            print(record, end="", flush=True)
