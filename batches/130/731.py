"""Exact loop enumeration for one odd k. Also check the common-product construction."""
from collections import Counter, defaultdict
from itertools import product, combinations

k = 228095
M = 4*k
lp = [0]*(M+1)
for p in range(2,M+1):
    if not lp[p]:
        for j in range(p,M+1,p):
            lp[j]=p
done=set()
cycles=set()
for start in range(2,M+1):
    x=start
    path={}
    while x<=M and x not in path and x not in done:
        path[x]=len(path)
        x=x+k if lp[x]==x else lp[x]
    if x in path:
        loop=frozenset(list(path)[path[x]:])
        assert min(loop)<=2*k and lp[min(loop)]==min(loop)
        cycles.add(loop)
    done.update(path)
assert len(cycles)==54
print(731,k,len(cycles),sorted(Counter(map(len,cycles)).items()))
print('least vertices',sorted(map(min,cycles)))

s=30
D=[3**a*5**b*7**c*11**e for a,b,c,e in product(range(4),repeat=4)]
D=[d for d in D if 1<d and s*d+1<=M and lp[s*d+1]==s*d+1]
pairs=defaultdict(list)
for d,e in combinations(D,2):
    pairs[d*e].append((d,e))
H=max(pairs,key=lambda h:len(pairs[h]))
K=s*s*H-1
used=set()
for d,e in pairs[H]:
    p,q=s*d+1,s*e+1
    assert p+K==s*d*q and q+K==s*e*p
    assert lp[s*d]<q and lp[s*e]<p
    assert p>1 and q>1 and p!=q and not used.intersection((p,q))
    used.update((p,q))
assert len(used)>=6
print('common scale',s,'k',K,'pairs',pairs[H])
