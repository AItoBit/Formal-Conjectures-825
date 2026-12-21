"""Exact homogeneous chirotope calculation for Folkerts's fifteen rays."""
from itertools import combinations
def rays(a,b):
    # A pair represents x+y*t with t*t=1-t. a,b integers here for t = a/b, or (None,1) for the real root.
    if a is None:
        return [[(u,v) for u,v in row] for row in entries]
    return [[(b*u+a*v,0) for u,v in row] for row in entries]
zero=(0,0)
def row(*args):
    return [v if isinstance(v,tuple) else (v,0) for v in args]
T=(0,1)
entries=[
    row(1,1,1,0,0),row(1,(1,1),1,0,0),row(0,1,1,1,1),row(T,1,1,0,0),
    row(T,(1,1),1,0,T),row(1,1,0,T,0),row(0,0,0,(3,1),1),row(0,0,0,1,1),
    row(1,0,0,1,1),row(3,0,0,(16,12),1),row(3,0,0,(20,12),2),
    row(0,15,0,0,(26,2)),row(0,15,0,0,(28,1)),row(0,0,3,(6,1),0),row(0,0,3,(6,2),0)]
def mul(x,y):
    a,b=x;c,d=y
    return a*c+b*d,a*d+b*c-b*d
def sign(x):
    a,b=x
    p=2*a-b
    if b<0:return -sign((-a,-b))
    if p<0:return 1 if 5*b*b>p*p else -1
    return int(bool(p or b))
def minors(M):
    from functools import lru_cache
    @lru_cache(None)
    def det(I):
        if not I:return (1,0)
        a=b=0
        for j,i in enumerate(I):
            c=M[i][len(I)-1]
            if c==zero:continue
            u,v=mul(c,det(I[:j]+I[j+1:]))
            if (j+len(I)-1)%2:a-=u;b-=v
            else:a+=u;b+=v
        return a,b
    return {I:sign(det(I)) for I in combinations(range(len(M)),5)}
def facets(D,J):
    F=set()
    for I in combinations(J,4):
        S=set()
        L=set(I)
        for j in J:
            if j in I:continue
            s=D[tuple(sorted((*I,j)))]*(-1)**sum(i>j for i in I)
            if s:S.add(s)
            else:L.add(j)
            if len(S)>1:break
        if len(S)==1:F.add(frozenset(L))
    return sorted(F,key=lambda X:tuple(sorted(X)))
labels='ABCDEFUVXYZIJKL'
def string(F):
    return [''.join(labels[i] for i in sorted(f)) for f in F]
from fractions import Fraction
from math import lcm
from functools import lru_cache
Q=rays(610,987)
D=minors(rays(None,1))
R=minors(Q)
@lru_cache(None)
def normal(I,rows):
    import itertools
    v=[0]*5
    for p in itertools.permutations(range(5)):
        s=(-1)**sum(a>b for k,a in enumerate(p) for b in p[k+1:])
        for i,j in enumerate(p[:4]):s*=rows[i][j][0]
        v[p[-1]]+=s
    return tuple(v)
def repair(j,F,Q,defer=()):
    # Solve all linear 5-minor constraints on row j, keeping original free coordinates.
    A={}
    for f in F:
        if j not in f:continue
        for I in combinations(sorted(f-{j}),4):
            if set(I)&set(defer): continue
            w=list(map(Fraction,normal(I,tuple(tuple(Q[i]) for i in I))))
            for p,r in A.items():
                w=[x-w[p]*y for x,y in zip(w,r)]
            if any(w):
                p=max(range(5),key=lambda p:abs(w[p]))
                A[p]=[x/w[p] for x in w]
    x=[Fraction(a) for a,b in Q[j]]
    for p,r in reversed(A.items()):
        x[p]=0
        x[p]=-sum(a*b for a,b in zip(x,r))
    if sum(x)<=0:return None
    d=lcm(*(a.denominator for a in x))
    return [(int(a*d),0) for a in x]
for k in range(15):
    J=[i for i in range(15) if i!=k]
    F=facets(D,J)
    assert all(set.intersection(*(set(f) for f in F if i in f))=={i} for i in J)
    assert F!=facets(R,J)
    bad=[set(I) for f in F for I in combinations(sorted(f),5) if R[I]]
    from itertools import permutations
    def search():
        for r in range(1,4):
            for P in permutations(J,r):
                if not all(set(P)&I for I in bad):continue
                M=Q[:]
                for h,j in enumerate(P):
                    x=repair(j,F,M,P[h+1:])
                    if x is None:break
                    M[j]=x
                else:
                    if facets(minors(M),J)==F:
                        print('omit',labels[k],'replace',{labels[j]:[a for a,b in M[j]] for j in P},'facets',len(F),flush=True)
                        return
        assert labels[k] in "VX"
        print("single-row method exhausted",labels[k],flush=True)
    search()

# Simultaneous deformation of the remaining two deletions.
for k in (7,8):
    J=[i for i in range(15) if i!=k]
    F=facets(D,J)
    t=Fraction(610,987)
    x=8-k
    beta=(1-t)/(1+x)
    c=(1-beta-t*t)/(t-beta)
    b=c+t
    r=b*(1-t)/c
    u=3+t
    f=((1-r)*u-1)/t
    z=(16+12*t)*(3*b+2*c)/(3*b+c)
    M=Q[:]
    for j,w in {1:[1,b,1,0,0],2:[0,c,1,1,1],3:[t,t*b,1,0,0],
                4:[t,b,1,0,r],5:[1,1,0,f,0],10:[3,0,0,z,2]}.items():
        den=lcm(*(a.denominator for a in w))
        M[j]=[(int(a*den),0) for a in w]
    assert all(sum(a for a,_ in M[j])>0 for j in J)
    assert facets(minors(M),J)==F
    print("simultaneous repair",labels[k],len(F),{labels[j]:[a for a,_ in M[j]] for j in (1,2,3,4,5,10)})
