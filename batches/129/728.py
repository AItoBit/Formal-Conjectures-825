"""Finite rank check on the symmetric component, using scalar Krylov sequences."""
from itertools import combinations
from math import factorial
from random import Random

def canon(a):
    b=tuple(2-x if x!=1 else 1 for x in a)
    return min(a,a[::-1],b,b[::-1])

def test(p):
    n=2*p
    index={}
    for pair in combinations(range(n),2):
        for left in combinations([i for i in range(n) if i not in pair],p-1):
            a=tuple(1 if i in pair else 0 if i in left else 2 for i in range(n))
            index.setdefault(canon(a),len(index))
    rows=[]
    for a in index:
        rows.append([index[a]]+[index[canon(a[:j]+a[j:j+2][::-1]+a[j+2:])] for j in range(n-1)])
    N=len(rows)
    H=2*factorial(p-1)**2
    assert H%n!=0 and all(len(r)==n for r in rows)
    # A full rank scalar Hankel matrix for (AD)^(k+1) implies A is invertible.
    m=1000003
    assert all(m%d for d in range(2,1001))
    rng=Random(p)
    u,d,x=[[rng.randrange(1,m) for i in range(N)] for j in range(3)]
    s=[]
    for k in range(2*N):
        y=[a*b%m for a,b in zip(d,x)]
        x=[sum(y[j] for j in r)%m for r in rows]
        s.append(sum(a*b for a,b in zip(u,x))%m)
    # Berlekamp-Massey recurrence length
    c,b=[1],[1]
    l,g,z=0,1,1
    for i,w in enumerate(s):
        delta=sum(a*t for a,t in zip(c,s[i::-1]))%m
        if not delta:
            g+=1
            continue
        old=c[:]
        coeff=delta*pow(z,-1,m)%m
        c+=[0]*max(0,g+len(b)-len(c))
        for j,t in enumerate(b):
            c[g+j]=(c[g+j]-coeff*t)%m
        if 2*l<=i:
            l=i+1-l
            b,z,g=old,delta,1
        else:g+=1
    # Direct certificate independent of how c was found.
    # c*S mod T^(2N) must equal a lower-degree polynomial relatively prime to c.
    def trim(a):
        while a and not a[-1]: a.pop()
        return a
    assert len(trim(c))==N+1 and c[0]==1
    t=[sum(x*y for x,y in zip(c,s[i::-1]))%m for i in range(2*N)]
    assert not any(t[N:])
    a,b=c[:],trim(t[:N])
    while b:
        inv=pow(b[-1],-1,m)
        while len(a)>=len(b):
            q=a[-1]*inv%m
            shift=len(a)-len(b)
            for i,v in enumerate(b):
                a[i+shift]=(a[i+shift]-q*v)%m
            trim(a)
        a,b=b,a
    assert len(a)==1
    print('728',p,N,l,"coprime certificate")

test(3)
test(5)
