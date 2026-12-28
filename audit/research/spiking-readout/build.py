"""Build the distinct source replication. Never change the original executable pins."""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tarfile

sys.path.insert(0,str(Path(__file__).resolve().parent))
import model as m

PLAN="c0dbf00e927fe9849635d41f0dc2dd3d812566a9d8e7ecbd1fef5c958c99a324"
WORKSPACE="b83120f9c63a9f7b9ebf3a86d6ef0668f3a1340df141af88b87e35889a9678b0"
LOCK="3169b07c275a4e62e0e6a26d67436dbb9a241ba877de9f4d09ffbbb390187b72"
CRATE="src-tauri/crates/ncp-simulation"
APPS=("crebain-ncp-loop","crebain-ncp-simulation")


def pins():
    p=m.HERE/"repeat.json"
    m.need(m.digest(p)==PLAN,"rebuild protocol")
    ws=m.HERE/"workspace.json"
    m.need(m.digest(ws)==WORKSPACE and m.decode(ws.read_bytes())["parent"]==PLAN,"workspace protocol")
    spec=m.decode(p.read_bytes())["pins"]
    m.need(spec["parent"]==m.REVISION and
           spec["verification"]==m.digest(m.HERE/"verification.json"),"study version")
    for tag in ("310","311"):
        name=f"nest{tag}-macos-arm64.txt"
        m.need(m.digest(m.HERE.parent/"wrist-command"/name)==spec[name],"package inventory")
    return spec


def export(source,root,write=False):
    for project in ("crebain","engram","sdk"):
        name=project+".tar"
        path=source/name
        m.need(m.digest(path)==pins()[name],"changed "+name)
        here=root/project
        names=set()
        if write:
            here.mkdir()
        with tarfile.open(path,"r:") as data:
            for item in data:
                if item.isdir():
                    continue
                target=here/item.name
                m.need(item.isfile() and target.is_relative_to(here) and ".." not in target.parts
                       and target not in names and target.resolve()==target,"archive member")
                raw=data.extractfile(item).read()
                if write:
                    target.parent.mkdir(parents=True,exist_ok=True)
                    with target.open("xb") as out:
                        out.write(raw)
                m.need(target.read_bytes()==raw,"changed source "+item.name)
                names.add(target)
        m.need(names=={p for p in here.rglob("*") if not p.is_dir()} and
               len(names)=={"crebain":126,"engram":23,"sdk":21}[project],"archive roster")


def workspace(original,out,write):
    expected={f.relative_to(original):f.read_bytes() for f in original.rglob("*") if f.is_file()}
    crate=Path(CRATE)
    package=crate/"Cargo.toml"
    initial=expected[package]
    declaration=b'[workspace]\nresolver = "2"\n'
    m.need(initial.count(declaration)==1 and (crate.parent/"Cargo.toml") not in expected,"workspace")
    expected[package]=initial.replace(declaration,b"")
    expected[crate.parent/"Cargo.toml"]=declaration+(
        b'members = ["ncp-simulation", "managed-simulation"]\ndefault-members = ["ncp-simulation"]\n')
    expected[crate.parent/"Cargo.lock"]=expected[crate/"Cargo.lock"]
    if write:
        out.mkdir()
        for f,body in expected.items():
            dest=out/f
            dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open("xb") as writer:
                writer.write(body)
    files={f.relative_to(out):f.read_bytes() for f in out.rglob("*") if f.is_file()}
    m.need(files==expected,"all build inputs")


def build(source,root):
    root.mkdir()
    export(source,root,True)
    crate=root/"crebain"/CRATE
    cargo_home=Path(os.environ.get("CARGO_HOME",Path.home()/".cargo")).resolve(strict=True)
    env=dict(os.environ)
    m.need(not any(env.get(k) for k in ("RUSTC","RUSTFLAGS","RUSTC_WRAPPER","RUSTC_WORKSPACE_WRAPPER",
               "CARGO_ENCODED_RUSTFLAGS")),"compiler overrides")
    env.update(RUSTUP_TOOLCHAIN="1.91.1",CARGO_NET_OFFLINE="true",CARGO_BUILD_JOBS="2",
               CARGO_TARGET_DIR=str(root/"target"),CARGO_HOME=str(cargo_home),
               CARGO_ENCODED_RUSTFLAGS="\x1f".join([f"--remap-path-prefix={cargo_home}=/cargo",
                                                    f"--remap-path-prefix={root}=/work"]))
    tools={}
    for prog in ("rustc","cargo"):
        version=subprocess.check_output([prog,"--version"],env=env,cwd=crate,timeout=60).decode().strip()
        m.need(version.split()[:2]==[prog,"1.91.1"],"compiler version")
        tools[prog]=version
    m.need(m.digest(crate/"Cargo.lock")==LOCK,"lock")
    staged=root/"build-copy"
    workspace(root/"crebain",staged,True)
    flags=["-p","crebain-ncp-simulation","--locked","--offline"]

    def tree(folder):
        selected=subprocess.check_output(
            ["cargo","tree",*flags,"--edges","features","--format","{p} {f}"],
            env=env,cwd=folder/CRATE,timeout=90)
        return selected.replace(str(folder).encode(),b"/source")

    graph=tree(root/"crebain")
    m.need(graph==tree(staged) and graph.count(b"crebain-managed-simulation")>0,"selected features")
    for operation in (["build","--bins"],["test"]):
        run=subprocess.run(["cargo",*operation,"--release",*flags],env=env,cwd=staged/CRATE,
                           check=True,stdout=subprocess.PIPE,timeout=900)
        sys.stdout.buffer.write(run.stdout)
        if operation[0]=="test":
            ok=[line.split()[3] for line in run.stdout.splitlines() if line.startswith(b"test result: ok.")]
            m.need(sorted(map(int,ok))==[0,0,0,0,0,4,6,8] and run.stdout.count(b"0 ignored")==8,
                   "Rust test roster")
    workspace(root/"crebain",staged,False)
    export(source,root)
    binaries={}
    for app in APPS:
        path=root/"target"/"release"/app
        data=path.read_bytes()
        m.need(all(str(p).encode() not in data for p in (root,Path.home(),cargo_home)),"local build path")
        binaries[app]=m.digest(path)
    record=dict(protocol=PLAN,workspace=WORKSPACE,lock=LOCK,toolchain=tools,programs=binaries,
                graph=hashlib.sha256(graph).hexdigest())
    m.save(root/"build.json",record)
    print(m.pack(record))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives",type=Path)
    parser.add_argument("fresh",type=Path)
    options=parser.parse_args()
    build(options.archives.resolve(strict=True),options.fresh.resolve())
