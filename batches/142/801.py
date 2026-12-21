from itertools import combinations
from math import comb
def catalan(k):return comb(2*k,k)//(k+1)
def cross(u,v):
    a,b=u;c,d=v
    return a<c<b<d or c<a<d<b
for n in range(4,9):
    C=[(i,j) for i in range(n) for j in range(i+2,n) if (i,j)!=(0,n-1)]
    assert C==[(i,j) for i in range(n) for j in range(n) if i+2<=j and j+1<i+n]
    T=[set(t) for t in combinations(C,n-3) if not any(cross(u,v) for u,v in combinations(t,2))]
    assert len(T)==catalan(n-2)
    adj=[sum(1<<j for j,t in enumerate(T) if i!=j and t&s) for i,s in enumerate(T)]
    bound=catalan(n-3)
    assert sum((0,2) in t for t in T)==bound
    def exceeds(vertices,k):
        if k<0:return True
        if vertices.bit_count()<=k:return False
        # Greedily color into independent classes and branch in reverse order.
        order=[]
        z=vertices
        colors=0
        while z:
            colors+=1
            rest=z
            while rest:
                bit=rest&-rest
                i=bit.bit_length()-1
                order.append((bit,i,colors))
                z^=bit
                rest=(rest^bit)&~adj[i]
        for bit,i,c in reversed(order):
            if c<=k:return False
            if exceeds(vertices&adj[i],k-1):return True
            vertices^=bit
        return False
    assert not exceeds((1<<len(T))-1,bound)
    print('801 sides',n,'triangulations',len(T),'max',bound)
