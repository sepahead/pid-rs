"""Check rejection of a different proof of the same proposition with stock Lean."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--toolchain',required=True,type=Path)
    cli.add_argument('--output',required=True,type=Path)
    args=cli.parse_args()
    study=Path(__file__).resolve().parent;stock=study.parent/'stock/contract'
    tool=args.toolchain.resolve();dest=args.output.resolve();dest.mkdir(mode=0o700)
    env={'HOME':str(dest),'LEAN_PATH':str(dest),'LEAN_NUM_THREADS':'1','PATH':str(tool/'bin')+':/usr/bin:/bin','LC_ALL':'C','TZ':'UTC'}
    for name,path in [('ExpressionDag',stock/'ExpressionDag.lean'),('SameType',study/'SameType.lean')]:
        shutil.copyfile(path,dest/(name+'.lean'))
        checks=[('compile',[tool/'bin/lean','-M','730','-j','1','-DwarningAsError=true','-R',dest,'-o',dest/(name+'.olean'),name+'.lean']),
                ('fresh',[tool/'bin/leanchecker','--fresh',name])]
        for stage,cmd in checks:
            p=subprocess.run(cmd,cwd=dest,env=env,capture_output=True,timeout=90)
            (dest/(name+'-'+stage+'.stdout')).write_bytes(p.stdout);(dest/(name+'-'+stage+'.stderr')).write_bytes(p.stderr)
            wanted=(study/'expected.txt').read_bytes() if name=='SameType' and stage=='compile' else b''
            if p.returncode or p.stderr or p.stdout!=wanted:raise ValueError(name+' '+stage+' returned unexpected output')
    print((study/'expected.txt').read_text(),end='')
if __name__=='__main__':main()
