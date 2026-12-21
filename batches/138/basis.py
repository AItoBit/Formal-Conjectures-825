from itertools import combinations
from functools import lru_cache

def sigma(m,A):
    c=[0]*m
    for i,x in enumerate(A):
        c[2*x%m]+=1
        for y in A[:i]:c[(x+y)%m]+=2
    return c

@lru_cache(None)
def bases(m):
    # Every translation orbit has a member containing 0.
    # At most k(k+1)/2 sums, and k^2 <= mR.
    r=m
    best=[]
    for k in range(1,m+1):
        if k*k>m*r:break
        if k*(k+1)<2*m:continue
        for tail in combinations(range(1,m),k-1):
            a=(0,)+tail
            c=sigma(m,a)
            if not min(c):continue
            u=max(c)
            if u<r:r,best=u,[]
            if u==r:best.append(a)
    return r,best

