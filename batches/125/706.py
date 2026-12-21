"""Finite tests of the subprime stopping argument. Run without -O."""
from fractions import Fraction
from math import isqrt,prod
from itertools import product
assert __debug__
def lpf(n):
    assert n>=2
    for p in range(2,isqrt(n)+1):
        if n%p==0:return p
    return n

# Test descent and count cycles, retaining the ordered pair.
N=256
limit=3*N
least=[0,1]+[lpf(s) for s in range(2,limit+1)]
def step(a,b):
    s=a+b
    p=least[s] if s<=limit else lpf(s)
    return b,(s if s==p else s//p)
def H(a,b):return a+2*b
def stop(a,b,t,k):
    initial=H(a,b)
    count=0
    for j in range(t):
        s=a+b
        d=least[s]
        if d==s:return 'prime'
        h=H(a,b)
        a,b=step(a,b)
        assert H(a,b)<=h
        if d==2:
            assert H(a,b)==h
        else:
            assert 6*H(a,b)<=5*h
            count+=1
        if count==k:
            assert 6**k*H(a,b)<=5**k*initial
            return 'contract'
    return 'late'
from collections import Counter
T=12
for k in (1,2,3):
    totals=Counter(stop(a,b,T,k) for a in range(1,N+1) for b in range(1,N+1))
    print(706,'contract / prime / late',k,*(totals[i] for i in ('contract','prime','late')))
cycle={}
for x in range(1,N+1):
    for y in range(1,N+1):
        seen={}
        p=x,y
        while p not in cycle and p not in seen:
            assert len(seen)<10000
            seen[p]=len(seen)
            p=step(*p)
        per=cycle[p] if p in cycle else len(seen)-seen[p]
        cycle.update(dict.fromkeys(seen,per))
print(706,'periods',sorted(Counter(cycle[x,y] for x in range(1,N+1) for y in range(1,N+1)).items()))
assert cycle[1,1]==18 and step(1,1)==(1,2)
assert stop(13,61,12,3)=='prime'

# Integrality of every intermediate point follows by reversing the last pair.
# Drop primality and minimum-factor restrictions, retain exact divisibility.
for ds in product((2,3,5),repeat=3):
    states=[]
    for a,b in product(range(1,33),repeat=2):
        x,y=a,b
        for d in ds:
            if (x+y)%d:break
            x,y=y,(x+y)//d
        else:states.append((x,y))
    def inside(x,y):
        for d in ds[::-1]:x,y=d*y-x,x
        return 1<=x<=32 and 1<=y<=32
    assert len(states)==len(set(states))
    assert set(states)=={p for p in product(range(1,33),repeat=2) if inside(*p)}
    for d in range(1,36):
        n=sum((x+y)%d==0 for x,y in states)
        assert abs(n-Fraction(31**2,d*prod(ds)))<=4*32
print(706,'polygon tests',27*35)
for z in [2,3,5,7,11,13]:
    primes=[p for p in range(2,z+1) if lpf(p)==p]
    support=[]
    for d in range(1,z+1):
        if all(d%(p*p) for p in primes):
            S=[p for p in primes if d%p==0]
            support.append((S,prod(p-1 for p in S)))
    G=sum(Fraction(1,f) for S,f in support)
    def score(s):
        return sum(Fraction(prod(1-p for p in S if s%p==0),f) for S,f in support)
    period=prod(primes)
    assert sum(score(s)**2 for s in range(period))==period*G
    assert score(1)==G
print(706,'sieve checked through period',period)
