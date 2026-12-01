"""Compare count events and original exact component plans on the fixed finite corpus."""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
FAMILIES = ((1,),(2,),(3,),(4,),(5,),(6,),(7,),(1,2),(1,4),(1,6),(2,4),
            (2,5),(3,4),(3,5),(3,6),(5,6),(1,2,4),(3,5,6))
COLUMNS = {1:(0,),2:(1,),3:(0,1),4:(2,),5:(0,2),6:(1,2),7:(0,1,2)}

def need(ok, label):
    if not ok:
        raise ValueError(label)

def key(*values):
    return tuple((str(x),) for x in values)

def concrete(rows, query, family, mutation='correct'):
    n=u=t=v=0
    for other,count in rows:
        pattern=sum((query[j]==other[j]) << j for j in range(3))
        tests=[(pattern & m)==m for m in family]
        if mutation=='any_inside':
            tests=[bool(pattern & m) for m in family]
        selected=all(tests) if mutation=='all_across' else any(tests)
        same=other[3]==query[3]
        n+=count
        u+=count*selected
        t+=count*same
        v+=count*(selected and (same or mutation=='omit_target'))
    return n,u,t,v

def direct(rows, query, family):
    occurrences=[k for k,count in rows for _ in range(count)]
    columns=[{i for i,x in enumerate(occurrences) if x[j]==query[j]} for j in range(4)]
    branches=[set.intersection(*(columns[j] for j in COLUMNS[m])) for m in family]
    union=set.union(*branches)
    return len(occurrences),len(union),len(columns[3]),len(union&columns[3])

def factors(rows, family, mutation='correct'):
    a=b=Fraction(1)
    for query,count in rows:
        n,u,t,v=concrete(rows,query,family,mutation)
        a*=Fraction(n,u)**count
        b*=Fraction(t,v)**count
    return a,b,a/b

def exact_plan(terms):
    value=Fraction(1)
    for factor,exponent in terms.items():
        value*=factor**exponent
    return value

def main():
    wire=runpy.run_path(str(HERE/'original/wire.py'))
    arithmetic=runpy.run_path(str(HERE/'original/arithmetic.py'))
    need(arithmetic['lattice']()[0]==FAMILIES,'original key order')
    derived=[]
    for count in range(1,8):
        for masks in combinations(range(1,8),count):
            chosen=[set(COLUMNS[m]) for m in masks]
            if all(not (a<b or b<a) for a,b in combinations(chosen,2)):
                derived.append(masks)
    need(tuple(derived)==FAMILIES,'all antichains of nonempty masks independently selected')
    keys=[key(*q) for q in product((0,1), repeat=4)]
    cases={}
    for i,k in enumerate(keys):
        for n in (1,9):
            cases[f'single-{i}-{n}']=wire['encode'](((k,n),))
    for i,(u,v) in enumerate(combinations(keys,2)):
        for a,b in product((1,3),repeat=2):
            cases[f'pair-{i}-{a}-{b}']=wire['encode'](((u,a),(v,b)))
    origs={q.parent.name:q.read_bytes() for q in sorted((HERE/'original').glob('*/B.json'))}
    need(set(origs)=={'negative','permute_negative','relabel_negative','replicate_unit','unit','weighted'},
         'six earlier inputs')
    cases.update({'earlier-'+name:raw for name,raw in origs.items()})
    z=key(0,0,0,0); second=key(0,1,0,0); t1=key(0,0,0,1)
    specials={'source_error':((z,1),(second,1)), 'target_error':((z,1),(t1,1)),
              'weights':((z,2),(t1,5),(second,7)),
              'multiple_tokens':(((('A',),('B',),('C',),('T',)),1),
                                 ((('A','A'),('B',),('C',),('T',)),9),
                                 ((('AA',),('B',),('C',),('T',)),10))}
    cases.update({name:wire['encode'](table) for name,table in specials.items()})
    query_checks=component_checks=0
    integrator=sha256()
    actual_bytes=set()
    for name,raw in sorted(cases.items()):
        rows=wire['decode'](raw)
        need(wire['encode'](rows)==raw,'original canonical bytes')
        actual_bytes.add(sha256(raw).hexdigest())
        typed,n,_=arithmetic['typed_rows'](json.loads(raw)['rows'])
        need(tuple(typed)==rows and n==sum(c for _,c in rows),'original arithmetic rows')
        plans=arithmetic['base_plans'](typed,n)
        all_ids=[ident for ident,_ in arithmetic['projections'](plans)]
        expected=[(scope,ch,'+'.join(f'{m:02x}' for m in fam),fam)
                  for scope in ('cumulative','atom') for ch in ('informative','misinformative','net')
                  for fam in FAMILIES]
        need(all_ids==expected,'six blocks and node-key identity')
        queries={x for x,_ in rows}
        queries.add((*rows[0][0][:3],('absent-witness',)))
        queries.add((('unseen-source',),*rows[0][0][1:]))
        for j,family in enumerate(FAMILIES):
            a=b=Fraction(1)
            for query in sorted(queries):
                result=concrete(rows,query,family)
                need(direct(rows,query,family)==result,'occurrence sets differ')
                total,u,t,v=result
                weight=dict(rows).get(query,0)
                need(0<=v<=u<=total and 0<=v<=t<=total,'general event containment')
                if weight:
                    need(0<weight<=v,'positive support')
                    a*=Fraction(total,u)**weight
                    b*=Fraction(t,v)**weight
                if query[-1]==('absent-witness',):
                    need(t==v==0,'absent target')
                query_checks+=1
                integrator.update(json.dumps([name,j,query,result],separators=(',',':')).encode()+b'\n')
            aq=exact_plan(plans[0][j]);bq=exact_plan(plans[1][j])
            need((a,b,a/b)==(aq,bq,aq/bq),'original cumulative products')
            component_checks+=3
    adverse={}
    for name,table,fam,mut,good,bad in [
        ('across',specials['source_error'],(1,2),'all_across',(1,1,1),(4,4,1)),
        ('inside',specials['source_error'],(3,),'any_inside',(4,4,1),(1,1,1)),
        ('target',specials['target_error'],(7,),'omit_target',(1,1,1),(1,Fraction(1,4),4))]:
        before=factors(table,fam);after=factors(table,fam,mut)
        need(before==good and after==bad and before!=after,'original adverse '+name)
        adverse[name]={'true':list(map(str,before)),'mutated':list(map(str,after))}
    need(concrete(specials['source_error'],key(0,0,1,0),(1,2))==(2,2,2,2),'absent joint key with positive intersection')
    need(concrete(specials['weights'],z,(3,))==(14,7,9,2),'nonuniform weighting')
    need(sum(concrete(specials['source_error'],z,(m,))[1] for m in (1,2))==3
         and concrete(specials['source_error'],z,(1,2))[1]==2,'overlap counted twice control')
    refused=[]
    for raw in [b'',wire['PREFIX']+wire['SUFFIX'],cases['weights']+b'\n',
                cases['weights'].replace(b'"count":"2"',b'"count":"0"',1)]:
        try:wire['decode'](raw)
        except ValueError as e:refused.append(str(e));continue
        raise ValueError('original failed to refuse malformed input')
    print(json.dumps({'cases_by_label':len(cases),'distinct_complete_bytes':len(actual_bytes),
                      'possible_nonempty_mask_families':127,'accepted_antichains':len(derived),
                      'six_historical_inputs':len(origs),'weighted_query_node_counts':query_checks,
                      'original_cumulative_products':component_checks,'joint_count_digest':integrator.hexdigest(),
                      'adverse_products':adverse,'malformed_complete_input_refusals':refused},
                     sort_keys=True,indent=2))

if __name__=='__main__':
    main()
