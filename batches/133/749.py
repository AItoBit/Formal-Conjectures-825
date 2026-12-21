"""Stable residues for tetration and pentation, then a root transfer."""
from math import gcd,isqrt,factorial
from functools import lru_cache

@lru_cache(None)
def phi(m):
    return sum(gcd(i,m)==1 for i in range(1,m+1))

# These routines return values capped at a fixed cutoff exactly.
def capped(a,h,c):
    if c<=1 or h==0:return 1
    t=1
    for _ in range(h):
        t=min(c,a**t)
        if t==c:break
    return t

@lru_cache(None)
def height(a,m):
    if m==1:return 0
    return 1+max(height(a,phi(m)),m.bit_length())

def tower(a,h,m):
    if m==1:return 0
    if h==0:return 1
    c=m.bit_length()
    exponent=capped(a,h-1,c)
    if exponent>=c:exponent=tower(a,h-1,phi(m))+c*phi(m)
    return pow(a,exponent,m)

def pent(a,n,m):
    # a pentated to n is a tower with previous pentation as height.
    if n==0:return 1%m
    H=height(a,m)
    t=1
    for _ in range(n-1):
        t=capped(a,t,H)
        if t>=H:break
    return tower(a,t,m)

for m in range(2,180):
    for h,v in enumerate([1,2,4,16,65536,2**65536]):
        assert tower(2,h,m)==v%m
    for n,v in enumerate([1,2,4,65536]):assert pent(2,n,m)==v%m
    for a in (2,3):
        h=height(a,m)
        assert tower(a,h,m)==tower(a,h+1,m)==pent(a,h+2,m)

certs=[]
for p in range(7,251):
    if p%3!=1 or any(p%i==0 for i in range(2,isqrt(p)+1)):continue
    root=next(t for t in range(p) if (t*t+t+1)%p==0)
    N=max(p,height(2,p),height(3,p)+2)
    a=tower(2,N,p)
    b=pent(3,N,p)
    n=N+(root*b*pow(a,-1,p)-N)%p
    for j in range(4):
        k=n+j*p
        x,y=k*tower(2,k,p),pent(3,k,p)
        assert (x*x+x*y+y*y+factorial(k))%p==0
    certs.append((p,n))
assert certs
print(749,'stabilized progression pairs',certs)
