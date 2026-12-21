"""Retrospective count tests. No imports, no repository code, no floating-point arithmetic."""
def need(condition, message):
    if not condition:
        raise ValueError(message)

def tables(n, N, masses=None, marginals=()):
    if masses is None:
        masses=[N]
    if len(marginals)==n+1:
        yield marginals, masses
        return
    for hit in range(1,N):
        if all((q*hit)%N==0 for q in masses):
            left=[(q*hit)//N for q in masses]
            other=[a-b for a,b in zip(masses,left)]
            yield from tables(n,N,other+left,marginals+(hit,))

def rules(n):
    top=(1<<n)-1
    for word in range(1<<(top-1)):
        F={a for a in range(1,top) if word>>(a-1)&1}|{top}
        if all((x|y) in F for x in F for y in range(top+1)):
            yield F

def one(n,N,levels):
    return next(m for h,m in tables(n,N) if levels==h)

def profile(n,objects,m):
    need(len(m)==2**(n+1) and min(m)>0,"bad cell multiplicity")
    totals=[[sum(m[i+t*2**n] for i in F) for F in objects] for t in (0,1)]
    need(all(totals[0][i]*sum(m[2**n:])==totals[1][i]*sum(m[:2**n]) for i in range(len(objects))),"dependent target")
    need(all(all(nums[i] <= nums[j] for nums in totals) for i,F in enumerate(objects) for j,G in enumerate(objects) if F <= G), "lost a true implication")
    pairs={(i,j) for i in range(len(objects)) for j in range(len(objects)) if not objects[i]<=objects[j]}
    margins={(i,j):max(nums[i]-nums[j] for nums in totals) for i,j in pairs}
    return margins

def check(n,units,names,expected,positive=True):
    objs=list(rules(n))
    masses=[one(n,units,ms) for ms in names]
    outputs=[profile(n,objs,m) for m in masses]
    diffs=[max(o[p] for o in outputs) for p in outputs[0]]
    missed=sorted(p for p in outputs[0] if all(o[p]<=0 for o in outputs))
    lost=[sum(all(o[p]<=0 for i,o in enumerate(outputs) if i!=s) for p in outputs[0]) for s in range(len(outputs))]
    print("counts",units,names,"false accepted",len(missed),"least best margin",min(diffs),"false after one omission",lost)
    need(bool(missed)!=positive,"wrong separating family")
    need(len(diffs)==expected,"wrong false pair count")
    return len(missed),min(diffs),lost

def cycle(numerators,den):
    return [numerators[-j:]+numerators[:-j]+(den//2,) for j in range(len(numerators))]

def audit(n,bound,expected):
    objs=list(rules(n))
    top=2**n-1
    probes={a:(objs.index({z for z in range(top+1) if z&a==a}), objs.index({z for z in range(top+1) if z&(~a)})) for a in range(1,top)}
    pairs={(i,j) for i in range(len(objs)) for j in range(len(objs)) if not objs[i]<=objs[j]}
    actual=(len(objs),len(objs)**2-len(pairs),len(pairs))
    need(actual==expected,"incorrect rule or pair count")
    print("n",n,"rules,true,false",actual)
    full=set(probes)
    levels={}
    grouped={}
    witnesses=[]
    for N in range(1,bound+1):
        for marg,m in tables(n,N):
            need(sum(m)==N and all(type(x)==int for x in m),"bad splitting")
            output=profile(n,objs,m)
            probes_here=frozenset(a for a,pair in probes.items() if output[pair]>0)
            need(all(a&b in (a,b) for a in probes_here for b in probes_here),"incomparable probes in one table")
            size=len(probes_here)
            if size==n-1:
                witnesses.append((N,marg))
            levels.setdefault(N,[0]*n)[size]+=1
            shape=tuple(p for p in sorted(pairs) if output[p]>0)
            grouped.setdefault(shape,[]).append((N,marg,probes_here))
    print("all sizes with legal product tables, counts by number of probes they detect",levels)
    print("number of legal product tables",sum(sum(v) for v in levels.values()),"full chain witnesses",witnesses)
    need(witnesses and all(N==bound for N,m in witnesses),"bad optimum")
    best={frozenset():(0,0)}
    for N in sorted(levels):
        here=[set(v) for v,rows in grouped.items() if any(M==N for M,_,_ in rows)]
        for cover in here:
            for prev,(cost,count) in list(best.items()):
                joint=frozenset(cover|prev)
                best[joint]=min(best.get(joint,(10**9,10**9)),(cost+N,count+1))
        if frozenset(pairs) in best:
            print("full pair cover at cap",N,"best sum and count",best[frozenset(pairs)])
    need(best[frozenset(pairs)]==(bound*n,n),"incorrect total optimum")
    print("shape count",len(grouped),"union count",len(best))
audit(2,12,(4,9,7))
audit(3,48,(18,129,195))
check(2,12,cycle((6,4),12),7)
check(3,48,cycle((32,24,12),48),195)
check(3,48,cycle((36,24,16),48),195)
check(3,40,cycle((32,20,20),40)+cycle((20,20,8),40),195)
check(3,36,cycle((24,18,12),36),195,False)
need(check(3,256,cycle((224,128,32),256),195)==(0,40,[15]*3),"incorrect original fixture")
