from itertools import product
from functools import cache
from collections import deque
@cache
def fs(p,n):
    if n<2:return n
    if p==3:return 2**n-1
    return min(2*fs(p,t)+fs(p-1,n-t) for t in range(1,n))
for p in range(3,8):
    for n in range(1,7):
        start=(0,)*n
        dist={start:0}
        Q=deque([start])
        while Q:
            x=Q.popleft()
            if x==(1,)*n:break
            top=set()
            for i,a in enumerate(x):
                if a in top:continue
                top.add(a)
                for b in set(range(p))-top:
                    y=x[:i]+(b,)+x[i+1:]
                    if y not in dist:
                        dist[y]=dist[x]+1
                        Q.append(y)
        assert x==(1,)*n and dist[x]==fs(p,n)
    print(756,p,[fs(p,n) for n in range(7)])
