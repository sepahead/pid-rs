"""Run the original Lean kernel over explicitly fixed inputs and capture every new scoped proof."""
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys

HERE=Path(__file__).resolve().parent
NAMES=re.findall(r'^theorem (\w+)',(HERE/'OrderProof.template').read_text(),re.M)
BADS=('WrongDirection','WrongLabel','WrongTable','WrongTarget','WrongFull','WrongWidth')
AXIOMS={'propext','Quot.sound','Classical.choice'}
def need(ok,what):
    if not ok:raise ValueError(what)
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(f):
    def unique(pairs):
        d={}
        for k,v in pairs:
            need(k not in d,'duplicate JSON key');d[k]=v
        return d
    return json.loads(f.read_bytes(),object_pairs_hook=unique)
def dump(x):return (json.dumps(x,sort_keys=True,indent=2)+'\n').encode()
def main(field,candidate_id,candidate,destination,bin_root,existing):
    bind=HERE/'FROZEN.json';need(sha(bind)==field,'wrong immutable predicate')
    files=read(bind);tool=Path(bin_root).resolve();prior=Path(existing).resolve()
    def retained():
        need(all((HERE/x).is_file() and not (HERE/x).is_symlink() and sha(HERE/x)==h for x,h in files.items()),'protected field changed')
        stock=read(HERE/'SUPPLIER.json')
        need(len(stock['files'])==12611 and stock['bytes_checked']==2461191791,'fixed supplier scope')
        for rel,(size,h) in stock['files'].items():
            f=tool/rel
            need(f.is_file() and not f.is_symlink() and f.stat().st_size==size and sha(f)==h,'official installation '+rel)
        for name,h in read(HERE/'PRIOR-OBJECTS.json').items():
            f=prior/name;need(f.is_file() and not f.is_symlink() and sha(f)==h,'original checked decoded-event object '+name)
    retained()
    hist=(HERE/'Fin3Contract.lean.source').read_text()
    for start,end in [('def registryMasks (','def registry ('),('def rowSignature (','def codecRangeTarget')]:
        block=start+hist.split(start,1)[1].split(end,1)[0]
        need((HERE/'RegistryData.lean').read_text().count(block)==1,'exact original Fin-3 function source '+start)
    original=(HERE/'W02.smt2').read_text()
    last=[l for l in original.splitlines() if l.startswith('(assert (not (and')][0]
    terminal=re.fullmatch(r'.*?\(distinct ((?:\(_ bv[0-9]+ 7\) ?)+)\)\)\)\)',last)
    need(terminal is not None,'W02 actual distinct operand list')
    codes=list(map(int,re.findall(r'\(_ bv([0-9]+) 7\)',terminal[1])))
    need(len(codes)==18 and ('def familyLiterals : List Nat := '+str(codes)) in (HERE/'RegistryData.lean').read_text(),'source literals and fixed stock data')
    qual=candidate_id=='qualification' and candidate=='none'
    if not qual:
        offered=Path(candidate).resolve();need(offered.is_file() and not offered.is_symlink() and offered.stat().st_size<120000 and sha(offered)==candidate_id,'bound candidate')
    out=Path(destination).resolve();out.mkdir(mode=0o700)
    src=out/'src';src.mkdir();obj=out/'objects';obj.mkdir()
    env={'HOME':str(out),'PATH':str(tool/'bin')+':/usr/bin:/bin','LEAN_PATH':str(obj)+':'+str(prior),'LC_ALL':'C','TZ':'UTC','LEAN_NUM_THREADS':'1'}
    results=[];terms={};dep={};stage='building fixed modules'
    native=[tool/'bin/lean','-j','1','-M','690','-DwarningAsError=true','-R',src]
    def run(name,cmd,want=0,name_env=None,timeout=145):
        a=out/(name+'.stdout');b=out/(name+'.stderr')
        with a.open('wb') as sa,b.open('wb') as sb:
            q=subprocess.run(list(map(str,cmd)),cwd=src,env=env if not name_env else {**env,'COUNT_ORDER_DECLARATION':name_env},stdout=sa,stderr=sb,timeout=timeout)
        rec={'label':name,'exit':q.returncode,'stdout':sha(a),'stderr':sha(b),'bytes':a.stat().st_size}
        results.append(rec);need(q.returncode==want and b.stat().st_size==0,'unexpected native outcome '+name)
        return a
    def publish(ok,detail):
        (out/'RESULT.json').write_bytes(dump({'field':field,'candidate':candidate_id,'pass':ok,'reason':detail,'commands':results,'terms':terms,'axioms':dep,'objects':{f.name:sha(f) for f in sorted(obj.glob('*.olean'))},'proof_sha':sha(src/'OrderProof.lean') if (src/'OrderProof.lean').is_file() else None}))
    try:
        for n in ('RegistryData','OrderModel','Controls','OrderAudit','OrderRecords',*BADS):shutil.copyfile(HERE/(n+'.lean'),src/(n+'.lean'))
        if not qual:
            program=runpy.run_path(str(HERE/'interface.py'))['build']((HERE/'OrderProof.template').read_text(),read(offered))
            (src/'OrderProof.lean').write_text(program)
        modules=('RegistryData','OrderModel','Controls') if qual else ('RegistryData','OrderModel','Controls','OrderProof','OrderAudit')
        for n in modules:
            stage='compile '+n
            stockout=run('compile-'+n,[*native,'-o',obj/(n+'.olean'),n+'.lean'])
            if n=='OrderAudit':
                data=stockout.read_text();need('sorry' not in data,'unscored assumption')
                for k in NAMES:
                    nm='CountOrder.'+k
                    matches=re.findall(r"'"+re.escape(nm)+r"' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",data)
                    need(len(matches)==1,'one printed axiom row '+k)
                    ax=sorted(matches[0].split(', ')) if matches[0] else []
                    need(set(ax)<=AXIOMS,'unexpected axiom '+k);dep[nm]=ax
            else:need(stockout.stat().st_size==0,'unexpected compiler signal '+n)
            stage='fresh '+n
            need(run('fresh-'+n,[tool/'bin/leanchecker','--fresh',n]).stat().st_size==0,'fresh stream '+n)
        for b in BADS:
            stage='false native '+b
            res=run(b,[*native,'-o',obj/(b+'.olean'),b+'.lean'],1)
            msg=res.read_text()
            need(msg.startswith(b+'.lean:') and 'error: Expression' in msg and msg.rstrip().endswith('did not evaluate to `true`') and not (obj/(b+'.olean')).exists(),'wrong native refusal '+b)
        if not qual:
            for k in NAMES:
                nm='CountOrder.'+k;stage='record '+nm
                o=run('term-'+k,[*native,'OrderRecords.lean'],name_env=nm);v=read(o);frame=v['frame']
                need(v['name']==nm and v['owner']=='OrderProof' and v['trust']==1025 and v['axioms']==dep[nm] and nm in v['closure'],'named theorem, axioms and owner')
                need(type(frame['nodes']) is list and frame['nodes'] and all(type(frame[j]) is int and 0<=frame[j]<len(frame['nodes']) for j in ('typeRoot','proofRoot')),'structural expression graph')
                if k in ('universal_u','universal_v'):
                    need({'CountedEvent.readCounts','D1Whole.readFile','CountedEvent.observe','D1Whole.weight','CountOrder.Literals.expectedZeta','CountOrder.Universal'}<=set(v['closure']),'actual decoded weighted objects')
                terms[nm]={'nodes':len(frame['nodes']),'typeRoot':frame['typeRoot'],'proofRoot':frame['proofRoot'],'bytes':o.stat().st_size,'sha256':sha(o),'dependencies':len(v['closure'])}
            bad=run('unknown-name',[*native,'OrderRecords.lean'],1,'CountOrder.not_on_roster')
            need('unregistered declaration' in bad.read_text(),'unknown name outcome')
        retained()
        if not qual:need(sha(offered)==candidate_id,'candidate changed')
        publish(True,None)
        print('PASS',('fixed model, 20 true and six actual false controls' if qual else '16 named stock count-order declarations, true checks and six native refusals'))
    except BaseException as exc:
        publish(False,stage+': '+str(exc));raise
if __name__=='__main__':main(*sys.argv[1:])
