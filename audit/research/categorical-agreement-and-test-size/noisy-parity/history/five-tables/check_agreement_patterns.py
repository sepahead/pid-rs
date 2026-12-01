"""Check the archived empirical examples directly by enumeration of monotone truth tables."""
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import product
import json
def need(test,message):
    if not test:raise ValueError(message)
# Bits in an acceptance code are the eight possible sets of source matches.
def registry():
    return [x for x in range(256) if x&1==0 and x>>7==1 and all(not ((x>>u)&1) or ((x>>v)&1) for u in range(8) for v in range(8) if u&v==u)]
def mask(s):
    return sum((int(z)==0)<<j for j,z in enumerate(s))
def tables():
    original=[('000','1'),('000','2'),('000','3'),('001','1'),('010','3'),('011','1'),('100','2'),('101','2'),('110','3')]
    main=Counter(original)
    src=Counter(s for s,t in original)
    independent={(s,t):n for s,n in src.items() for t in ('1','2','3')}
    uniform={key:1 if key[0]=='000' else 3 for key in original}
    uniform[('111','1')]=3
    hidden={('000','a'):1,('000','b'):1,('100','a'):1,('200','b'):1}
    noisy={(''.join(map(str,(i,j,k))),str(t)):(3 if t==(i^j) else 1) for i,j,k,t in product(range(2),repeat=4)}
    return {'original_nine':main,'same_marginals_independent_target':independent,'positive_independent_binary_sources':uniform,'one_fixed_query_hidden_ternary_dependence':hidden,'noisy_XOR':noisy}
def diagnose(tab,regs):
    T=sorted({t for s,t in tab})
    total=sum(tab.values()); xs=Counter();ts=Counter(); vals=Counter()
    for (s,t),c in tab.items():xs[s]+=c;ts[t]+=c;vals[mask(s),t]+=c
    profiles={r:tuple(sum(k for (s,a),k in tab.items() if a==t and r&(1<<mask(s))) for t in T) for r in regs}
    false=0;miss=0
    for a,b in product(regs,repeat=2):
        implied=(a & ~b)==0; compared=all(x<=y for x,y in zip(profiles[a],profiles[b]))
        if compared and not implied:false+=1
        if implied and not compared:miss+=1
    pattern_marg={m:sum(vals[m,t] for t in T) for m in range(8)}
    pattern_cross=all(total*vals[m,t]==pattern_marg[m]*ts[t] for m in range(8) for t in T)
    joint_cross=all(total*tab.get((s,t),0)==xs[s]*ts[t] for s in xs for t in T)
    # Reconstruct every point mass from complete-match intersections, including the empty pattern.
    recon={}
    for m in sorted(range(8),key=int.bit_count,reverse=True):
        for t in T:
            intersection=sum(n for (s,a),n in tab.items() if a==t and mask(s)&m==m)
            recon[m,t]=intersection-sum(recon[g,t] for g in range(8) if g!=m and m&g==m)
    need(all(recon[m,t]==vals[m,t] for m in range(8) for t in T),'descending inversion')
    equal=all(total*vs[i]==sum(vs)*ts[t] for vs in profiles.values() for i,t in enumerate(T))
    need(equal==pattern_cross,'all rules and all targets characterize independence of the matches')
    finite=sum(v>0 for pr in profiles.values() for v in pr)
    signed={r:[str(Fraction(total*v,sum(p)*ts[t])) if v else None for t,v in zip(T,p)] for r,p in profiles.items()}
    single={n:next(r for r in regs if all(bool(r&(1<<m))==bool(m&(1<<n)) for m in range(8))) for n in range(3)}
    full=1<<7
    return {'observations':total,'occupied_keys':len(tab),'source_counts':dict(sorted(xs.items())),'target_counts':ts,'false_accepts':false,'false_refusals':miss,'finite_log_factors':finite,'ones':sum(v=='1' for row in signed.values() for v in row),'pattern_independent':pattern_cross,'source_tuple_independent':joint_cross,'singleton_profiles':[profiles[single[i]] for i in range(3)],'full_match_profile':profiles[full],'full_match_factors':signed[full]}
r=registry();need(len(r)==18 and sum(a&~b==0 for a in r for b in r)==129,'18/129/195')
out={n:diagnose(v,r) for n,v in tables().items()}
h=out['one_fixed_query_hidden_ternary_dependence'];need(h['ones']==36 and h['pattern_independent'] and not h['source_tuple_independent'],'hidden dependence in one agreement class')
p=out['same_marginals_independent_target'];need(p['false_accepts']==60 and p['false_refusals']==0 and p['ones']==54,'rank-one positive product example')
u=out['positive_independent_binary_sources'];need(set(u['source_counts'].values())=={3} and len(u['source_counts'])==8 and (u['occupied_keys'],u['observations'],u['false_accepts'],u['false_refusals'])==(10,24,0,0),'10 joint keys and independent source bits')
x=out['noisy_XOR'];need(x['singleton_profiles']==[(8,8)]*3 and x['full_match_profile']==(3,1) and x['full_match_factors']==['3/2','1/2'],'strictly positive noisy-XOR')
print(json.dumps(out,sort_keys=True,indent=2))
