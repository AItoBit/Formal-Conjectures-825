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
def profile(a,b):
    D=minors(rays(a,b))
    J=frozenset(range(15))
    assert any(D.values())
    F=facets(D,sorted(J))
    C={J}
    for f in F:C|={X&f for X in C}
    assert all(frozenset([j]) in C for j in J)
    ranks={}
    for X in sorted(C,key=len):
        ranks[X]=max([r+1 for Y,r in ranks.items() if Y<X],default=0)
    assert ranks[J]==5 and len(F)==sum(r==4 for r in ranks.values())
    print('f-vector', [list(ranks.values()).count(r) for r in range(1,5)])
    return F
if __name__=='__main__':
    F=profile(None,1)
    G=profile(21,34)
    print('lost facets',string([f for f in F if f not in G]))
    print('simple vertices',string([{j for j in range(15) if sum(j in f for f in F)==4}]))
