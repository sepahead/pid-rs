"""Verify an untrusted four-word proposal against the fixed original count and order sources."""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import json
import re
import runpy
import sys

HERE=Path(__file__).resolve().parent
SRC=HERE/'source'
NAMES=('s1','s2','s12','s3','s13','s23','s123')
PATTERNS=((1,3),(2,6),(4,5))
def require(test,message):
    if not test: raise ValueError(message)
def digest(raw):return sha256(raw).hexdigest()
def unique(pairs):
    values={}
    for name,value in pairs:
        require(name not in values,'duplicate field')
        values[name]=value
    return values
def compact(obj):return json.dumps(obj,ensure_ascii=True,separators=(',',':')).encode()+b'\n'
def members(code):return tuple(b for b in range(1,8) if code & (1<<(b-1)))
def is_valid(f):
    return bool(f) and all(a&b!=a and a&b!=b for a,b in combinations(f,2))
def code(family):return sum(1<<(m-1) for m in family)
def below(a,b):return all(any(p&q==p for p in a) for q in b)
def source_truth(f,match):return any((m&match)==m for m in f)
def fixed_source_records():
    a=runpy.run_path(str(SRC/'w02-source.py'))
    tree,spans=a['read']((SRC/'W02.smt2').read_bytes())
    typed=a['checked_script'](tree)
    lc=runpy.run_path(str(SRC/'w02-constructor.py'))
    count,h=lc['matches']((SRC/'W02Data.lean.source').read_bytes(),compact(typed))
    require(count==89 and len(spans)==29795,'W02 source and typed constructors')
    original=json.loads(compact(typed))
    assertions=[row[1] for row in original if row[0]=='assertion']
    def arguments(expr,op):
        require(type(expr) is list and len(expr)==4 and expr[:3]==['app',['bool'],op],'W02 logical constructor '+op)
        return expr[3]
    require(len(assertions)==2 and assertions[0]==['boolean',True],'W02 scope')
    root=arguments(assertions[1],'not')
    require(len(root)==1,'W02 final negation')
    count_tree,di=arguments(root[0],'and')
    summation,number=arguments(count_tree,'=')
    require(summation[:3]==['app',['int'],'+'] and number==['numeral',18],'W02 separate cardinality')
    expected=[['app',['int'],'ite',[['app',['bool'],'valid',[['bits',7,k]]],['numeral',1],['numeral',0]]] for k in range(128)]
    require(summation[3]==expected,'W02 all 128 exact terms')
    codes=arguments(di,'distinct')
    require(all(len(t)==3 and t[:2]==['bits',7] and type(t[2]) is int for t in codes),'W02 7-bit literals')
    fsrc=(SRC/'Fin3Contract.lean.source').read_text()
    def cases(start,end,pattern):
        part=fsrc.split(start,1)[1].split(end,1)[0]
        parsed=re.findall(pattern,part,re.M)
        require([index for index,_ in parsed]==[str(k) for k in range(17)]+['_'],'prescribed 18 case labels')
        return [value for _,value in parsed]
    indexed=cases('def registryMasks (','def registry (',r'^  \| (\d+|_) => \[([0-9, ]+)\]$')
    matrix=cases('def rowSignature (','def expectedZeta (',r'^  \| (\d+|_) => "([01]{18})"$')
    families=[tuple(int(i) for i in text.split(', ')) for text in indexed]
    event=(SRC/'EventModel.lean.source').read_text().split('def registry : List (List Mask) :=',1)[1].split('def readCounts',1)[0].strip()
    literal=re.sub(r'\.(s[123]+)',lambda m:str(1+NAMES.index(m.group(1))),event)
    d2=[tuple(row) for row in json.loads(literal)]
    original_python=runpy.run_path(str(SRC/'fin3_smt.py'))['derive']()
    wire=runpy.run_path(str(SRC/'wire.py'))
    arithmetic=runpy.run_path(str(SRC/'arithmetic.py'))
    labels,zeta,mu=arithmetic['lattice']()
    require(original_python['carrier']==tuple(c[2] for c in codes) and tuple(original_python['zeta'])==tuple(tuple(map(int,s)) for s in matrix),'actual generator and matrix records')
    require(tuple(labels)==tuple(families) and zeta==tuple(tuple(map(int,s)) for s in matrix),'original arithmetic order')
    # Tie genuine permutations to the solver encoder, not a second equal-looking row order.
    literal_codes=tuple(c[2] for c in codes)
    for k,perm in enumerate(permutations(range(3))):
        transformed=[]
        for fam in families:
            mapped=[sum((1<<perm[j]) for j in range(3) if m&(1<<j)) for m in fam]
            transformed.append(code(mapped))
        require(tuple(transformed)==tuple(original_python['images'][k]),'six true old-to-new source permutations')
        indices=[literal_codes.index(z) for z in transformed]
        require(all(matrix[i][j]==matrix[indices[i]][indices[j]] for i,j in product(range(18),repeat=2)),'permuted incidence')
    return list(literal_codes),families,d2,matrix,wire,arithmetic,h
def reconcile(codes,families,d2,matrix):
    legal={f for n in range(128) if is_valid(f:=members(n))}
    require(len(legal)==18 and len(codes)==18 and len(set(codes))==18,'cardinality and distinct literals')
    require(all(members(n) in legal for n in codes),'an original literal names an invalid family')
    require(len(families)==len(d2)==18 and all(tuple(v)==members(n) for v,n in zip(families,codes,strict=True)),'per-position branch identity')
    require(d2==families,'typed mask or source label differs')
    require(len(matrix)==18 and all(len(row)==18 for row in matrix),'matrix shape')
    true=[[below(families[j],families[i]) for j in range(18)] for i in range(18)]
    require(matrix==[''.join(str(int(b)) for b in row) for row in true],'stored matrix orientation or bit')
    return true
def position_key(pattern,target='0'):
    return tuple((('0' if pattern&(1<<j) else '1'),) for j in range(3))+((target,),)
def count(rows,z,f):
    # Count the original observation indices by literal per-axis equality.
    expanded=[key for key,weight in rows for _ in range(weight)]
    columns=[{i for i,key in enumerate(expanded) if z[j]==key[j]} for j in range(4)]
    required=[{j for j in range(3) if m&(1<<j)} for m in f]
    event=set.union(*(set.intersection(*(columns[j] for j in group)) for group in required))
    return (len(expanded),len(event),len(columns[3]),len(event & columns[3]))
def allowed_data(words):
    require(type(words) is dict and set(words)=={'separate','combined','queries'},'exact four-word submission shape')
    require(type(words['separate']) is list and len(words['separate'])==3 and type(words['combined']) is str,'three single-target words and one combined')
    require(words['queries']==[['0','0','0',str(i)] for i in range(1,4)],'occupied named target queries')
    wc=words['separate']+[words['combined']]
    require(all(type(x) is str and x.isascii() and len(x)<3000 for x in wc),'ASCII word bounds')
    return [x.encode('ascii') for x in wc]
def inspect_submission(words,wire,arithmetic,families,relation):
    raws=allowed_data(words)
    decoded=[wire['decode'](b) for b in raws]
    for raw,rs in zip(raws,decoded,strict=True):
        require(wire['encode'](rs)==raw,'byte-for-byte complete canonical spelling')
        rr,n,_=arithmetic['typed_rows'](json.loads(raw)['rows'])
        require(tuple(rr)==rs and n==sum(c for _,c in rs),'original typed count input')
    for k,patterns in enumerate(PATTERNS):
        expected=tuple(sorted((position_key(x),1) for x in (7,*patterns)))
        require(decoded[k]==expected,'single-target fixture '+str(k))
    expected=tuple(sorted((position_key(x,str(k)),1) for k,patterns in enumerate(PATTERNS,1) for x in (7,*patterns)))
    require(decoded[3]==expected,'combined occupied keys, targets or counts')
    combined_queries=[tuple((s,) for s in key) for key in words['queries']]
    signatures=[]
    for family in families:
        separate=[count(rows,position_key(7),family) for rows in decoded[:3]]
        combined=[count(decoded[3],z,family) for z in combined_queries]
        sig=[v[1] for v in separate]
        require(sig==[v[3] for v in separate]==[v[3] for v in combined],'three separate U and combined V differ')
        require(all(v[0]==3 and v[2]==3 for v in separate) and all(v[0]==9 and v[2]==3 for v in combined),'query counts and target strata')
        require(all(1<=k<=3 for k in sig),'signature between one and three')
        signatures.append(sig)
    labels, zeta, _=arithmetic['lattice']()
    require(len({tuple(row) for row in signatures})==18,'all actual count signatures differ')
    for i,j in product(range(18),repeat=2):
        require(relation[i][j]==all(a<=b for a,b in zip(signatures[i],signatures[j],strict=True)),'comparison or orientation')
        for p in range(8):
            if relation[i][j]:
                require(not source_truth(families[i],p) or source_truth(families[j],p),'all Boolean patterns')
    # Every input has a constant target. Check all 54 actual accumulated net products on each of the three inputs.
    for raw in raws[:3]:
        table,n,_=arithmetic['typed_rows'](json.loads(raw)['rows'])
        plans=arithmetic['base_plans'](table,n)
        ids=[(name,plan) for name,plan in arithmetic['projections'](plans) if name[0]=='cumulative' and name[1]=='net']
        require(len(ids)==18 and all(arithmetic['exact_product'](plan)==1 for name,plan in ids),'constant-target net products')
    # The eight truth sets varying the three singleton patterns but accepting all doubletons.
    doubletons={3,5,6};cube={}
    for n in range(8):
        wanted=doubletons|{7}|{(1<<j) for j in range(3) if n&(1<<j)}
        hits=[i for i,f in enumerate(families) if {p for p in range(8) if source_truth(f,p)}==wanted]
        require(len(hits)==1,'unique Boolean cube witness')
        cube[n]=hits[0]
    a=[cube[1<<k] for k in range(3)]
    b=[cube[7^(1<<k)] for k in range(3)]
    require(all(relation[a[i]][b[j]]==(i!=j) for i,j in product(range(3),repeat=2)),'three opposed pairs')
    # Each proper pattern can be separated in isolation by two valid upsets differing there.
    isolated={}
    for pat in range(1,7):
        a=next(k for k,f in enumerate(families) if f==(pat,))
        strict={p for p in range(8) if (p&pat)==pat and p!=pat}
        b=next(k for k,f in enumerate(families) if {p for p in range(8) if source_truth(f,p)}==strict)
        require([p for p in range(8) if source_truth(families[a],p)!=source_truth(families[b],p)]==[pat],'proper pattern needed '+str(pat))
        isolated[str(pat)]=[a,b]
    combined_us=[count(decoded[3],combined_queries[0],family)[1] for family in families]
    target_leaks=sum(relation[i][j]!=(combined_us[i]<=combined_us[j]) for i,j in product(range(18),repeat=2))
    require(target_leaks>0,'unrestricted source counts must fail as a substitute for stratified counts')
    return {'six_isolated_missing_pattern_pairs':isolated,'target_leak_comparison_mismatches':target_leaks,'all_source_permutations':6,'separate_bytes':[len(x) for x in raws[:3]],'combined_bytes':len(raws[3]),'sha256_words':[digest(x) for x in raws],'node_signatures':signatures,'coordinatewise_comparisons':324,'true_entries':sum(sum(row) for row in relation),'false_entries':324-sum(sum(row) for row in relation),'cube_nodes_in_subset_order':[cube[i] for i in range(8)],'opposed_left':a,'opposed_right':b,'constant_target_signed_products_equal_one':54}
def main():
    manifest=HERE/'FROZEN.json'
    require(digest(manifest.read_bytes())==sys.argv[1],'registered finite predicate')
    bound=json.loads(manifest.read_bytes())
    for rel,h in bound.items(): require(digest((HERE/rel).read_bytes())==h,'frozen source '+rel)
    offered=json.loads(Path(sys.argv[2]).read_bytes(),object_pairs_hook=unique)
    codes,fams,d2,matrix,wire,arith,treehash=fixed_source_records()
    relation=reconcile(codes,fams,d2,matrix)
    result=inspect_submission(offered,wire,arith,fams,relation)
    reject_cases={}
    def rejected(label,f):
        try:f()
        except (TypeError,ValueError) as exc:reject_cases[label]=str(exc);return
        raise ValueError('failed rejection '+label)
    bad=codes.copy();bad[0]=0
    require(len(set(bad))==18,'distinct invalid foil must retain 18 distinct literals')
    rejected('distinct-but-invalid-literal',lambda:reconcile(bad,fams,d2,matrix))
    alter=d2.copy();alter[0],alter[1]=alter[1],alter[0]
    rejected('typed-source-label-swap',lambda:reconcile(codes,fams,alter,matrix))
    dup=codes[:-1]+[codes[0]]
    rejected('duplicate-family',lambda:reconcile(dup,fams,d2,matrix))
    trans=[''.join(row[j] for row in matrix) for j in range(18)]
    rejected('transposed-order',lambda:reconcile(codes,fams,d2,trans))
    flip=matrix.copy();flip[0]=('0' if matrix[0][0]=='1' else '1')+matrix[0][1:]
    rejected('changed-diagonal',lambda:reconcile(codes,fams,d2,flip))
    for name,change in [
      ('malformed-empty',lambda x:x['separate'].__setitem__(0,'')),
      ('extra-newline',lambda x:x['separate'].__setitem__(0,x['separate'][0]+'\n')),
      ('wrong-query-source',lambda x:x['queries'][0].__setitem__(0,'1')),
      ('drop-anchor',lambda x:x['separate'].__setitem__(0,wire['encode'](wire['decode'](x['separate'][0].encode())[1:]).decode())),
      ('replace-proper-pattern',lambda x:x['separate'].__setitem__(0,x['separate'][1])),
      ('unmatched-target',lambda x:x['queries'][1].__setitem__(3,'missing')),
      ('duplicate-combined-weight',lambda x:x.__setitem__('combined',x['combined'].replace('"count":"1"','"count":"2"',1)))]:
        alt=json.loads(json.dumps(offered));change(alt)
        rejected(name,lambda:inspect_submission(alt,wire,arith,fams,relation))
    result.update({'w02_original_typed_tree':treehash,'original_literal_family_codes':codes,'actual_frozen_inputs':len(bound),'explicit_refusals':reject_cases})
    print(json.dumps(result,sort_keys=True,indent=2))
if __name__=='__main__':main()
