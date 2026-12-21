from itertools import permutations,combinations
from functools import cache
for k,n in [(3,i) for i in range(3,8)]+[(4,5)]:
    P=list(permutations(range(k)))
    M={p:0 for p in P}
    for i,w in enumerate(permutations(range(n))):
        for u in combinations(w,k):
            s=sorted(u)
            M[tuple(s.index(x) for x in u)] |= 1<<i
    X=(1<<(i+1))-1
    @cache
    def reply(x):
        for p,m in M.items():
            if x&m:
                y=x&~m
                r=M[p[::-1]]
                if not y&r or not reply(y&~r):return False
        return True
    @cache
    def losing(x):
        return all(not losing(x&~m) for m in M.values() if x&m)
    a=reply(X)
    b=losing(X)
    print(770,k,n,a,b,losing.cache_info().currsize)
    assert not a or b
    if k==4:assert not a and b
