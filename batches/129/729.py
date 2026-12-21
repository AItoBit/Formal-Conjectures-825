"""Finite cube Kochen-Specker search. Python 3.10+."""
from itertools import product,combinations,permutations
from math import gcd
from collections import Counter
assert __debug__
V = [v for v in product(range(-2,3),repeat=3) if v>(0,0,0) and gcd(*v)==1]

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def prim(z):
    g=gcd(*z)
    return tuple(a//g if z>(0,0,0) else -a//g for a in z)
def cross(x,y):
    return prim(tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)))
C={cross(x,y) for x,y in combinations(V,2)}-set(V)
D={cross(x,y) for x,y in combinations(V,2) if not dot(x,y)}-set(V)
assert all(sum(not dot(x,v) for v in V)==2 for x in D)
A={(x,y) for x,y in combinations(sorted(C),2) if not dot(x,y) and
    (cross(x,y) in V or x in D and y in D)}
def orbit(vs):
    return {tuple(sorted(prim(tuple(x[p[i]]*s[i] for i in range(3))) for x in vs))
            for p in permutations(range(3)) for s in product((-1,1),repeat=3)}
assert len(A)==24 and A==orbit(min(A))
print(len(C),len(D),len(A),min(A))

def search(V):
    N=len(V)
    
    P=[(i,j) for i,j in combinations(range(N),2) if sum(a*b for a,b in zip(V[i],V[j]))==0]
    adj=[sum(1<<(i^j^k) for i,j in P if k in (i,j)) for k in range(N)]
    def bits(m):
        while m:
            u=m&-m
            yield u.bit_length()-1
            m^=u
    def mk(sub):
        return sum(1<<i for i in sub)
    T=[mk(t) for t in combinations(range(N),3) if all(p in P for p in combinations(t,2))]
    U=(1<<N)-1
    def color(s):
        def rec(todo,ban):
            if not todo:return 0
            k=min(todo,key=lambda t:(t&~ban).bit_count())
            for i in bits(k&~ban):
                u=1<<i
                a=rec([t for t in todo if not t&u],ban|adj[i])
                if a is not None:return a|u
        return rec([t for t in T if t&s==t],0)
    core=mk(i for i in range(N) if sum(bool(t>>i&1) for t in T)>1)
    parts=[1<<i for i in bits(core)]+sorted([t&~core for t in T if t&~core],key=int.bit_count,reverse=True)
    assert sum(parts)==U and sum(p.bit_count() for p in parts)==N
    ans=[]
    stats=Counter()
    def branch(k,s,fixed):
        if fixed.bit_count()>31:return
        c=color(s)
        if c is not None:
            assert all(not(c>>i&1 and c>>j&1) for i,j in P)
            assert all(c&t for t in T if t&s==t)
            stats['color']+=1
            return
        if k==len(parts):
            ans.append(s)
            return
        branch(k+1,s^parts[k],fixed)
        branch(k+1,s,fixed|parts[k])
    branch(0,U,0)
    print(len(V),len(P),len(T),len(parts),stats,Counter(s.bit_count() for s in ans))
    print([V[i] for i in bits(ans[0])])
    return {tuple(V[i] for i in bits(m)) for m in ans}
a=search(V)
assert len(a)==6 and a==orbit(min(a))
b=search(V+list(min(A)))
assert b == a
