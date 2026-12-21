"""Exact norm test and local differential ranks for the real diagonal problem."""
from itertools import product
from fractions import Fraction
from math import gcd

def det(M):
    a,b,c=M
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))

# X^3-3X+1. Columns are multiplication of 1, X, X^2.
def norm(x,y,z):
    return det([[x,-z,-y],[y,x+3*z,3*y-z],[z,y,x+3*z]])

# Products of the linear forms at roots
assert norm(0,1,0)==-1 and norm(-1,1,0)==1
for R in (2,4,8,16,32):
    seen=set()
    units=0
    for x,y,z in product(range(-R,R+1),repeat=3):
        if gcd(x,y,z)!=1:continue
        v=norm(x,y,z)
        assert v and v==x**3-y**3+z**3+6*x*x*z-3*x*y*y+3*x*y*z+9*x*z*z+3*y*z*z
        if abs(v)==1:units+=1
        if abs(v)<=20:seen.add(v)
    print(755,'primitive norm',R,len(seen),units)
# Rank of the off-diagonal derivatives at identity. For each omitted coordinate,
# use probes with one other coordinate doubled and remaining coordinates 1.
for n in range(3,10):
    off=[(i,j) for i in range(n) for j in range(n) if i!=j]
    pivots={}
    for i,j in off:
        u=[1]*n
        u[i],u[j]=0,2
        # product derivative is zero unless the omitted coordinate is i.
        row=[Fraction(2*u[b] if a==i else 0) for a,b in off]
        for k,r in pivots.items():
            row=[x-row[k]*y for x,y in zip(row,r)]
        h=next(l for l,x in enumerate(row) if x)
        pivots[h]=[x/row[h] for x in row]
    assert len(pivots)==n*(n-1)
    print(755,'rank',n,len(pivots))
