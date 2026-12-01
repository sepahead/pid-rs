"""Replay the bounded-array source field with the archived, measured Darwin Lean distribution."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
FIELD_DIGEST='c38396008e0353317fbb7a4ae2537604fb93df8a09b1ee9f527610f1994da74b'
def need(ok,reason):
    if not ok:raise ValueError(reason)
def identity(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def controls():
    f=runpy.run_path(str(ROOT/'contract/interface.py'))['build']
    template=(ROOT/'contract/StateProof.template').read_text()
    p=json.loads((ROOT/'payload.json').read_bytes())
    need(identity(ROOT/'payload.json')=='2bfc2243f9b60b48776d439e6d652b5157284b0eed7356b503889616ed4763a2','selected original candidate')
    need(f(template,p)==(ROOT/'StateProof.lean').read_text(),'full source reconstruction')
    bad={'missing field':{k:v for k,v in p.items() if k!='stateIff'},'extra field':dict(p,unregistered=['rfl'])}
    for text in ('exact sorry','unsafe def forged','set_option maxHeartbeats 0','exact ofReduceBool','run_tac trace','exact (by native_decide)','exact x\nimport Lean','import Hidden'):
        bad[text]={**p,'stateIff':[text]}
    for name,val in bad.items():
        try:f(template,val)
        except ValueError:continue
        raise ValueError('accepted invalid proof payload '+name)
    return len(bad)
def compare(actual):
    a=json.loads((actual/'RESULT.json').read_bytes());wanted=json.loads((ROOT/'observed/scientific-return.json').read_bytes())
    r={'accepted':a['passed'],'field':a['commitment'],'payload':a['payload'],'commands':[{k:v[k] for k in ('label','exit','stdout','stderr')} for v in a['commands']],'axioms':a['axioms'],'sources':a['sources'],'objects':a['objects'],'extra':a['extra']}
    need(r==wanted,'fresh measured checks or compiled object identities')
    both=(actual/'kernel-records.stdout').read_bytes()
    need(both==gzip.decompress((ROOT/'observed/kernel-records.jsonl.gz').read_bytes()),'exact full nine proof terms, statements, owners and closures')
    for left,right in [('Observer-compile.stdout','printed-proof.txt'),('actual-complete-input.stdout','whole-input.json'),('BadEmpty.stdout','BadEmpty.txt'),('BadSuffix.stdout','BadSuffix.txt'),('BadLimit.stdout','BadLimit.txt')]:
        need((actual/left).read_bytes()==(ROOT/'observed'/right).read_bytes(),'raw native data '+left)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--toolchain',required=True,type=Path)
    p.add_argument('--output',required=True,type=Path)
    p.add_argument('--self-test',action='store_true')
    args=p.parse_args()
    need(identity(ROOT/'contract/FROZEN.json')==FIELD_DIGEST,'pre-candidate acceptance source')
    n=controls() if args.self_test else 0
    flags=['-O'] if sys.flags.optimize else []
    subprocess.run([sys.executable,*flags,'-I','-S','-B',str(ROOT/'contract/judge.py'),FIELD_DIGEST,str(ROOT/'payload.json'),str(args.output.resolve()),str(args.toolchain.resolve()),str(ROOT/'original/wire.py')],check=True)
    compare(args.output)
    print(json.dumps({'named_theorems':9,'stock_false_statements_refused':3,'bounded_complete_inputs':100,'additional_rejected_payloads':n,'kernel_records_sha256':'69be3a92c16e1c2563d490ba83cfcbd7b19aa357bc8a03c14e4c140018e5b1e3'},sort_keys=True))

if __name__=='__main__':main()
