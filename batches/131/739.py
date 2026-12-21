from progression import *
from math import prod
jumps=[]
for n in range(5,4096,2):
    a,P,_,_=row(n)
    b,Q,_,_=row(2*n)
    E=next(p for p in primes if p%n==2 and p!=2)
    assert a==b and Q==max(P,E)
    if Q>P:jumps.append((F(Q,P),n,P,Q))
print(739,'strict jumps',len(jumps),'largest relative',max(jumps))
for B in range(1,101):
    t=prod(p for p in primes if p<=B+2)
    n=t+1
    for j in range(1,B+1,2):
        r=next(p for p in primes if (j+2)%p==0)
        assert 1<r<j*n+2 and (j*n+2)%r==0
print(739,'primorial gaps checked through',B)
