"""Integer Gibbs weights for Friedland v1, p=2, q=3. Enumerate via diagonal words."""
from itertools import product
from fractions import Fraction
def ok(x,y,k):
    return y//k==x%(6//k)
for a in range(6):
    assert (ok(a,0,2) and ok(a,0,3))==(a==0)
def middle(x,z,k):
    y,=[a for a in range(6) if ok(x,a,k) and ok(a,z,6//k)]
    return y
M={(x,z,k):middle(x,z,k) for k in (2,3) for x,z in product(range(6),repeat=2)}
def square(diag):
    n=len(diag)
    a=[[None]*n for _ in range(n)]
    for i,x in enumerate(diag): a[i][i]=x
    for d in range(1,n):
        for i in range(n-d):
            j=i+d
            a[j][i]=M[a[j-1][i],a[j][i+1],2]
            a[i][j]=M[a[i][j-1],a[i+1][j],3]
    assert all(ok(a[i][j],a[i+1][j],2) and ok(a[j][i],a[j][i+1],3)
               for i in range(n-1) for j in range(n))
    return a
for n in (1,3,5):
    totals=[0]*6
    for d in product(range(6),repeat=n):
        defects=sum(bool(x) for row in square(d) for x in row)
        centre=d[n//2]
        if centre: assert defects>=1+n//2
        totals[centre]+=2**(n*n-defects)
    p=Fraction(totals[0],sum(totals))
    assert (p==Fraction(2,7))==(n==1)
    print(727,n,p)
for i in range(6):
    a=square([0,i,0])
    print("centre",i,"noncentral defects",sum(bool(x) for r in a for x in r)-bool(i))
