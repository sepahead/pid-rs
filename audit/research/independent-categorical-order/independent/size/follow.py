"""Exact counts for the reflected construction. Builtins only."""
def need(ok,name):
    if not ok:
        raise ValueError(name)
def prod(items):
    result=1
    for v in items:
        result*=v
    return result
def weights(n):
    low=[(1,2**(2**j)-1) for j in range(1,n//2+1)]
    return [(v,u) for u,v in reversed(low)]+[(1,1)]*(n%2)+low
def margins(w):
    # For prefix, multiply its match choices by remaining totals.
    # For disjunction outside, subtract counts matching no outside position.
    totals=[a+b for a,b in w]
    size=prod(totals)
    return [prod(a for a,b in w[:k])*prod(totals[k:])+prod(totals[:k])*prod(b for a,b in w[k:])-size for k in range(1,len(w))]
def direct(w):
    # Make the explicit table (one target) at every pattern.
    return [prod(a if p>>i&1 else b for i,(a,b) in enumerate(w)) for p in range(2**len(w))]
def scan(w):
    c=direct(w)
    return [sum(r for i,r in enumerate(c) if i&p==p)-sum(r for i,r in enumerate(c) if i&~p) for p in range(1,len(c)-1)]
for n in range(4,21):
    w=weights(n); m=n//2; s=n%2
    N=2*prod(a+b for a,b in w)
    L=margins(w)
    exp=4*2**m-3+s
    need(N==2**exp,"wrong denominator")
    need(prod(min(a,b) for a,b in w)==1,"no unit cell")
    need(exp<2**n,"larger than old")
    need(len(L)==n-1 and min(L)>0 and L==list(reversed(L)),"missed prefix")
    if n<=10:
        C=direct(w)
        need(sum(C)*2==N and min(C)==1,"wrong explicit total")
        all_gaps=scan(w)
        need([j for j,z in enumerate(all_gaps,1) if z>0]==[2**k-1 for k in range(1,n)],"missing or extra prefix")
        need([z for z in all_gaps if z>0]==L,"probe discrepancy")
    print("n",n,"exponent",exp,"margins",L if n<=7 else "all positive and symmetric")
for n,w,gap in [(2,[(2,1),(1,1)],[1]),(3,[(3,1),(1,1),(1,2)],[2,1])]:
    need(margins(w)==gap,"small exception")
    print(n,"exception",2*sum(direct(w)),margins(w))
def negative(name,w,idx,expected):
    a=scan(w)
    need(a[2**idx-2]==expected and expected<=0,name)
    print("negative",name,"prefix",idx,"gap",expected)
negative("shifted exponent",[(3,1),(1,1),(1,1),(1,3)],2,-16)
negative("reversed high side only",[(3,1),(15,1),(1,3),(1,15)],1,-844)
negative("wrong q2",[(7,1),(3,1),(1,1),(1,3),(1,7)],1,-88)
negative("small three-source tie",[(2,1),(1,1),(1,2)],1,0)
def direct4():
    # Project chain partition, extending singleton chains in increasing axis order.
    lists=[(0,1,2,3),(3,0,1,2),(2,0,3,1),(2,3,0,1),(1,2,3,0),(1,3,0,2)]
    families=[]
    for h in range(1<<14):
        S={p for p in range(1,15) if h>>(p-1)&1}|{15}
        if all((p|q) in S for p in S for q in range(16)):
            families.append(S)
    need(len(families)==166,"enumeration incomplete")
    rows=[]
    for perm in lists:
        w=weights(4)
        counts=direct([w[perm.index(i)] for i in range(4)])
        rows.append([sum(counts[x] for x in F) for F in families])
    mistakes=0
    true=false=0
    losses=[0]*6
    best=8192
    for i,F in enumerate(families):
        for j,G in enumerate(families):
            gaps=[r[i]-r[j] for r in rows]
            if F<=G:
                true+=1
                need(max(gaps)<=0,"true failed")
            else:
                false+=1
                need(max(gaps)>0,"missed false pair")
                best=min(best,max(gaps))
                if sum(t>0 for t in gaps)==1:
                    losses[gaps.index(max(gaps))]+=1
    need((true,false)==(7246,20310) and min(losses)>0,"wrong count or redundancy")
    print("n4 all pairs",true,false,"margin",best,"lost after omission",losses)
direct4()
