"""Complex exterior-algebra multiplication. Verify all structure constants over Q."""
from fractions import Fraction as Q
from itertools import product

basis = [tuple(int(i==j) for j in range(4)) for i in range(4)]

def mul(u,v):
    a,x,y,z = u
    b,X,Y,Z = v
    return (a*b,a*X+b*x,a*Y+b*y,a*Z+b*z+x*Y-y*X)

def eight(u,v):
    a,x,y,z = u
    b,X,Y,Z = v
    c = a*b
    P = (a+x+y)*(b+X+Y)
    M = (a-x-y)*(b-X-Y)
    R = (a+x-y)*(b+X-Y)
    S = (a-x+y)*(b-X+Y)
    d = a*Z
    e = b*z
    f = y*X
    return (c,Q(P-M+R-S,4),Q(P-M-R+S,4),d+e+Q(P+M-R-S,4)-2*f)

for u,v in product(basis,repeat=2):
    assert mul(u,v)==eight(u,v)
    for w in basis:
        assert mul(mul(u,v),w)==mul(u,mul(v,w))
print(696,'eight products: 64 scalar coefficients, 64 associative triples')
# Finite sanity check of the independent-projections step.
for p in (2,3,5):
    pairs = 0
    for x,y,z,X,Y,Z in product(range(p),repeat=6):
        if (x*Y-y*X)%p == 0:
            continue
        u,v=(0,x,y,z),(0,X,Y,Z)
        q=mul(u,v)
        assert q[:3]==(0,0,0) and q[3]%p!=0
        # The determinant of the columns 1,u,v,uv is the squared area.
        assert (q[3]*(x*Y-y*X))%p!=0
        pairs+=1
    assert pairs==p**2*(p**2-1)*(p**2-p)
    print(696,'independent pairs',p,pairs)
