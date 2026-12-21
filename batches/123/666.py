from math import lcm, gcd
from fractions import Fraction
from collections import Counter
from itertools import product
# Small complete periods, with and without a fixed dyadic progression
for m in range(3,202,2):
    r=1
    while pow(2,r,m)!=1:r+=1
    for step in (1,8):
        L=lcm(m,r)
        per=L//gcd(step,L)
        a=Counter((k*pow(2,k,m)-1)%m for k in range(3,3+step*per,step))
        assert len(a)==m and set(a.values())=={per//m}
print(666,'200 full distributions')
P=[3,5,7,11,13]
L=lcm(*(p*(p-1) for p in P))
d=Counter()
for k in range(L):
    d[tuple(p for p in P if k*pow(2,k,p)%p==1)]+=1
assert len(d)==32
for S in d:
    expected=Fraction(L)
    for p in P:expected*=Fraction(1 if p in S else p-1,p)
    assert d[S]==expected
print('period',L,'survive',d[()])
for z in [13,40]:
    T=[]
    for d in range(1,z+1,2):
        ps=[p for p in range(3,d+1,2) if d%p==0 and all(p%j for j in range(2,p))]
        if any(d%(p*p)==0 for p in ps):continue
        phi=1
        for p in ps:phi*=p-1
        T.append((ps,phi))
    from math import prod
    G=sum(Fraction(1,f) for s,f in T)
    def score(bad):
        return sum(Fraction(prod(1-p for p in s if p in bad),f) for s,f in T)/G
    U=sorted(set().union(*(set(s) for s,f in T)))
    second=0
    for bits in product(range(2),repeat=len(U)):
        bad={p for p,v in zip(U,bits) if v}
        second+=score(bad)**2*prod(Fraction(1 if p in bad else p-1,p) for p in U)
    assert second==1/G and score(set())==1
    print('z',z,'square mean',second)
