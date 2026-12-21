"""Upper simplex on digit products, plus independent suffix counts."""
from math import prod
from collections import Counter
def depth(s):
    k=0
    while len(s)>1:
        if '0' in s:return k+1
        s=str(prod(map(int,s)))
        k+=1
    return k
def check(D):
    counts=Counter()
    witness=None
    for c in range(D+1):
        m=7**c
        for b in range(2*(D-c)+1):
            for p,k in [(2,3*(2*(D-c)-b)//2),(5,(2*(D-c)-b)//2)]:
                x=m
                for a in range(k+1):
                    if p!=5 or a:
                        s=str(x)
                        z=depth(s)
                        counts[z]+=1
                        if z==10 and witness is None:witness=x
                        assert z<=10
                    x*=p
            m*=3
    assert witness and depth(str(witness))==10
    print(721,D,sum(counts.values()),sorted(counts.items()),witness)
for h in range(1,8):
    n=sum(not set(str(x).zfill(h))&set('05') for x in range(0,10**h,2**h))
    m=sum(set(str(x).zfill(h))<=set('13579') for x in range(0,10**h,5**h))
    assert n==4**h and m==1
    print('suffixes',h,n,m)
check(160)
