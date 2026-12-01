"""Score a registered D2 proof payload in a fresh stock Lean directory."""
import hashlib
import json
import os
from pathlib import Path
import re
import resource
import runpy
import shutil
import subprocess
import sys

HERE=Path(__file__).resolve().parent
PRIOR=('Model','Proof','StateModel','StateProof','WholeModel','Fixtures','WholeProof','ExpressionDag')
MATHEMATICS=('EventModel','EventFixtures','EventProof')
BAD=('BadAcross','BadInside','BadTarget','BadMultiplicity','BadOverlap','BadAbsent')
PERMITTED_AXIOMS={'propext','Quot.sound','Classical.choice'}
NAMES=re.findall(r'^theorem (\w+)',(HERE/'EventProof.template').read_text(), re.M)

def need(test, why):
    if not test:
        raise ValueError(why)

def sha(path):
    with path.open('rb') as file:
        return hashlib.file_digest(file,'sha256').hexdigest()

def document(path):
    def unique(pairs):
        value={}
        for k,v in pairs:
            need(k not in value,'duplicate JSON key')
            value[k]=v
        return value
    return json.loads(path.read_bytes(),object_pairs_hook=unique)

def stock(tool):
    profile=document(HERE/'SUPPLIER.json')
    all_files=profile['files']
    need(len(all_files)==12611 and profile['bytes_checked']==2461191791,'qualified stock inventory')
    for rel,(size,digest) in all_files.items():
        path=tool/rel
        need(path.is_file() and not path.is_symlink() and path.stat().st_size==size and sha(path)==digest,
             'stock distribution '+rel)
    for rel,digest in document(HERE/'RUNTIME.json').items():
        need(all_files.get(rel,[None,None])[1]==digest or sha(tool/rel)==digest,'pinned tool '+rel)

def main(expected, candidate, output, installation):
    manifest=HERE/'FROZEN.json'
    need(sha(manifest)==expected,'registered field')
    frozen=document(manifest)
    def bind():
        for rel,digest in frozen.items():
            obj=HERE/rel
            need(obj.is_file() and not obj.is_symlink() and sha(obj)==digest,'protected source '+rel)
    bind()
    file=Path(candidate)
    need(file.is_file() and not file.is_symlink() and file.stat().st_size<=145000,'candidate transport')
    subject=sha(file)
    tool=Path(installation).resolve()
    out=Path(output).resolve();out.mkdir(mode=0o700)
    src=out/'source';src.mkdir();objects=out/'objects';objects.mkdir()
    env={'HOME':str(out),'LEAN_PATH':str(objects),'LEAN_NUM_THREADS':'1','PATH':str(tool/'bin')+':/usr/bin:/bin',
         'LC_ALL':'C','LANG':'C','TZ':'UTC','PYTHONDONTWRITEBYTECODE':'1'}
    calls=[];terms={};axioms={};start='not attempted'
    def run(name,cmd,wanted=0,timeout=160,decl=None):
        std=out/(name+'.stdout');err=out/(name+'.stderr')
        argv=list(map(str,cmd));environ=env if decl is None else {**env,'D2_READ_DECLARATION':decl}
        with std.open('wb') as aa,err.open('wb') as bb:
            proc=subprocess.run(argv,cwd=src,env=environ,stdout=aa,stderr=bb,timeout=timeout)
        calls.append({'name':name,'argv':argv,'exit':proc.returncode,'stdout':sha(std),'stderr':sha(err),
                      'stdout_bytes':std.stat().st_size,'high_water':resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss})
        need(proc.returncode==wanted and err.stat().st_size==0,'unexpected command outcome '+name)
        return std
    def save(good,why):
        rec={'field':expected,'candidate':subject,'passed':good,'reason':why,'commands':calls,'terms':terms,
             'axioms':axioms,'source':{p.name:sha(p) for p in sorted(src.iterdir()) if p.is_file()},
             'objects':{p.name:sha(p) for p in sorted(objects.iterdir()) if p.is_file()}}
        (out/'RESULT.json').write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n')
    try:
        stock(tool)
        start='restricted proof syntax'
        materialize=runpy.run_path(str(HERE/'interface.py'))['build']
        proof=materialize((HERE/'EventProof.template').read_text(),document(file))
        (src/'EventProof.lean').write_text(proof)
        for n in PRIOR:
            shutil.copyfile(HERE/'prior'/(n+'.lean'),src/(n+'.lean'))
        for n in ('EventModel','EventFixtures','EventChecks','EventAudit','EventRecords',*BAD):
            shutil.copyfile(HERE/(n+'.lean'),src/(n+'.lean'))
        start='stock version'
        need('4.34.1' in run('version',[tool/'bin/lean','--version']).read_text(),'version')
        native=[tool/'bin/lean','-j','1','-DwarningAsError=true','-R',src]
        limited=[*native,'-M','730']
        original_objects=document(HERE/'prior/OBJECTS.json')
        for n in (*PRIOR,*MATHEMATICS,'EventChecks','EventAudit'):
            start=n
            cmd=limited if n=='ExpressionDag' or n not in PRIOR else native
            text=run(n+'-compile',[*cmd,'-o',objects/(n+'.olean'),n+'.lean'])
            if n!='EventAudit':
                need(text.stat().st_size==0,'native output '+n)
            else:
                report=text.read_text()
                need('sorry' not in report,'unexplained assumption')
                for key in NAMES:
                    name='CountedEvent.'+key
                    matches=re.findall(r"'"+re.escape(name)+r"' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",report)
                    need(len(matches)==1,'axiom record '+name)
                    deps=sorted(matches[0].split(', ')) if matches[0] else []
                    need(set(deps)<=PERMITTED_AXIOMS,'new axiom '+name)
                    axioms[name]=deps
            need(run(n+'-fresh',[tool/'bin/leanchecker','--fresh',n]).stat().st_size==0,'fresh '+n)
            if n in PRIOR:
                need(sha(objects/(n+'.olean'))==original_objects[n],'prior object '+n)
        start='proof graph'
        for key in NAMES:
            name='CountedEvent.'+key
            record=run('term-'+key,[*limited,'EventRecords.lean'],decl=name)
            value=document(record)
            need(value['name']==name and value['owner']=='EventProof' and value['trust']==1025,'term owner '+name)
            need(value['axioms']==axioms[name] and name in value['closure'],'distinct dependency scans '+name)
            frame=value['frame'];nodes=frame['nodes']
            need(type(nodes) is list and nodes and all(type(frame[k]) is int and 0<=frame[k]<len(nodes)
                 for k in ('typeRoot','proofRoot')),'two exact graph roots '+name)
            if key=='wire_iff':
                required={'D1Whole.readFile','D1Whole.emit','CountedEvent.readCounts','CountedEvent.setMass','CountedEvent.sourceEvent'}
                need(required<=set(value['closure']),'original parsed-table and semantic dependencies')
            terms[name]={'bytes':record.stat().st_size,'line':sha(record),'graph_nodes':len(nodes),
                         'dependencies':len(value['closure']),'type_root':frame['typeRoot'],'body_root':frame['proofRoot']}
        missing=run('refuse-unknown-name',[*limited,'EventRecords.lean'],1,decl='CountedEvent.unscored')
        need('unregistered declaration' in missing.read_text(),'unknown-name refusal')
        start='adverse checks'
        for n in BAD:
            failure=run(n,[*limited,'-o',objects/(n+'.olean'),n+'.lean'],1).read_text()
            need(failure.startswith(n+'.lean:') and 'error: Expression' in failure and
                 failure.rstrip().endswith('did not evaluate to `true`') and not (objects/(n+'.olean')).exists(),n)
        mode=['-O'] if sys.flags.optimize else []
        ref=run('exact-source-comparison',[sys.executable,*mode,'-I','-S','-B',HERE/'reference.py'])
        need(ref.read_bytes()==(HERE/'REFERENCE.json').read_bytes(),'original fixture outputs')
        bind();stock(tool);need(sha(file)==subject,'candidate digest changed')
        save(True,None)
        print('PASS 21 stock finite count-event statements on decoded positive inputs, original-source comparison and six actual adverse controls')
    except BaseException as exc:
        save(False,start+': '+str(exc))
        raise

if __name__=='__main__':
    main(*sys.argv[1:])
