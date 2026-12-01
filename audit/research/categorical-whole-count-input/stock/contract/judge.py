"""Evaluate only the fixed whole-input proof holes in a fresh unmodified stock environment."""
from pathlib import Path
import hashlib
import json
import os
import re
import resource
import runpy
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
NAMES = tuple(re.findall(r'^theorem ([A-Za-z_]+)',(HERE/'WholeProof.template').read_text(),re.M))
MODULES = ('Model','Proof','StateModel','StateProof','WholeModel','Fixtures','WholeProof','Observer')
BAD = ('BadLeading','BadTrailer','BadOrder','BadScale')
def need(value,message):
    if not value:
        raise ValueError(message)
def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def jsonbytes(path):
    def unique(pairs):
        output={}
        for k,v in pairs:
            need(k not in output,'duplicate JSON field')
            output[k]=v
        return output
    return json.loads(path.read_bytes(),object_pairs_hook=unique)
def verify_files(pins):
    for rel,expected in pins.items():
        path=HERE/rel
        need(path.is_file() and not path.is_symlink() and digest(path)==expected,'protected file '+rel)
def supplier(install):
    source=jsonbytes(HERE/'SUPPLIER.json')['files']
    for rel,(size,expected) in source.items():
        p=install/rel
        need(p.is_file() and not p.is_symlink() and p.stat().st_size==size and digest(p)==expected,'stock supplier '+rel)
    for rel,expected in jsonbytes(HERE/'RUNTIME.json').items():
        need(source.get(rel,[None,None])[1]==expected or digest(install/rel)==expected,'previous stock '+rel)
def main(field,payload,out,tool,original):
    need(digest(HERE/'FROZEN.json')==field,'pre-candidate external commitment')
    pins=jsonbytes(HERE/'FROZEN.json')
    verify_files(pins)
    install=Path(tool).resolve();f=Path(payload);need(f.is_file() and not f.is_symlink() and f.stat().st_size<=220000,'payload admission')
    f=f.resolve();need(digest(f)==(HERE/'SUBJECT.sha256').read_text().strip(),'registered existing proof payload identity');dest=Path(out).resolve();dest.mkdir(mode=0o700);wd=dest/'sources';wd.mkdir();obj=dest/'objects';obj.mkdir()
    calls=[];terms={};axes={}
    env={'HOME':str(dest),'LEAN_PATH':str(obj),'LEAN_NUM_THREADS':'1','PATH':str(install/'bin')+':/usr/bin:/bin','LC_ALL':'C','LANG':'C','TZ':'UTC','PYTHONDONTWRITEBYTECODE':'1'}
    def run(name,args,expected=0,limit=115,request=None):
        std=dest/(name+'.stdout');err=dest/(name+'.stderr');command=list(map(str,args))
        with std.open('wb') as a,err.open('wb') as b:
            role=env if request is None else {**env,'D1_READ_DECLARATION':request}
            cp=subprocess.run(command,cwd=wd,env=role,stdout=a,stderr=b,timeout=limit)
        calls.append({'name':name,'argv':command,'exit':cp.returncode,'stdout_sha256':digest(std),'stderr_sha256':digest(err),'stdout_bytes':std.stat().st_size,'child_rss_high_water':resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss})
        need(cp.returncode==expected and not err.stat().st_size,'unexpected native result '+name)
        return std
    def finish(passed,reason):
        record={'field':field,'payload':digest(f),'passed':passed,'reason':reason,'commands':calls,'axioms':axes,'terms':terms,'sources':{x.name:digest(x) for x in sorted(wd.iterdir()) if x.is_file()},'objects':{x.name:digest(x) for x in sorted(obj.iterdir()) if x.is_file()}}
        (dest/'RESULT.json').write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
    try:
        supplier(install)
        source=runpy.run_path(str(HERE/'interface.py'))['build']((HERE/'WholeProof.template').read_text(),jsonbytes(f))
        for n in (*MODULES,'Records','ExpressionDag','CodecControl',*BAD):
            if n!='WholeProof':shutil.copyfile(HERE/(n+'.lean'),wd/(n+'.lean'))
        (wd/'WholeProof.lean').write_text(source)
        need('4.34.1' in run('version',[install/'bin/lean','--version']).read_text(),'stock identity')
        native=[install/'bin/lean','-j','1','-DwarningAsError=true','-R',wd]
        for n in MODULES:
            txt=run(n+'-compile',[*native,'-o',obj/(n+'.olean'),n+'.lean'])
            if n!='Observer':need(not txt.stat().st_size,'unexpected output '+n)
            else:
                printed=txt.read_text()
                need('sorryAx' not in printed and 'sorry' not in printed,'no admitted result')
                for k in NAMES:
                    name='D1Whole.'+k
                    hit=re.findall(r"'"+re.escape(name)+r"' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", printed)
                    need(len(hit)==1,'axiom display '+name)
                    ax=sorted(hit[0].split(', ')) if hit[0] else []
                    need(set(ax)<={'propext','Quot.sound','Classical.choice'},'new axiom '+name);axes[name]=ax
            need(not run(n+'-fresh',[install/'bin/leanchecker','--fresh',n]).stat().st_size,'fresh '+n)
        saved=jsonbytes(HERE/'ORIGINAL-OBJECTS.json')
        need(all(digest(obj/n)==h for n,h in saved.items()),'all eight fixed scientific and control objects must exactly match the prior work')
        reader=[*native,'-M','730']
        checked=run('codec-compile', [*reader,'-o',obj/'ExpressionDag.olean','ExpressionDag.lean'])
        need(not checked.stat().st_size,'fixed exporter compiles quietly')
        need(not run('codec-fresh',[install/'bin/leanchecker','--fresh','ExpressionDag']).stat().st_size,'export tool fresh')
        control=run('codec-controls', [*reader,'-o',obj/'CodecControl.olean','CodecControl.lean'])
        need(control.read_text()=='PASS exact JSON expression reconstruction, shared child, binder/annotation, levels, metadata and seven adverse controls\n','copied codec controls')
        need(not run('codec-controls-fresh',[install/'bin/leanchecker','--fresh','CodecControl']).stat().st_size,'control tool fresh')
        for k in NAMES:
            name='D1Whole.'+k
            raw=run('record-'+k,[*reader,'Records.lean'],request=name)
            record=raw.read_bytes()
            need(record.count(b'\n')==1 and record.endswith(b'\n'),'one untruncated declaration record')
            rec=json.loads(record)
            need(rec['name']==name and rec['owner']=='WholeProof' and rec['trust']==1025,'complete proof owner '+name)
            need(rec['axioms']==axes[name] and name in rec['closure'],'independent transitive scans '+name)
            frame=rec['frame'];nodes=frame['nodes']
            need(type(nodes) is list and nodes and all(type(frame[root]) is int and 0<=frame[root]<len(nodes) for root in ('typeRoot','proofRoot')),'complete recovered roots')
            if k in ('prefix_iff','file_iff','map_wire_iff'):
                for dep in ('D1Array.array_iff','D1Token.read_iff','D1Whole.decimal_value'):
                    need(dep in rec['closure'],name+' uses '+dep)
            terms[name]={'bytes':len(record),'raw_line':digest(raw),'type_root':frame['typeRoot'],'proof_root':frame['proofRoot'],'dag_nodes':len(nodes),'dependency_count':len(rec['closure'])}
        wrong=run('unknown-record-refusal',[*reader,'Records.lean'],1,request='D1Whole.not_a_scored_theorem')
        need('unregistered declaration' in wrong.read_text(),'original unknown name must be refused')
        for n in BAD:
            bad=run(n,[*native,'-o',obj/(n+'.olean'),n+'.lean'],1).read_text()
            need(bad.startswith(n+'.lean:') and 'error: Expression' in bad and bad.rstrip().endswith('did not evaluate to `true`') and not (obj/(n+'.olean')).exists(),'false predicate '+n)
        mode=['-O'] if sys.flags.optimize else []
        ref=run('true-reference',[sys.executable,*mode,'-I','-S','-B',HERE/'reference.py',Path(original).resolve()])
        need(ref.read_bytes()==(HERE/'REFERENCE.json').read_bytes(),'prebound original 57 complete byte words')
        verify_files(pins);supplier(install)
        finish(True,None)
        print('PASS 28 whole-input stock propositions with complete reversible type/proof graphs, 12 actual finite controls, four false predicates and 57 original complete inputs')
    except BaseException as exc:
        finish(False,str(exc));raise

if __name__=='__main__':
    main(*sys.argv[1:])
