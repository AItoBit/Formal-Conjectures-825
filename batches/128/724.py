"""Finite tests of the collision and distance bounds. No dependencies."""
from itertools import permutations
from math import isqrt

def prime(m):
    return m>=2 and all(m%d for d in range(2,isqrt(m)+1))

def singly(a):
    n=len(a)
    return all(len({a[(i+h)%n]-a[i] for i in range(n)})==n for h in range(1,n))

def all_windows(a):
    n=len(a)
    for k in range(n):
        r=a[k:]+a[:k]
        for h in range(1,n):
            if len({r[i+h]-r[i] for i in range(n-h)})<n-h:
                return False
    return True

def welch(p):
    for g in range(1,p):
        w=tuple(pow(g,i,p) for i in range(p-1))
        if len(set(w))==p-1:
            yield w

for n in range(1,10):
    words=list(welch(n+1)) if prime(n+1) else []
    count=0
    for tail in permutations(range(2,n+1)):
        a=(1,)+tail
        flag=singly(a)
        assert flag==all_windows(a)==(a in words)
        count+=int(flag)
    print(724,n,count)

cases=0
minimum=None
for p in range(3,102,2):
    if not prime(p):
        continue
    n=p-1
    w=next(welch(p))
    pos={x:i for i,x in enumerate(w)}
    inv=[0]+[pow(i,-1,p) for i in range(1,p)]
    for u,v in permutations(range(1,p),2):
        bad=[0,0]
        good=0
        for y in range(1,p):
            if y in (u,v):continue
            x=u*(y-v)*inv[(y-u)%p]%p
            t=x+y-v
            z=t%p
            assert x not in (0,u,v) and z!=0
            assert (pos[y]-pos[u])%n==(pos[z]-pos[x])%n
            if 1<=t<=n:
                assert z-x==y-v
                good+=1
            else:
                bad[int(y>v)]+=1
        assert 5*bad[0]<=4*(v-1) and 5*bad[1]<=4*(n-v)
        assert 5*good>=n-6
        if p==101:minimum=good if minimum is None else min(minimum,good)
        cases+=1
print(724,"ordered changes",cases,"minimum usable y for p=101",minimum)
