from itertools import combinations
# Coordinates split into the 16 binary types of four labelled points.
# Check every 4D binary configuration up to coordinate permutation.
from itertools import combinations_with_replacement
count=0
for cols in combinations_with_replacement(range(16),4):
    x=[tuple(c>>i&1 for c in cols) for i in range(4)]
    if len(set(x))<4:continue
    D=lambda i,j:sum(a!=b for a,b in zip(x[i],x[j]))
    u,v=max(combinations(range(4),2),key=lambda p:D(*p))
    cost=sum(D(i,j)**2 for i in (u,v) for j in set(range(4))-{u,v})
    assert cost<=32
    count+=1
print(772,count)
