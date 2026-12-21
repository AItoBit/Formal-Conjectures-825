"""Find or exclude a zero-cycle-free Z/3 weighting of graph subdivisions."""
from itertools import combinations, product

def test(n, edges):
    edges = [tuple(sorted(e)) for e in edges]
    adj = [[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):
        adj[u].append((v,i))
        adj[v].append((u,i))
    constraints=[[] for _ in edges]
    def walk(v,path,used):
        for w,e in adj[v]:
            if w==path[0]:
                if len(path)>2 and path[1]<v:
                    c=sorted(used+[e])
                    constraints[c[-1]].append(c[:-1])
            elif w>path[0] and w not in path:
                walk(w,path+[w],used+[e])
    for s in range(n):
        walk(s,[s],[])
    for l in constraints:l.sort(key=len)
    count=[0]*(len(edges)+1)
    def dfs(x):
        j=len(x)
        count[j]+=1
        if j==len(edges):
            return x
        for a in range(3):
            if all((sum(x[i] for i in c)+a)%3 for c in constraints[j]):
                y=dfs(x+[a])
                if y is not None:return y
    witness=dfs([])
    print(743,n,len(edges),sum(map(len,constraints)),sum(count),witness)
    return witness

if __name__=="__main__":
    assert test(5,combinations(range(5),2)) is None
    assert test(6,product(range(3),range(3,6))) is not None
    assert test(6,[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]) is None
    assert test(8,product(range(4),range(4,8))) is None
    for blocks in [(7,),(3,4),(6,1),(5,2),(3,3,1)]:
        excluded=set()
        s=0
        for b in blocks:
            if b>1:
                excluded.update(tuple(sorted((s+i,s+(i+1)%b))) for i in range(b))
            s+=b
        assert test(7,[e for e in combinations(range(7),2) if e not in excluded]) is None
