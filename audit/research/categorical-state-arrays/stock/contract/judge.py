from pathlib import Path
import hashlib
import json
import os
import re
import runpy
import shutil
import subprocess
import sys

HERE=Path(__file__).resolve().parent
NAMES=('tail_complete','tail_sound','array_iff','state_iff','state_prefix_free','tail_length','state_length','token_mass_bounds','consumed_size')
def require(ok,msg):
    if not ok:raise ValueError(msg)
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def bytes_json(p):
    def distinct(pairs):
        d={}
        for k,v in pairs:
            require(k not in d,'duplicate JSON input field');d[k]=v
        return d
    return json.loads(p.read_bytes(),object_pairs_hook=distinct)
def check_source(pinmap):
    for p,digest in pinmap.items():
        path=HERE/p
        require(path.is_file() and not path.is_symlink() and sha(path)==digest,'protected source '+p)
def stock(install):
    source=bytes_json(HERE/'SUPPLIER.json')
    for k,(n,digest) in source['files'].items():
        path=install/k
        require(path.is_file() and not path.is_symlink() and path.stat().st_size==n and sha(path)==digest,'official supplier '+k)
    original=bytes_json(HERE/'RUNTIME.json')
    for k,d in original.items():
        require(source['files'].get(k,[0,None])[1]==d or sha(install/k)==d,'earlier token supplier '+k)
def main(pins, payload, destination, install, original):
    require(sha(HERE/'FROZEN.json')==pins,'separate pre-candidate protected commitment')
    frozen=bytes_json(HERE/'FROZEN.json');check_source(frozen)
    dest=Path(destination).resolve();dest.mkdir(mode=0o700)
    work=dest/'sources';obj=dest/'objects';work.mkdir();obj.mkdir()
    prog=Path(install).resolve()
    input_path=Path(payload);require(input_path.is_file() and not input_path.is_symlink(),'candidate regular')
    input_path=input_path.resolve()
    transfers=[];axes={};extra={}
    def finish(success,why):
        record={'passed':success,'reason':why,'commitment':pins,'payload':sha(input_path),'commands':transfers,'axioms':axes,'extra':extra,
                'sources':{p.name:sha(p) for p in sorted(work.iterdir()) if p.is_file()},'objects':{p.name:sha(p) for p in sorted(obj.iterdir()) if p.is_file()}}
        (dest/'RESULT.json').write_text(json.dumps(record,sort_keys=True,indent=2)+'\n')
    def run(label,args,wanted=0):
        env={'HOME':str(dest),'LEAN_PATH':str(obj),'LEAN_NUM_THREADS':'1','PATH':str(prog/'bin')+':/usr/bin:/bin','LC_ALL':'C','LANG':'C','TZ':'UTC','PYTHONDONTWRITEBYTECODE':'1'}
        cp=subprocess.run(list(map(str,args)),cwd=work,env=env,capture_output=True,timeout=100)
        for ext,b in [('stdout',cp.stdout),('stderr',cp.stderr)]:(dest/f'{label}.{ext}').write_bytes(b)
        transfers.append({'label':label,'exit':cp.returncode,'argv':list(map(str,args)),'stdout':sha(dest/f'{label}.stdout'),'stderr':sha(dest/f'{label}.stderr')})
        require(cp.returncode==wanted,'unexpected native status '+label)
        require(not cp.stderr,'unexpected native stderr '+label)
        return cp.stdout.decode()
    try:
        stock(prog)
        require(input_path.stat().st_size<=131072,'candidate size')
        emit=runpy.run_path(str(HERE/'interface.py'))['build']
        restricted=bytes_json(input_path)
        result=emit((HERE/'StateProof.template').read_text(),restricted)
        for n in ['Model','Proof','StateModel','Observer','Records','BadEmpty','BadSuffix','BadLimit']:shutil.copyfile(HERE/(n+'.lean'),work/(n+'.lean'))
        (work/'StateProof.lean').write_text(result)
        require('4.34.1' in run('version',[prog/'bin/lean','--version']),'stock version')
        native=[prog/'bin/lean','-j','1','-DwarningAsError=true','-R',work]
        for mod in ('Model','Proof','StateModel','StateProof','Observer'):
            out=run(mod+'-compile',[*native,'-o',obj/(mod+'.olean'),mod+'.lean'])
            if mod!='Observer':require(not out,'quiet original module '+mod)
            else:
                require(not any(t in out for t in ('sorryAx','sorry','⋯','...')),'unexplained trust or elided display')
                for n in NAMES:
                    ident='D1Array.'+n
                    a=re.findall(r"'"+re.escape(ident)+r"' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",out)
                    require(len(a)==1,'printed axiom inventory '+n)
                    vals=sorted(a[0].split(', ')) if a[0] else []
                    require(set(vals)<={'propext','Quot.sound','Classical.choice'},'axiom policy '+n);axes[n]=vals
                    require(len(re.findall(r'(?:^|\n)theorem '+re.escape(ident)+r'\b',out))==1,'actual printed theorem '+n)
            require(not run(mod+'-fresh',[prog/'bin/leanchecker','--fresh',mod]),'quiet fresh '+mod)
        full=list(map(json.loads,run('kernel-records',[*native,'Records.lean']).splitlines()))
        require([r['name'] for r in full]==['D1Array.'+n for n in NAMES],'native named term roster')
        for n,r in zip(NAMES,full,strict=True):
            require(r['owner']=='StateProof' and type(r['trust']) is int and r['trust']==1025,'physical owner or trust '+n)
            require(r['axioms']==axes[n] and r['name'] in r['closure'],'formal transitive closure '+n)
            require(all(type(r[k]) is str and 'Lean.Expr.' in r[k] and 'sorryAx' not in r[k] for k in ('type','value')),'exact raw native types and terms '+n)
        require('D1Token.read_iff' in full[3]['closure'],'concrete original token dependency')
        for label,probe in [('BadEmpty','some'),('BadSuffix','some'),('BadLimit','65')]:
            out=run(label,[*native,'-o',obj/(label+'.olean'),label+'.lean'],1)
            require(out.startswith(label+'.lean:') and 'Tactic `decide` proved that the proposition' in out and out.rstrip().endswith('is false') and probe in out and not (obj/(label+'.olean')).exists(),'intended real adverse '+label)
        fp=Path(original).resolve()
        modeflags=['-O'] if sys.flags.optimize else []
        obs=run('actual-complete-input',[sys.executable,*modeflags,'-I','-S','-B',HERE/'whole_input.py',fp])
        c=json.loads(obs);require(c['accepted']==32 and c['refused']==68 and c['longest_accepted_field']==8385,'whole original input observed roster')
        extra['actual_input']={'approved':32,'refused':68,'source':sha(fp),'largest':8385}
        check_source(frozen);stock(prog)
        finish(True,None);print('PASS nine bounded-array Lean statements, three true failed assertions and 100 complete original count-input field tests')
    except BaseException as e:
        finish(False,str(e));raise

if __name__=='__main__': main(*sys.argv[1:])
