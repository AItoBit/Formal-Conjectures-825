"""A necessary local test on rotations of a longest path."""
from itertools import combinations
def check(n):
    fans=[s for s in combinations(range(1,n),5) if s[0]==1
          and all((b-a+2)%5 for a,b in combinations(s,2))]
    def forbidden(g,u,v):
        # A new edge closes a simple path of length four or nine.
        def walk(a,seen):
            if a==v:return len(seen) in (5,10,15)
            return len(seen)<15 and any(walk(b,seen|{b}) for b in g[a]-seen)
        return walk(u,{u})
    count=[0]*4
    def extend(g,path,depth):
        count[depth]+=1
        if depth==3:return True
        u=path[0]
        for s in fans:
            h=[t.copy() for t in g]
            for i in s:
                v=path[i]
                if v in h[u]:continue
                if forbidden(h,u,v):break
                h[u].add(v)
                h[v].add(u)
            else:
                if all(extend(h,path[i-1::-1]+path[i:],depth+1)
                       for i in s[::-1] if i>1):return True
        return False
    ok=extend([{i-1,i+1}&set(range(n)) for i in range(n)],list(range(n)),0)
    print(n,len(fans),count,ok,flush=True)
    return ok
for n in range(6,21):
    assert not check(n)
