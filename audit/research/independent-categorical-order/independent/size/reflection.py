"""Direct integer checks without using the reflection shortcut."""
def prod(L):
    z=1
    for v in L:
        z*=v
    return z

def require(test, name):
    if not test:
        raise ValueError(name)

def margins(P):
    return [prod(a for a,d in P[:r])*prod(d for a,d in P[r:])
            -prod(d for a,d in P)+prod(d for a,d in P[:r])*prod(d-a for a,d in P[r:])
            for r in range(1,len(P))]

def reflected(n, tie=False):
    m=n//2
    D=[2**(2**j) for j in range(1,m+1)]
    if tie:
        D[0]=2
    return [(v-1,v) for v in D[::-1]]+[(1,2)]*(n%2)+[(1,v) for v in D]

for n in range(4,21):
    P=reflected(n)
    M=margins(P)
    exponent=4*(2**(n//2))-3+(n%2)
    require(len(M)==n-1 and min(M)>0 and M==M[::-1], "reversal")
    require(2*prod(d for _,d in P)==2**exponent, "size")
    require(prod(min(a,d-a) for a,d in P)==1, "primitive cell")
    failed=[k+1 for k,v in enumerate(margins(reflected(n,True))) if v<=0]
    require(n//2 in failed, "tie not caught")
    print(n,exponent,"bad control failed cuts",failed)

for P, expected in [([(2,3),(1,2)],[1]), ([(3,4),(1,2),(1,3)],[2,1]),
                    ([(2,3),(1,2),(1,3)],[0,0])]:
    require(margins(P)==expected, "small marginals")
    print(P, "margins", margins(P))

def verify(n, P, orders, expect):
    patterns=range(1<<n)
    rules=[]
    for b in range(1<<(len(patterns)-2)):
        F={s for s in patterns if ((b<<1) | (1<<(len(patterns)-1)))>>s&1}
        if all((u|s) in F for u in F for s in patterns):
            rules.append(F)
    require(len(rules)=={2:4,3:18,4:166}[n],"rule count")
    vectors=[]
    for order in orders:
        W=[prod(a if S>>j&1 else d-a for j,(a,d) in zip(order,P)) for S in patterns]
        vectors.append([sum(W[s] for s in F) for F in rules])
    false_accepted=0
    omitted=[0]*len(orders)
    for i,F in enumerate(rules):
        for j,G in enumerate(rules):
            rev=[k for k,V in enumerate(vectors) if V[i]>V[j]]
            if F<=G:
                require(not rev,"lost inclusion")
            elif len(rev)==0:
                false_accepted+=1
            elif len(rev)==1:
                omitted[rev[0]]+=1
    require((false_accepted==0)==expect,"unexpected decision")
    if expect:
        require(min(omitted)>0,"dispensable")
    print("n",n,"tested",len(rules)**2,"accepted false",false_accepted,"additional after omission",omitted)

verify(2,[(2,3),(1,2)],[(0,1),(1,0)],True)
orders3=[(0,1,2),(1,2,0),(2,0,1)]
verify(3,[(3,4),(1,2),(1,3)],orders3,True)
verify(3,[(2,3),(1,2),(1,3)],orders3,False)
orders4=[(0,1,2,3),(1,2,3,0),(2,3,0,1),(3,0,1,2),(0,2,1,3),(1,3,2,0)]
verify(4,reflected(4),orders4,True)
verify(4,reflected(4,True),orders4,False)
