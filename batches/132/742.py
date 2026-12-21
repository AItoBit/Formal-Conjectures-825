"""Exact divisor sums and tail certificates. No real logarithms needed."""
from fractions import Fraction as Q
from math import isqrt,prod
def sigma(n):
    return sum(i+(n//i if i*i<n else 0) for i in range(1,isqrt(n)+1) if n%i==0)
def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def nextprime(p):
    p+=1
    while not prime(p):p+=1
    return p
for m,p in [(1,2),(5,2),(6,5),(21,11)]:
    assert m%p and prime(p)
    for j in range(1,10):
        n=m*p**j
        a=Q(sigma(m)*p,m*(p-1))
        assert n*a-sigma(n)==Q(sigma(m),p-1)
    print(742,'saturated',a,n)
for m in [1,6,25]:
    paths=[(m,Q(sigma(m),m))]
    for j in range(1,3):
        new=[]
        for n,r in paths:
            p=nextprime(max(4*sigma(n),n*n))
            q=nextprime(4*p)
            assert prime(p) and prime(q) and 2*r/p < Q(1,n)
            assert r+2*r/q < r+r/p
            for t in (p,q):
                z=r*(1+Q(1,t))
                assert z-r < Q(1,n)
                new.append((n*t,z))
        paths=new
    assert len({z for _,z in paths})==4
    print(742,'branches',m,len(paths),max(n.bit_length() for n,r in paths))
