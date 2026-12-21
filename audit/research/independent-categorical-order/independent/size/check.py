"""Private retrospective arithmetic for n=2 and n=3. No project imports."""

def require(flag, msg):
    if not flag:
        raise ValueError(msg)

def prod(xs):
    a = 1
    for x in xs:
        a *= x
    return a

def counts(p):
    # A match is one. The same count is assigned to each target value.
    return [prod(a if S >> i & 1 else b - a for i, (a, b) in enumerate(p)) for S in range(1 << len(p))]

def test(p, N, truth, good):
    n = len(p)
    patterns = range(1 << n)
    rules = [set(S for S in patterns if v >> S & 1) for v in range(1 << (1 << n))]
    rules = [F for F in rules if 0 not in F and (1 << n) - 1 in F and all((S | U) in F for S in F for U in patterns)]
    tables = [counts(p[r:]+p[:r]) for r in range(n)]
    require(all(min(W)>0 and 2*sum(W)==N for W in tables), "bad count table")
    rows = [[sum(W[S] for S in F) for F in rules] for W in tables]
    true_count = 0
    margins = []
    omissions = [0]*n
    for i, F in enumerate(rules):
        for j, G in enumerate(rules):
            delta = [v[i] - v[j] for v in rows]
            if F <= G:
                true_count += 1
                require(max(delta)<=0, "lost true inclusion")
            else:
                margins.append(max(delta))
                for k in range(n):
                    if max(delta[:k]+delta[k+1:])<=0:
                        omissions[k] += 1
    require((true_count, len(margins))==truth, "rule list incomplete")
    require((min(margins)>0)==good, "unexpected disposition")
    print("cells each target", tables[0], "N", N, "pairs", truth, "false accepted", sum(m<=0 for m in margins), "least best margin", min(margins), "omissions", omissions)

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def candidates(n, cap):
    if n==0:
        yield []
    else:
        for b in range(2, 1+cap//(2**(n-1))):
            for a in range(1, b):
                if gcd(a, b)==1:
                    for L in candidates(n-1, cap//b):
                        yield [(a,b)]+L

def exhaustive(n, limit):
    hist = {}
    checked = 0
    for p in candidates(n, limit//2):
        checked += 1
        W = counts(p)
        winners = set()
        for S in range(1, (1 << n)-1):
            # Directly sum all event counts. Each pattern is counted once.
            left = sum(c for U, c in enumerate(W) if U&S==S)
            right = sum(c for U, c in enumerate(W) if U|S!=S)
            if left>right:
                winners.add(S.bit_count())
        if len(winners)==n-1:
            hist[2*sum(W)] = hist.get(2*sum(W), 0)+1
    require(sorted(hist)==[limit], "threshold contradicted")
    print("n", n, "primitive ordered source tuples tested", checked, "all ranks covered by table size", hist)

test([(2,3),(1,2)], 12, (9,7), True)
test([(2,3),(1,2),(1,4)], 48, (129,195), True)
test([(2,3),(1,2),(1,3)], 36, (129,195), False)
test([(7,8),(1,2),(1,8)], 256, (129,195), True)
exhaustive(2, 12)
exhaustive(3, 48)
