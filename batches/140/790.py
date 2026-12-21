from itertools import product
from sympy import Poly, symbols, oo
x=symbols('x')
counts={}
for A,B,C in [(0,1,2),(-2,1,5)]:
    z=A,B,C
    for a,b,c in product([1,4,11],[1,-1,4,-4,11,-11],[1,-1,4,-4,11,-11]):
        q=a,b,c
        terms=[q[i]*(x-z[(i+1)%3])**2*(x-z[(i+2)%3])**2 for i in range(3)]
        ext=Poly(sum(terms),x)
        l=ext.count_roots(-oo,A)
        r=ext.count_roots(C,oo)
        u=Poly(2*terms[0]-sum(terms),x).count_roots(A,B)
        v=Poly(sum(terms)-2*terms[2],x).count_roots(B,C)
        assert l+r<=2 and u<=2 and v<=2 and l+r+u+v<=4
        if b<0<c and u and v: assert l+r==0
        key=(b>0,c>0)
        counts[key]=max(counts.get(key,0),l+r+u+v)
print('790 axis maxima in 216 signed tests',counts)
