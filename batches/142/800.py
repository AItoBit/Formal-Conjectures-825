import numpy as np
from math import gcd
N=3000
U=np.arange(N+1,dtype=np.int64)
prime=U>=2
for i in range(2,N+1):
    if prime[i]:prime[2*i::i]=False
ps=U[prime]
prod=ps[:,None]*ps
fail=[]
small=0
for q in range(2,N+1):
    k=int(np.searchsorted(ps,q,side='right'))
    unit=np.gcd(U[:q],q)==1
    r=np.bincount((prod[:k,:k]%q).ravel(),minlength=q)
    counts=r[unit]
    M=len(counts)
    a=ps[:k][q%ps[:k]!=0]
    assert int(counts.sum())==len(a)**2
    if q<=120:
        for i in U[:q][unit]:
            assert r[i]==sum(1 for p in a if prime[int(i)*pow(int(p),-1,q)%q])
    missing=U[:q][unit & (r==0)]
    if len(missing):fail.append((q,list(map(int,missing))))
    if int(counts.min())==1:small+=1
    # Number of omissions bounded by the ordered multiplicative energy.
    E=int(counts@counts)
    assert (M-len(missing))*E>=len(a)**4
print('800 moduli with omissions through',N,len(fail),'last three',fail[-3:],'minimum one',small)
# Identify a forced large first factor for the extremal modulus found in C++.
from sympy import primerange
q=9419
P=list(primerange(2,q+1))
left={i for i in range(1,q) if gcd(i,q)==1}
for u in P:
    if u>=641:break
    left.difference_update((u*v)%q for v in P)
assert left and left<={(641*v)%q for v in P}
print('800 q=9419 classes requiring 641 as least first factor',sorted(left))
from sympy import isprime
for a,v in [(1,59),(-1,61)]:
    u=61
    q=(u*v-a)//2
    assert isprime(u) and isprime(v) and max(u,v)<=q and (u*v-a)%q==0
    assert (q+a)%30==0
    for p in (2,3,5):
        partner=a*pow(p,-1,q)%q
        assert partner==(q+a)//p and not isprime(partner)
    print('800 explicit obstruction with witness',q,a,u,v)
assert 1 in dict(fail)[29]
assert 13*19%31==30
