"""Exact collision search. Large first-layer products are queried by inversion."""
import sys
from collections import Counter

def row(w):
    x,y=w,(w-1)**2
    while True:
        yield (2*x-1)*(2*y-1),x,y
        x,y=y,(w-2)*y+2-x

def first(w):
    return (2*w-1)*(2*(w-1)**2-1)

def floor_index(n):
    lo=0
    hi=1 << ((n.bit_length()+2)//3+1)
    assert first(hi)>n
    while hi-lo>1:
        t=(lo+hi)//2
        if first(t)<=n:lo=t
        else:hi=t
    return lo

def test(N):
    smaller=set()
    counts=Counter()
    for w in range(3,floor_index(N)+1):
        for i,(n,x,y) in enumerate(row(w),3):
            if n>N:break
            if i==3:
                assert n==first(w)
                if w==3:break
                continue
            assert x<y and (x+y-1)**2==w*x*y
            a,b=2*x-1,2*y-1
            assert ((a+b)**2+(n+1)**2)%(2*(a+1)*(b+1))==0
            assert (a+b)%w==0
            m=(a+b)//w-1
            assert n+1==w*m*(m+1) and m>=2*w-3 and m%2
            assert n not in smaller and first(floor_index(n))!=n
            smaller.add(n)
            counts[i]+=1
        if i==4 and n>N:break
    counts[3]=floor_index(N)-2
    print(708,'N',N,'first layer',counts[3],'others',len(smaller),'max layer',max(counts))
    return counts

B=10000
direct=[]
for a in range(3,101,2):
    for b in range(a,B//a+1,2):
        n=a*b
        if ((a+b)**2+(n+1)**2)%(2*(a+1)*(b+1))==0:
            w=(a+b)**2//((a+1)*(b+1))
            direct.append((n,w,a,b))
assert len(direct)==len(set(n for n,_,_,_ in direct))==sum(test(B).values())
for n,w,a,b in direct:
    m=(a+b)//w-1
    assert n+1==w*m*(m+1)
for p in (3,5,7,11):
    for w in range(3,(p+3)//2+1):
        assert all(m==p for m in range(3,30,2) for z in range(3,(m+3)//2+1)
                   if z*m*(m+1)==w*p*(p+1))
test(10**26 if "--long" in sys.argv else 10**20)
