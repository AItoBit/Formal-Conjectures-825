from itertools import product,combinations
from fractions import Fraction as Q
def orth(a,b):
    # Doubled coordinates, vanishing integral in a unit cube.
    return any(x!=y and (x-y)%2==0 for x,y in zip(a,b))
for n,R in [(1,5),(2,2),(4,1)]:
    K=range(-R,R+1)
    lam=[(2*k[0]+l%2,*(2*x for x in k[1:]),2*l)
         for k in product(K,repeat=n) for l in K]
    assert all(orth(a,b) for a,b in combinations(lam,2))
    left={a[:-1] for a in lam}
    edges=sum(not orth(a,b) for a,b in combinations(left,2))
    assert edges==len(K)**(n+1)
    assert all(a[0]%2==(a[-1]//2)%2 for a in lam)
    print(723,n,len(lam),len(left),edges)
total=0
for j in range(5,70):
    w=(2**j,(-1)**j*3,1)
    v=[Q(x,2*sum(u*u for u in w)) for x in w]
    assert sum(x*y for x,y in zip(w,v))==Q(1,2)
    assert sum(x*x for x in v)<=Q(1,4**(j+1))
    total+=Q(1,2**(j+1))
assert total<Q(1,32)
print(723,"65 half-turn identities, support radius < 1/32")
