from random import Random
from itertools import accumulate
from collections import Counter
def trial(m,seed):
    r=Random(seed)
    big=[i for i in range(m//2+1,m+1) for _ in range(i-1)]
    r.shuffle(big);big.remove(m);big.insert(0,m)
    slots=sorted(range(len(big)-1),key=lambda j:-min(big[j],big[j+1]))
    small=[i for i in range(2,m//2+1) for _ in range(i-1)]
    inserts={}
    for i in small[1:]:
        if not slots or min(big[slots[0]],big[slots[0]+1])+i<=m+1:return False
        j=r.randrange(sum(min(big[k],big[k+1])+i>m+1 for k in slots))
        inserts[slots.pop(j)]=[i]
    a=list(accumulate(([2] if small else [])+[x for j,y in enumerate(big) for x in [y]+inserts.get(j,[])]+[m+1]*m,initial=0))
    c=Counter()
    for j,x in enumerate(a):
        for y in a[:j][::-1]:
            if x-y>=len(a): break
            c[x-y]+=1
            if c[x-y]>=x-y:return False
    assert len(a)==1+m*(m+1)//2 and a[0]==0
    assert sorted(y-x for x,y in zip(a,a[1:]))==[i for i in range(2,m+2) for _ in range(i-1)]
    return True
seeds=[0,0,0,0,0,1,0,0,1,0,0,0,0,0,0,2,0,0,0,8,2,0,1,3,0,3,0,0,1,0,0,9,0,4,2,2,5,12,0,0,3,9,4,14,3,6,1,12,0,0,3,22,7,24]
for m,s in enumerate(seeds,2):
    assert trial(m,s),m
print('778: all prefixes covered from 1 through',1+m*(m+1)//2)
