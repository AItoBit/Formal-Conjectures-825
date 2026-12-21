"""Cross-check deletion certificates independently via polynomial interpolation."""
import json
from pathlib import Path
from itertools import combinations
from math import prod
# Only read the ray data, not the search.
import ast
tree=ast.parse(Path(__file__).with_name('716.py').read_text())
rows=next(t.value for t in tree.body if isinstance(t,ast.Assign) and getattr(t.targets[0],'id',None)=='entries')
def pair(t):
    if isinstance(t,ast.Name):
        assert t.id=='T'
        return (0,1)
    v=ast.literal_eval(t)
    return v if isinstance(v,tuple) else (v,0)
data=[[pair(t) for t in a.args] for a in rows.elts]
L='ABCDEFUVXYZIJKL'
assert len(data)==15
def at(t):
    return {i:[u+t*v for u,v in row] for i,row in zip(L,data)}
def det(matrix):
    # Fraction-free elimination with row pivoting
    a=[r[:] for r in matrix]
    sign=last=1
    for j in range(4):
        if not a[j][j]:
            k=next((k for k in range(j+1,5) if a[k][j]),None)
            if k is None: return 0
            a[k],a[j]=a[j],a[k]
            sign=-sign
        for k in range(j+1,5):
            for i in range(j+1,5):
                x=a[k][i]*a[j][j]-a[k][j]*a[j][i]
                assert x%last==0
                a[k][i]=x//last
        last=a[j][j]
    return sign*a[4][4]
def order(x):
    return (x>0)-(x<0)
# The determinant has degree at most five. Lagrange basis evaluated
# at t=(sqrt(5)-1)/2 in the basis [1,t], scaled by 5!.
def weight(k):
    a,b=1,0
    for j in range(6):
        if j!=k:a,b=b-j*a,a-(j+1)*b
    d=prod(k-j for j in range(6) if j!=k)
    return 120//d*a,120//d*b
samples=[at(j) for j in range(6)]
weights=[weight(k) for k in range(6)]
def exact(I):
    ds=[det([A[i] for i in I]) for A in samples]
    a,b=[sum(x*y for x,y in zip(ds,w)) for w in zip(*weights)]
    c=2*a-b
    if c*b>=0:return order(c+b)
    return order(c)*order(c*c-5*b*b)
ref={I:exact(I) for I in combinations(L,5)}
def faces(V,signs):
    answer=set()
    for I in combinations(V,4):
        side=set()
        zeros=set(I)
        for j in V:
            if j in I:continue
            u=tuple(i for i in V if i in I or i==j)
            v=signs[u]*(-1)**u.index(j)
            if v:side.add(v)
            else:zeros.add(j)
        if len(side)==1:answer.add(frozenset(zeros))
    return answer
sol=json.loads(Path(__file__).with_name('716.json').read_text())
assert set(sol)==set(L)
for k in L:
    V=L.replace(k,'')
    A={i:[987*u+610*v for u,v in row] for i,row in zip(L,data)}
    A.update(sol[k])
    assert all(sum(A[i])>0 for i in V)
    signs={I:order(det([A[i] for i in I])) for I in combinations(V,5)}
    G=faces(V,signs)
    assert any(signs.values()) and G==faces(V,ref)
    assert all(set.intersection(*(set(f) for f in G if j in f))=={j} for j in V)
    print("716 verified",k,len(G))
