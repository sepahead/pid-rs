"""Check the two recorded macOS installations and the declared package archives offline."""
from __future__ import annotations

import argparse
import base64
from collections import Counter
import csv
from email.parser import BytesParser
import hashlib
import io
from pathlib import Path
import re
import sys
import tempfile
import zipfile

sys.path.insert(0,str(Path(__file__).resolve().parent))
import challenge
import model as m
from receipt_checks import RUNTIMES

# These lists also supply the wrist-command study. Keep the downloaded archives separate.
LISTS = m.HERE.parent/"wrist-command"


def digest(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def match(file, expected):
    m.need(file.is_file() and not file.is_symlink() and digest(file)==expected,"package content")


def nest_config(prefix, expected):
    """Apply the two effective macOS substitutions of .nest-simulator-post-link.sh."""
    [before]=(prefix/"bin").glob("nest-config-*.orig")
    match(before,expected)
    original=before.read_bytes()
    [compiler]=re.findall(rb'/[^\s"]+/_build_env/bin/arm64-apple-darwin20\.0\.0-clang\+\+',original)
    name=compiler.rsplit(b"/",1)[1]
    result=original.replace(compiler,str(prefix/"bin").encode()+b"/"+name)
    result=result.replace(b"-fopenmp=libomp",b"-Xclang -fopenmp")
    m.need(result!=original and result==(prefix/"bin/nest-config").read_bytes(),"NEST configuration")


def install_path(prefix, name, noarch):
    if noarch=="python" and name.startswith("site-packages/"):
        return prefix/"lib/python3.14"/name
    if name.startswith("pythonapp/"):
        return prefix/"python.app"/name.split("/",1)[1]
    return prefix/name


def check_conda(prefix):
    lines=(LISTS/"nest310-macos-arm64.txt").read_text().splitlines()
    expected=[s for s in lines if s and not s.startswith(("#","@"))]
    metadata=[m.decode(p.read_bytes()) for p in (prefix/"conda-meta").glob("*.json")]
    m.need(len(set(expected))==158 and sorted(expected)==sorted(
        rec["url"]+"#"+rec["sha256"] for rec in metadata),"conda archive list")
    counts=Counter()
    paths=set()
    for rec in metadata:
        match(Path(rec["package_tarball_full_path"]),rec["sha256"])
        for row in rec["paths_data"]["paths"]:
            name=row["_path"]
            kind=row["path_type"]
            counts[kind]+=1
            file=install_path(prefix,name,rec.get("noarch"))
            m.need(file not in paths,"duplicate path")
            paths.add(file)
            if kind=="hardlink":
                if name=="bin/nest-config":
                    nest_config(prefix,row["sha256_in_prefix"])
                else:
                    match(file,row["sha256_in_prefix"])
            elif kind=="softlink":
                old=Path(rec["extracted_package_dir"])/name
                m.need(file.exists() and file.is_symlink() and old.is_symlink()
                       and file.readlink()==old.readlink(),"link target")
            else:
                m.need(kind in ("pyc_file","unix_python_entry_point") and file.is_file(),"generated file")
    m.need(counts==dict(hardlink=45587,softlink=1577,pyc_file=1312,unix_python_entry_point=2),
           "conda file counts")
    return dict(archives=len(metadata),**counts)


def key(name,version):
    return re.sub("[-_.]+","-",name).lower()+"=="+version


def metadata_key(text):
    item=BytesParser().parsebytes(text,headersonly=True)
    return key(item["Name"],item["Version"])


def site_files(root):
    site=root/"lib/python3.11/site-packages"
    names=sorted(metadata_key(p.read_bytes()) for p in site.glob("*.dist-info/METADATA"))
    return site,names


def check_versions(names,pins):
    extras=[value for value in names if value.split("==")[0] in ("pip","setuptools")]
    m.need(sorted(names)==sorted([*pins,*extras]) and len({s.split("==")[0] for s in extras})==len(extras),
           "installed versions")
    return sorted(extras)


def check_wheels(prefix,folder):
    rows=(LISTS/"nest311-macos-arm64.txt").read_text().splitlines()
    packages=[row.split(" --hash=sha256:") for row in rows if row and not row.startswith("#")]
    pins={key(*name.split("==")):value for name,value in packages}
    m.need(len(packages)==len(pins)==13,"wheel list")
    site,names=site_files(prefix)
    extra=check_versions(names,pins)
    files=set()
    seen=[]
    for path in folder.glob("*.whl"):
        code=digest(path)
        m.need(code in pins.values(),"unlisted wheel")
        with zipfile.ZipFile(path) as archive:
            [record]=[s for s in archive.namelist() if s.endswith(".dist-info/RECORD")]
            package=metadata_key(archive.read(record.removesuffix("RECORD")+"METADATA"))
            m.need(pins.get(package)==code,"wheel identity")
            seen.append(package)
            for name,checksum,size in csv.reader(io.StringIO(archive.read(record).decode())):
                if name==record:
                    m.need(checksum==size=="","wheel record")
                    continue
                file=site/name
                if ".data/data/" in name:
                    file=prefix/name.split(".data/data/",1)[1]
                elif ".data/scripts/" in name:
                    file=prefix/"bin"/name.split(".data/scripts/",1)[1]
                m.need(checksum.startswith("sha256=") and file not in files and file.is_file() and
                       file.stat().st_size==int(size),"wheel file")
                match(file,base64.urlsafe_b64decode(checksum.removeprefix("sha256=")+"=").hex())
                files.add(file)
    m.need(sorted(seen)==sorted(pins) and len(files)==4080,"wheel coverage")
    return dict(archives=len(seen),hashed_entries=len(files),tools=extra)


def controls():
    with tempfile.TemporaryDirectory() as work:
        path=Path(work)/"METADATA"
        path.write_bytes(b"Name: nest-simulator\nVersion: 3.11.0\n")
        pin=digest(path)
        match(path,pin)
        original=[metadata_key(path.read_bytes())]
        check_versions(original,original)
        path.write_bytes(b"Name: nest-simulator\nVersion: 3.10.0\n")
        changed=[metadata_key(path.read_bytes())]
        m.need(changed==["nest-simulator==3.10.0"] and changed!=original,"altered version")
        challenge.reject("installed versions",lambda:check_versions(changed,original))
        challenge.reject("package content",lambda:match(path,pin))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work",type=Path,help="parent of the 310 and 311 installation directories")
    parser.add_argument("wheels",type=Path,help="directory with the thirteen wheels")
    opt=parser.parse_args()
    base=opt.work.resolve(strict=True)
    for tag,version in (("310","3.10.0"),("311","3.11.0")):
        m.need(digest(base/tag/"bin/python")==RUNTIMES[version],"interpreter identity")
    controls()
    print(m.pack(dict(conda=check_conda(base/"310"),wheels=check_wheels(base/"311",opt.wheels),
                      runtimes=RUNTIMES,changed_inputs_rejected=2)))
