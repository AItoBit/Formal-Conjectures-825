"""Possible stalled incidence patterns on at most six remaining facets."""
from itertools import combinations
def check(m):
    supports=[frozenset(c) for r in range(4,m+1) for c in combinations(range(m),r)]
    results=[]
    def visit(W,start):
        if len(W)>=4:
            T=[frozenset(i for i,A in enumerate(W) if j in A) for j in range(m)]
            if min(map(len,T))>=4 and all(len(a&b&c)<=2 for a,b,c in combinations(T,3)):
                if all(len(a)!=4 or all(len(a-b)!=1 for b in T) for a in T):
                    results.append(tuple(sorted(tuple(sorted(set(range(m))-a)) for a in W)))
        if len(W)>=11:return
        for i in range(start,len(supports)):
            A=supports[i]
            if any((len(a)==4 and len(a-A)==1) or (len(A)==4 and len(A-a)==1) for a in W):continue
            if any(len(a&b&A)>2 for a,b in combinations(W,2)):continue
            visit(W+[A],i)
    visit([],0)
    print(m,len(results),results[:1])
    return results
for m in [4,5,6]:
    S=check(m)
    if m<6:assert not S
    else:
        assert len(S)==15
        for R in S:
            assert len(R)==6 and len(set(R))==3
            assert all(len(a)==2 and R.count(a)==2 for a in set(R))
            assert len(set.union(*(set(a) for a in R)))==6
