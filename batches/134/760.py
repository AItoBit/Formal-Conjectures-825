from itertools import combinations,product
from math import comb
# On sorted endpoints every valid matching is FIFO.
def rows(m,n):
    for s in combinations(range(m),2*n):
        for L in combinations(s,n):
            R=[x for x in s if x not in L]
            if all(a<b for a,b in zip(L,R)):yield tuple(zip(L,R))
if __name__=='__main__':
    for n in range(1,6):
        m=3*n-2
        a=list(rows(m,n))
        assert len(a)==comb(m,2*n)*comb(2*n,n)//(n+1)
        assert all(len({v<2*n-1 for u,v in r})==2 for r in a)
        print(760,n,m,len(a))
