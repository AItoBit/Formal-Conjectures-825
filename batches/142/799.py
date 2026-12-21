from itertools import product
from sympy import Poly, symbols, expand, cancel, Rational
x,y=symbols('x y')
F=y*(y*y-4)*(y*y-1)*(y*y-2)+1
assert F.subs(y,0)>0>F.subs(y,Rational(1,2))
assert Poly(F,y,modulus=3).is_irreducible
f=cancel(x**7*F.subs(y,x+1/x))
assert expand(f)==x**14-x**8+x**7-x**6+1
w=[17,11,16,8,8,16,11]
for i in range(7):
    assert sum(f.coeff(x,j)*w[(i+j)%7] for j in range(15))%29==0
    for v in range(29):
        for d in [w[i],-w[i]]:assert v//8!=((v+d)%29)//8
# All solutions to w[i+1]=3*w[i]-w[i-1] modulo 29
best=0
for a,b in product(range(29),repeat=2):
    vals=[a,b]
    for j in range(7):vals.append((3*vals[-1]-vals[-2])%29)
    assert vals[-2:]==[a,b]
    best=max(best,min(min(vals),29-max(vals)))
print('799 best separation for period 7 modulo 29',best,'/29')

# Distinct irreducible examples retaining all five exceptional trace values.
for k in range(101):
    G=F-87*k*y*(y*y-1)*(y*y-4)
    assert Poly(G,y,modulus=3)==Poly(F,y,modulus=3)
    assert all(G.subs(y,j)==1 for j in range(-2,3))
    assert G.subs(y,Rational(1,2))<0
    g=Poly(cancel(x**7*G.subs(y,x+1/x)),x)
    assert g.degree()==14 and g.LC()==1
    assert all((g.nth(i)-f.coeff(x,i))%29==0 for i in range(15))
print('799 parameter family checks k=0..100')
for k in range(1,101):
    u=174*k
    D=2*u*u-1
    t=-2*u
    assert (t*t-2)%D==0 and (1+u*t)%D==0
    a=(D-1)//2
    b=(D+2*u+1)//2
    v=[a,a,b,-b,-a,-a,-b,b]
    assert all(3*min(z%D,(-z)%D)>D for z in v)
    assert all((v[(i+1)%8]+v[i-1]-t*v[i])%D==0 for i in range(8))
    # G_k(y) = y^7 - (7+87k)y^5 + (14+435k)y^3 - (8+348k)y + 1
    from math import comb
    for i in range(8):
        s=v[(i+7)%8]
        for j,c in [(7,1),(5,-7-87*k),(3,14+435*k),(1,-8-348*k)]:
            s+=c*sum(comb(j,r)*v[(i+7+j-2*r)%8] for r in range(j+1))
        assert s%D==0
print('799 strict third separation k=1..100')
# k=0. Exact obstruction only for circular characters of bounded period.
from sympy import Matrix, zeros, ilcm
def possible(m,d):
    A=zeros(m,m)
    for i in range(m):
        for j,c in [(0,1),(7,1),(-7,1),(1,-1),(-1,-1)]:
            k,r=divmod(i+j,m)
            A[i,r]+=c*(d**(k%2))
    B=A.inv()
    D=int(ilcm(1,*(v.q for v in B)))
    cols=[[int(3*D*B[i,j]) for i in range(m)] for j in range(m)]
    rem=[[D+sum(abs(c[i]) for c in cols[j+1:]) for i in range(m)] for j in range(m)]
    def exists(j,partial):
        if j==m:return True
        for sign in ((1,-1) if j else (1,)):
            new=[]
            for x,b,cap in zip(partial,cols[j],rem[j]):
                y=x+sign*b
                if abs(y)>cap:break
                new.append(y)
            else:
                if exists(j+1,new):return True
        return False
    return exists(0,[0]*m)
for m in range(1,25):
    for d in (1,-1):assert not possible(m,d),(m,d)
print('799 k=0 no third separation for periods or antiperiods 1..24')
