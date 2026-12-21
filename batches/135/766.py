from itertools import combinations
for L,q in [(2,5),(3,11),(4,17),(5,29),(6,37),(7,53),(8,67)]:
    assert q>L*(L-1) and all(q%i for i in range(2,q))
    N=2**L
    def code(i,x):
        return sum(((i>>j)&1)*pow(x,j,q) for j in range(L))%q
    V=[[code(i,x) for x in range(q)] for i in range(N)]
    # Count by comparing the two opposite orientations of each evaluation.
    worst=2*L*q
    for i,j in combinations(range(N),2):
        def wins(h):
            a,b=i>>(h+1),j>>(h+1)
            u,v=(i>>h)&1,(j>>h)&1
            if a==b and u!=v:return 2*q*int(u<v)
            return sum(1 if A!=B else (2*int(u<v) if u!=v else int(C!=D))
                       for A,B,C,D in zip(V[a],V[b],V[i],V[j]))
        w=sum(map(wins,range(L)))
        worst=min(worst,w)
    assert worst>=L*q+q-(L-1)**2
    print(766,L,q,N,2*L*q+1,worst)
for k,q in [(100,47),(200,71),(400,109),(800,173),(1200,227)]:
    L,r=divmod(k-1,q)
    assert q**3>=8*k*k and q>=8*L*L and L>=2 and all(q%i for i in range(2,q))
    for i,j in combinations(range(2**L),2):
        lost=sum(code(i,x)==code(j,x) for x in range(r))
        assert lost<=L-1 and L*q+q-(L-1)**2+r-lost>=k
    print(766,'padding',k,L,q,r)
