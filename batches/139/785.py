from functools import lru_cache
def optimum(edges):
    es=sorted(set(tuple(sorted(e)) for e in edges))
    adj={}
    for i,(u,v) in enumerate(es):
        adj.setdefault(u,[]).append((v,1<<i))
        adj.setdefault(v,[]).append((u,1<<i))
    cycles=set()
    def visit(s,u,path,mask):
        for v,b in adj[u]:
            if v==s and len(path)>=3:cycles.add(mask|b)
            if v>s and v not in path:visit(s,v,path|{v},mask|b)
    for s in adj:visit(s,s,{s},0)
    @lru_cache(None)
    def dp(mask):
        if not mask:return 0
        return min(c.bit_count()+dp(mask&~c) for c in cycles if c&(mask&-mask))
    return dp((1<<len(es))-1)
for k in range(1,5):
    edges=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(i+5,(i+k)%5+5) for i in range(5)] if k<3 else [(i,j) for i in range(k) for j in range(k,2*k)]
    z=optimum(edges)
    print('785',len(edges),z)
    assert 5*z<=7*len(edges)
    if k==2:assert z==21
assert optimum([])==0
