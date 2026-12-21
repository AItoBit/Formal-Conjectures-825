"""Directed rational bounds on log, and exhaustive reduced-class minima."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,isqrt
from pathlib import Path
M=1000000
s=bytearray(b'\1')*(M+1)
s[:2]=bytes(2)
for i in range(2,isqrt(M)+1):
    if s[i]:s[i*i::i]=bytes((M-i*i)//i+1)
primes=[i for i in range(M+1) if s[i]]
@lru_cache(None)
def logint(n):
    k=n.bit_length()-1
    def bounds(z):
        x=sum(2*z**i/i for i in range(1,23,2))
        return x,x+2*z**23/(23*(1-z*z))
    return tuple(int(k*a*10**12)+int(b*10**12)+2*j for j,(a,b) in enumerate(zip(
        bounds(F(1,3)),bounds(F(n-2**k,n+2**k)))))
def row(n):
    phi=sum(gcd(a,n)==1 for a in range(n))
    seen={}
    for p in primes:
        if n%p:
            seen.setdefault(p%n,p)
            if len(seen)==phi:break
    assert len(seen)==phi
    P=max(seen.values())
    assert P==p
    a,b=logint(n)
    c,d=logint(phi)
    return phi,P,F(P*10**24,phi*b*d),F(P*10**24,phi*a*c)
def entries(lo=4,hi=4096):
    for n in range(lo,hi+1):
        yield (n,*row(n))
def report(tag,r):
    n,phi,p,l,u=r
    print(tag,n,phi,p,p%n,int(l*10**8),int(u*10**8)+1,'units 1e-8')
