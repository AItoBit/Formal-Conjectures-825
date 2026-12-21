from basis import bases,sigma
from fractions import Fraction
for m in range(2,21,2):
    r,f=bases(m)
    worst=0
    for a in f:
        n=len(a)
        e=sum(x%2==0 for x in a)
        u=e*e+(n-e)**2
        v=2*e*(n-e)
        h=m//2
        assert m<=v<=2*(r//2)*h
        c=sigma(m,a)
        E=sum(x*x for x in c)
        assert sum(c[::2])==u and sum(c[1::2])==v
        assert E>=n*n+(Fraction((u-n)**2,h-1) if h>1 else 0)+Fraction(v*v,h)
        assert E<=(r+2)*u-2*r*h+(r-1)*n+(2*(r//2)+2)*v-4*(r//2)*h
        worst=max(worst,Fraction(abs(2*e-n),2*n))
    print('783',m,worst)
