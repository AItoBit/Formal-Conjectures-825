from math import gcd
N=300000
s=[0]*(N+2)
for d in range(1,N+2):
    for i in range(d,N+2,d):s[i]+=d
def primes(x):
    fac=[]
    p=3
    while p*p<=x:
        if x%p==0:
            fac.append(p)
            while x%p==0:x//=p
        p+=2
    if x>1:fac.append(x)
    return fac
sol=[]
for n in range(1,N+1):
    if s[n]!=s[n+1]:continue
    e=n+n%2
    o=2*n+1-e
    t=e&-e
    P=primes(o)
    assert (2*t-1)*e<=s[o]*t and s[o]%(2*t-1)==0
    if len(P)<=2:
        assert 3 in P and t<=4
        if t==4:assert P==[3,5]
    sol.append(n)
print('794 equal sums',len(sol),'through',N,sol[:8])
