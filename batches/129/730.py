"""Dittert objective and exact support checks. Python 3, no dependencies."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, prod
assert __debug__
def phi(A):
    r=sum(sum(row) for row in A)
    n=len(A)
    assert r==n and min(map(min,A))>=0
    return (prod(map(sum,A))+prod(map(sum,zip(*A)))-
            sum(prod(A[i][j] for i,j in enumerate(p)) for p in permutations(range(n))))
def star(a,b,c,d):
    x=3-a-b-c-d
    A=[[x,a,b],[c,0,0],[d,0,0]]
    y=phi(A)
    assert y==(3-c-d)*c*d+(3-a-b)*a*b
    return y
values=[]
for k in range(1,17):
    q=Q(3,4)*(1-Q(1,2**k))
    values.append(star(q,q,q,q))
assert values==sorted(set(values)) and values[-1]<star(*[Q(3,4)]*4)==Q(27,16)
best=max(star(*(Q(x,4) for x in args)) for args in product(range(1,12),repeat=4)
         if sum(args)<12)
assert best<Q(27,16)
print(730,"exact-star grid maximum, closed limit",best,Q(27,16))
def check(n,X):
    assert sum(map(sum,X))==0
    P=Q(factorial(n),n**n)
    B=sum(x*x for row in X for x in row)
    S=sum(x*x for x in map(sum,X))+sum(x*x for x in map(sum,zip(*X)))
    expected=((n-1-n*P)*S+n*P*B)/(2*(n-1))
    # A(t)=(1+tX)/n, so the expected quadratic gap coefficient scales by n^-2.
    def gap(t):
        return 2-P-phi([[Q(1+t*x,n) for x in row] for row in X])
    assert gap(0)==0
    # Polynomial interpolation at i/(2*n) via scaled Lagrange basis.
    val=0
    for i in range(n+1):
        p=[Q(1)]
        for j in range(n+1):
            if i==j:continue
            p=[(x*2*n-y*j)/(i-j) for x,y in zip([Q(0)]+p,p+[Q(0)])]
        val+=p[2]*gap(Q(i,2*n))
    assert val==expected/(n*n) and (val>0)==(B>0)
    t=P/(12*2**n*n**3)
    assert gap(t)>=P*B*t*t/(4*n*n)
for n in range(2,7):
    for k in range(1,n*n):
        X=[[0]*n for _ in range(n)]
        X[0][0]=1
        X[k//n][k%n]=-1
        check(n,X)
    check(n,[[int(i==j)-int((i+1)%n==j) for j in range(n)] for i in range(n)])
    print(730,'quadratic expansion checks',n,n*n)
