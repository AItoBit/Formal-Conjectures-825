"""Exact arithmetic with no primality oracle. Python 3.10+."""
from math import isqrt,lcm

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def fib_pair(n,m):
    a,b=0,1
    for bit in bin(n)[2:]:
        x,y=a*(2*b-a)%m,(a*a+b*b)%m
        a,b=(y,(x+y)%m) if bit=='1' else (x,y)
    return a,b
def A(n,m):
    a,b=fib_pair(n,m)
    return (3*a+b)%m
def rank(p):
    for k in range(1,p+2):
        if not fib_pair(k,p)[0]:
            return k
    raise AssertionError
a,b=1,4
primes=[]
for n in range(45):
    assert b*b-a*(a+b)==11*(-1)**n
    assert a==A(n,2**60)
    if prime(a):primes.append((n,a))
    a,b=b,a+b
print(725,"prime terms through 44",primes)
pr=[p for p in range(2,1001) if prime(p)]
M=lcm(*range(1,1002))
for p in pr:
    r=rank(p)
    assert M%r==0 and A(M,p)!=0
    hits=[k for k in range(3*r) if not A(k,p)]
    if hits:assert hits==[hits[0]+j*r for j in range(3)]
print(725,"cutoff 1000",len(pr),"index bits",M.bit_length())
# n = 6 mod 3 avoids 2, n = 6 mod 4 avoids 3, n = 6 mod 5 avoids 5.
# A_6 = 37. In the progression n = 6 mod 60 seek four prime factors.
rules=[(p,rank(p),a) for p in pr for a in range(rank(p)) if not A(a,p)]
for n in range(66,600000,60):
    factors=[p for p,r,a in rules if n%r==a]
    if len(factors)>=4:
        assert factors[0]>5
        T=lcm(60,*(rank(p) for p in factors))
        for p in pr:
            if p<=5 or p in factors:
                assert T%rank(p)==0
                assert all((A(n+j*T,p)==0)==(p in factors) for j in range(11))
        print(725,"rough composite progression",n,T,factors)
        break
else:raise AssertionError
# Valuation freezing on the initial stage for cutoff 5.
q=37
k=next(j for j in range(1,6000) if fib_pair(j,q*q)==(0,1))
n=6+lcm(60,k)
assert A(n,q*q)==q
assert all(A(n,p) for p in (2,3,5))
print(725,"frozen valuation",n,k)
