"""Inspect the saved exact term graphs, or rerun the frozen stock Lean field."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys

HERE=Path(__file__).resolve().parent
FIELD='1e6ee1cd9c32f8a06733755ca27a595a8ab827b2150357a17030ce57ddaf9c06'
SUBJECT='225dbf82cae69efd2eb94db3bbe51283f17b0c596896bc850963e98772a3ea0e'
def require(test,msg):
    if not test:
        raise ValueError(msg)
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def original_sources():
    c=HERE/'contract'
    require(sha((c/'FROZEN.json').read_bytes())==FIELD,'stock field identity')
    for sub in (c,HERE/'history/field1',HERE/'history/field2'):
        for key,expected in json.loads((sub/'FROZEN.json').read_bytes()).items():
            p=sub/key if (sub/key).is_file() else c/key
            require(sha(p.read_bytes())==expected,'source identity '+key)
    data=(HERE/'selected.json').read_bytes()
    require(sha(data)==SUBJECT,'candidate identity')
    payload=json.loads(data)
    build=runpy.run_path(str(c/'interface.py'))['build']
    template=(c/'WholeProof.template').read_text()
    require(build(template,payload)==(HERE/'WholeProof.lean').read_text(),'restricted source materialization')
    return payload,build,template
def natural(x):
    return type(x) is int and x>=0
def name(x):
    require(type(x) is list and x and type(x[0]) is str,'name')
    tag,*v=x
    if tag=='anon':require(v==[],'anonymous name');return
    require(len(v)==2 and ((tag=='str' and type(v[1]) is str) or (tag=='num' and natural(v[1]))),'name segment')
    name(v[0])
def level(x):
    require(type(x) is list and x and type(x[0]) is str,'universe level')
    tag,*v=x
    if tag=='zero':require(v==[],'zero universe');return
    if tag=='param':require(len(v)==1,'universe variable');name(v[0]);return
    require((tag=='succ' and len(v)==1) or (tag in ('max','imax') and len(v)==2),'closed universe shape')
    for sub in v:level(sub)
def graph(f):
    require(type(f) is dict and set(f)=={'nodes','typeRoot','proofRoot'},'graph fields')
    rows=f['nodes'];roots=(f['typeRoot'],f['proofRoot'])
    require(type(rows) is list and rows and all(natural(i) and i<len(rows) for i in roots),'root')
    edges=[]
    for i,e in enumerate(rows):
        require(type(e) is list and e and type(e[0]) is str,'expression')
        tag,*v=e;nexts=[]
        if tag=='bvar':require(len(v)==1 and natural(v[0]),'de Bruijn index')
        elif tag=='sort':require(len(v)==1,'sort');level(v[0])
        elif tag=='const':
            require(len(v)==2 and type(v[1]) is list,'constant');name(v[0])
            for u in v[1]:level(u)
        elif tag=='app':require(len(v)==2,'application');nexts=[(v[0],0),(v[1],0)]
        elif tag in ('lam','forall'):
            require(len(v)==4 and v[3] in ('explicit','implicit','strict','instance'),'binder');name(v[0]);nexts=[(v[1],0),(v[2],1)]
        elif tag=='let':
            require(len(v)==5 and type(v[4]) is bool,'let');name(v[0]);nexts=[(v[1],0),(v[2],0),(v[3],1)]
        elif tag=='proj':require(len(v)==3 and natural(v[1]),'projection');name(v[0]);nexts=[(v[2],0)]
        elif tag=='natLit':require(len(v)==1 and natural(v[0]),'natural')
        elif tag=='strLit':require(len(v)==1 and type(v[0]) is str,'string')
        elif tag=='mdata':
            require(len(v)==2 and type(v[0]) is list,'metadata')
            for pair in v[0]:
                require(type(pair) is list and len(pair)==2,'metadata entry');name(pair[0])
                x=pair[1];require(type(x) is list and len(x)==2,'metadata value')
                k,a=x
                if k=='name':name(a)
                else:require((k=='string' and type(a) is str) or (k=='bool' and type(a) is bool) or (k=='nat' and natural(a)) or (k=='int' and type(a) is int),'metadata category')
            nexts=[(v[1],0)]
        else:raise ValueError('unrecognised constructor')
        require(all(natural(j) and j<i for j,_ in nexts),'forward expression reference')
        edges.append(nexts)
    depths={i:0 for i in roots}
    for i in reversed(range(len(rows))):
        require(i in depths,'unreachable node')
        depth=depths[i]
        if rows[i][0]=='bvar':require(rows[i][1]<depth,'open local variable')
        for j,delta in edges[i]:
            d=depth+delta;depths[j]=min(depths.get(j,d),d)
    return len(rows)
def reduced(r):
    result={k:v for k,v in r.items() if k!='commands'}
    result['commands']=[{k:v for k,v in row.items() if k not in ('argv','child_rss_high_water')} for row in r['commands']]
    return result
def saved():
    r=json.loads((HERE/'observed/scientific.json').read_bytes())
    raw=gzip.decompress((HERE/'observed/complete-types-and-proofs.jsonl.gz').read_bytes())
    expected=json.loads((HERE/'observed/two-modes.json').read_bytes())
    require(sha(raw)==expected['graph_sha256'],'complete expression records')
    names=set();count=0
    for line in raw.splitlines(keepends=True):
        o=json.loads(line);n=o['name'];entry=r['terms'][n]
        require(n not in names and sha(line)==entry['raw_line'],'named originating line')
        require(o['owner']=='WholeProof' and o['trust']==1025 and o['axioms']==r['axioms'][n],'source or axioms')
        require(n in o['closure'] and set(o['axioms'])<={'propext','Quot.sound','Classical.choice'},'dependency scope')
        m=graph(o['frame']);require(m==entry['dag_nodes'],'graph size');names.add(n);count+=m
    require(len(names)==28 and names==set(r['terms']) and count==26901,'full inventory')
    return r,raw
def controls(payload,build,template):
    catalogue={k:v for k,v in payload.items() if k!='mapWire'}
    bad=[catalogue,dict(payload,undeclared=['rfl'])]
    for line in ('exact sorry','unsafe def forged','set_option maxHeartbeats 0','exact ofReduceBool','run_tac trace','exact (by native_decide)','exact x\nimport Lean','import Hidden'):
        bad.append({**payload,'mapWire':[line]})
    for value in bad:
        try:build(template,value)
        except ValueError:continue
        raise ValueError('altered proof payload accepted')
    graphs=[{'nodes':[],'typeRoot':0,'proofRoot':0},{'nodes':[['app',1,1]],'typeRoot':0,'proofRoot':0},
            {'nodes':[['bvar',0]],'typeRoot':0,'proofRoot':0},{'nodes':[['natLit',False]],'typeRoot':0,'proofRoot':0},
            {'nodes':[['natLit',1],['sort',['zero']]],'typeRoot':1,'proofRoot':1},
            {'nodes':[['sort',['meta',['anon']]]],'typeRoot':0,'proofRoot':0}]
    for f in graphs:
        try:graph(f)
        except ValueError:continue
        raise ValueError('altered expression graph accepted')
    return len(bad),len(graphs)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--toolchain',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args()
    require((args.toolchain is None)==(args.output is None),'give both --toolchain and --output')
    payload,build,template=original_sources();r,raw=saved()
    control=controls(payload,build,template) if args.self_test else (0,0)
    if args.toolchain is not None:
        flags=['-O'] if sys.flags.optimize else []
        subprocess.run([sys.executable,*flags,'-I','-S','-B',str(HERE/'contract/judge.py'),FIELD,str(HERE/'selected.json'),str(args.output.resolve()),str(args.toolchain.resolve()),str(HERE/'original/wire.py')],check=True)
        actual=json.loads((args.output/'RESULT.json').read_bytes())
        require(reduced(actual)==r,'science, objects, statuses or native streams differ')
        observed=b''.join((args.output/(c['name']+'.stdout')).read_bytes() for c in actual['commands'] if c['name'].startswith('record-'))
        require(observed==raw,'actual complete exact expressions')
    print(json.dumps({'declarations':28,'graph_nodes':26901,'graph_sha256':sha(raw),'full_stock_replay':args.toolchain is not None,'rejected_payload_mutations':control[0],'rejected_graph_mutations':control[1]},sort_keys=True))
if __name__=='__main__':main()
