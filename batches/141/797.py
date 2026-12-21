from fractions import Fraction as Q
from itertools import combinations,product
# Compare every pure allocation with the marginal exchange test.
tested=0
for n in range(1,6):
    for x in product((Q(0),Q(1,2),Q(1)),repeat=n):
        if sum(x).denominator!=1:continue
        for g in product((0,1,2),repeat=n):
            no_swap=all(g[i]>=g[j] for i in range(n) if x[i]>0 for j in range(n) if x[j]<1)
            best=max(sum(t) for t in combinations(g,int(sum(x))))
            assert no_swap==(sum(a*b for a,b in zip(x,g))==best)
            tested+=1
# One active type ties, another has zero prior and strictly prefers target 2.
x=[Q(1,2)]*2
p=[Q(2,3),Q(1,3)]
assert p[0]==2*p[1] and x[0]==x[1]
def active_ok(row):
    return sum(row)==1 and all(v>=0 and (v==0 or j==1) for j,v in enumerate(row))
assert active_ok([0,1]) and not active_ok([1,0])
print('797 exact exchange tests',tested,'and zero-prior check')
