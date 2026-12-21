from itertools import product
from sympy import Poly, symbols, expand, cancel
x,y=symbols('x y')
F=2*y*(y*y-4)*(y*y-2)+1
assert F.subs(y,-1)<0<F.subs(y,0)
assert Poly(F,y,modulus=3).is_irreducible
f=cancel(x**5*F.subs(y,x+1/x))
assert expand(f)==2*x**10-2*x**8+x**5-2*x**2+2
w=[209,164,164,209,221,269,180,228]
w+=[449-i for i in w]
for i in range(16):
    assert sum(f.coeff(x,j)*w[(i+j)%16] for j in range(11))%449==0
    for v in range(449):
        for d in [w[i],-w[i]]:assert v//150!=((v+d)%449)//150
print('798 period 16, all',16*449*2,'signed transitions')
# Enumerate the restricted family of anti-periodic characters mod 449.
from sympy import gcd
assert gcd(Poly(x**8+1,x,modulus=449),Poly(f,x,modulus=449))==Poly(x**2-120*x+1,x,modulus=449)
best=0
for a in range(449):
    for b in range(449):
        t=[a,b]
        for j in range(6):t.append((120*t[-1]-t[-2])%449)
        sep=min(min(t),449-max(t))
        if sep>best:best=sep; witness=t
print('798 optimal restricted separation numerator',best,witness)
assert best==165 and witness[:2]==[165,224]
