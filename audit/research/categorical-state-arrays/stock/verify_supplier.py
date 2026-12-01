from pathlib import Path
import hashlib
import json
import os
import subprocess
import tarfile
import sys

def need(b,s):
    if not b: raise ValueError(s)

def main(archive_path, installation, output):
    tarpath=Path(archive_path).resolve()
    install=Path(installation).resolve()
    with tarpath.open('rb') as f: archive=hashlib.file_digest(f,'sha256').hexdigest()
    need(archive=='65f22a4f047738ec742667b3247e836a86ebf06eabc12655c3dee00637e37866','stock archive')
    pins={}
    regular=0
    with subprocess.Popen(['zstd','-d','-c','--',str(tarpath)],stdout=subprocess.PIPE,stderr=subprocess.PIPE) as proc:
        with tarfile.open(fileobj=proc.stdout,mode='r|') as tar:
            for m in tar:
                if not m.isfile():continue
                p=Path(m.name)
                need(p.parts[0]=='lean-4.34.1-darwin_aarch64' and not p.is_absolute() and '..' not in p.parts,'tar path')
                r=Path(*p.parts[1:])
                regular+=1
                want=(r.parts[:2]==('lib','lean') and ('.olean' in p.name or p.name.endswith(('.ir','.ir.sig','.dylib','.so')))) or r.parts[0]=='bin' or (r.parts[0]=='lib' and (p.name.endswith(('.dylib','.so')) or 'dylib.' in p.name))
                if not want:continue
                relative=r.as_posix()
                need(relative not in pins,'duplicate')
                with tar.extractfile(m) as f:
                    sha=hashlib.sha256()
                    while chunk:=f.read(262144): sha.update(chunk)
                    tar_id=sha.hexdigest()
                live=install/r
                need(live.is_file() and not live.is_symlink(),'stock path '+relative)
                with live.open('rb') as f: observed=hashlib.file_digest(f,'sha256').hexdigest()
                need(tar_id==observed,'stock mismatch '+relative)
                pins[relative]=[m.size,tar_id]
        proc.stdout.read()
        need(proc.wait(timeout=30)==0 and not proc.stderr.read(),'stock data stream')
    need({'bin/lean','bin/leanchecker','lib/lean/Lean/Elab/Command.olean','lib/lean/Init/Omega.olean'} <= set(pins),'stock scope')
    for live in (install/'lib/lean').rglob('*'):
        if live.is_file() and not live.is_symlink() and ('.olean' in live.name or live.name.endswith(('.ir','.ir.sig','.dylib','.so'))):
            need(live.relative_to(install).as_posix() in pins,'unmatched installed compiler cache')
    b=(json.dumps({'archive':archive,'regular_count':regular,'bytes_checked':sum(v[0] for v in pins.values()),'files':pins},sort_keys=True,separators=(',',':'))+'\n').encode()
    with Path(output).open('xb') as f:f.write(b)
    print(len(pins),sum(v[0] for v in pins.values()),hashlib.sha256(b).hexdigest())

if __name__=='__main__':main(*sys.argv[1:])
