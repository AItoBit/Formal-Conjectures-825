"""Binary aperiodic companion exclusion. Python 3, no dependencies."""
from math import gcd
from collections import Counter
if not __debug__:
    raise RuntimeError("Enable assertions")

# Germanov (Hexagon 2612.04083v1, section 4). The high bit represents
# the first sign. Negative signs are encoded by ones. Only row A is needed.
data = [
    (106,23,0x193dae84240d1373e2155e670d7),
    (130,57,0x205e1739df12eee6c2574e99453142d64),
    (130,47,0x2aa4175c74d40c4260f5246169ffe85c6),
]

def decode(n,x):
    return [1-2*int(c) for c in format(x,f"0{n}b")]

def corr(a,k):
    return sum(x*y for x,y in zip(a,a[k:]))

def cyclic(a,k):
    return corr(a,k)+corr(a,len(a)-k)

def first_empty(a):
    # q stores minus signs of B in little-endian order, B[0] = +1.
    n=len(a)
    assert n%2==0 and n>=2
    q=[int(a[0]*a[-1]==1)<<(n-1)]
    for j in range(1,n//2):
        k=n-1-j
        target=-corr(a,k)
        new=[]
        for y in q:
            # Previously assigned products B[i] B[k+i], 1 <= i < j.
            neg=((y>>1)^(y>>(k+1)))&((1<<(j-1))-1)
            need=target-(j-1-2*neg.bit_count())
            last=1-2*(y>>(n-1))
            for left in (1,-1):
                right=need-last*left
                if abs(right)==1:
                    new.append(y | ((left<0)<<j) | ((right<0)<<k))
        q=new
        if not q:
            return j+1
    for k in range(n//2-1,0,-1):
        need=(n-k+corr(a,k))//2
        q=[y for y in q if (((y^(y>>k))&((1<<(n-k))-1)).bit_count()==need)]
        if not q:return n-k
    return None

# Cross-check failure depth by enumerating every possible second word.
for n in (2,4,6,8):
    for x in range(1<<n):
        a=decode(n,x)
        q=[decode(n,y) for y in range(1<<(n-1))]
        stop=None
        for d in range(1,n):
            q=[b for b in q if corr(a,n-d)+corr(b,n-d)==0]
            if not q:
                stop=d
                break
        assert first_empty(a)==stop
print(709,"340 short words compared with exhaustive companion search")

for (n,r,x),bound in zip(data,(61,73,72)):
    a=decode(n,x)
    b=[(-1)**i*a[r*i%n] for i in range(n)]
    assert gcd(r,n)==1 and len(a)==n
    assert all(cyclic(a,k)+cyclic(b,k)==0 for k in range(1,n))
    assert any(corr(a,k)+corr(b,k)!=0 for k in range(1,n))
    failures=Counter()
    for u in range(n):
        if gcd(u,n)!=1:
            continue
        for t in range(n):
            word=[a[(u*i+t)%n] for i in range(n)]
            d=first_empty(word)
            assert d is not None
            failures[d]+=1

    assert max(failures)==bound
    print(709,n,r,sum(failures.values()),"cuts. First empty depths",sorted(failures.items()))
