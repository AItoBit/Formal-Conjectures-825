from basis import bases
from math import gcd
for m in range(2,21):
    r,f=bases(m)
    def gap(a):return max(y-x for x,y in zip(a,a[1:]+(m,)))
    g=max(map(gap,f))
    assert 2*g<=m+1
    a=next(a for a in f if gap(a)==g)
    assert all(gap(tuple(sorted(i*x%m for x in a)))<=g for i in range(1,m) if gcd(i,m)==1)
    print('782',m,g,a)
