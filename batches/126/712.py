"""Exact moments by counting compatible independent worker rankings."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial as fac, prod

def moments(n,m):
    assert 1<=n<=m
    first=second=0
    workers=range(m)
    firms=range(n)
    assigns=list(permutations(workers,n))
    rankings=list(permutations(firms))
    masks={(i,j):sum(1<<l for l,r in enumerate(rankings) if r[i]<r[j])
           for i in firms for j in firms}
    for tail in product(permutations(workers),repeat=n-1):
        ranks=(tuple(workers),)+tail
        good=[]
        for mu in assigns:
            allowed=[(1<<fac(n))-1]*m
            for i,r in enumerate(ranks):
                for w in workers:
                    if r[w]<r[mu[i]]:
                        if w not in mu:
                            allowed[w]=0
                        else:
                            allowed[w]&=masks[mu.index(w),i]
            if all(allowed):
                good.append(allowed)
        first+=sum(prod(v.bit_count() for v in a) for a in good)
        second+=sum(prod((u&v).bit_count() for u,v in zip(a,b)) for a in good for b in good)
    den=fac(m)**(n-1)*fac(n)**m
    return Q(first,den),Q(second,den)

def direct(n,m):
    hist={}
    for F in product(permutations(range(m)),repeat=n):
        for W in product(permutations(range(n)),repeat=m):
            s=sum(not any(F[i][w]<F[i][mu[i]] and
                   all(v!=w or W[w][i]<W[w][j] for j,v in enumerate(mu))
                   for i in range(n) for w in range(m))
                   for mu in permutations(range(m),n))
            hist[s]=hist.get(s,0)+1
    return hist

if __name__=="__main__":
    assert direct(2,3)=={1:276,2:12}
    for m in range(2,8):
        p=Q(1,4*m*(m-1))
        a,b=moments(2,m)
        assert (a,b)==(1+p,1+3*p)
        print(712,m,a,b,b/a**2)
