from itertools import combinations
# All inter-block forbidden matrices for 2 blocks of size 4, row degrees <=2.
from itertools import product
rows=[x for x in range(16) if x.bit_count()<=2]
count=0
for A in product(rows,repeat=4):
    if any(sum(r>>i&1 for r in A)>2 for i in range(4)):continue
    for s in range(1,5):
        for I in combinations(A,s):
            mask=0
            for r in I:mask |= 15^r
            assert mask.bit_count()>=s
    count+=1
print(763,count)
