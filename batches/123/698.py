"""Finite case split for integer curling seeds using equality patterns."""
from collections import Counter

def curl(w):
    n=len(w)
    best=1
    for d in range(1,n//2+1):
        block=w[-d:]
        e=1
        while (e+1)*d<=n and w[-(e+1)*d:-e*d]==block:
            e+=1
        best=max(best,e)
    return best

def explore(w,known,free,steps):
    assert steps<300
    k=curl(w)
    if k==1:
        counts[steps]+=1
    elif k in known:
        explore(w+(known[k],),known,free,steps+1)
    else:
        counts[steps+1]+=1  # k not in seed, next curl one
        for c in free:
            explore(w+(c,),{**known,k:c},free-{c},steps+1)

def partitions(w,n,target,forced):
    if len(w)==target:
        yield w,n
        return
    if len(w) in forced:
        yield from partitions(w+(forced[len(w)],),n,target,forced)
    else:
        for i in range(n+1):
            yield from partitions(w+(i,),max(n,i+1),target,forced)

for length in range(1,14):
    conditional=length>10
    counts=Counter()
    num=0
    if conditional:
        # Distinguish the classes of 2 and 3. Force their six-letter factor.
        for start in range(length-5):
            forced=dict(enumerate((0,1,0,0,0,1),start))
            for w,n in partitions((),2,length,forced):
                if any(w[i:i+6]==(0,1,0,0,0,1) for i in range(start)):continue
                num+=1
                explore(w,{2:0,3:1},set(range(2,n)),0)
    else:
        for w,n in partitions((),0,length,{}):
            num+=1
            explore(w,{},set(range(n)),0)
    print(698,length,'with factor' if conditional else 'all',num,sum(counts.values()),max(counts))
