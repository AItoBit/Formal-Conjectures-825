from itertools import combinations
def check(n,edges):
    adj=[set() for _ in range(n)]
    for x,y in edges:adj[x].add(y);adj[y].add(x)
    d=max(map(len,adj))
    graph={e:set() for e in edges}
    for x,y in edges:
        c=adj[x]&adj[y]
        for u,v in edges:
            if (x,y)==(u,v):continue
            if {x,y}&{u,v} or (u in c and v in adj[x]|adj[y]) or (v in c and u in adj[x]|adj[y]):
                graph[x,y].add((u,v))
        assert len(graph[x,y])<=2*d-2+len(c)*(d-2)
    if d>2 and any(2*len(adj[x]&adj[y])>d-1 for x,y in edges):return 0
    used={}
    for e in edges:
        bad={used[t] for t in graph[e] if t in used}
        used[e]=next(j for j in range(d*(d+1)//2) if j not in bad)
    return 1
es=list(combinations(range(6),2))
print('780: eligible graphs among 32768',sum(check(6,list(t)) for l in range(16) for t in combinations(es,l)))
