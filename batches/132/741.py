"""Unique representations for coefficients 1,2. Check higher arities too."""
from itertools import product
from collections import Counter
for h,r in [(2,9),(3,6),(4,4),(5,3)]:
    A=[sum(t<<(h*j) for j,t in enumerate(bits)) for bits in product(range(2),repeat=r)]
    counts=Counter(sum(x<<j for j,x in enumerate(v)) for v in product(A,repeat=h))
    assert min(counts)==0 and max(counts)==2**(h*r)-1
    assert len(counts)==2**(h*r) and set(counts.values())=={1}
    print(741,h,r,len(A),len(counts))
# Instead e ≤ 2 + (1/2) sum_{j≥0} (1/3)^j = 11/4.
assert 11**2 < 8*4**2
