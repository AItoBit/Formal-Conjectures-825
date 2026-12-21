from itertools import combinations
def check(n,edges,k):
    N=[set() for _ in range(n)]
    for x,y in edges:N[x].add(y);N[y].add(x)
    assert all(len(s)==3 for s in N)
    c={}
    def rec():
        if len(c)==n:return tuple(c[i] for i in range(n))
        x=max((v for v in range(n) if v not in c),key=lambda v:(len(N[v]&c.keys()),-v))
        for t in range(min(k,len(set(c.values()))+1)):
            if any(c.get(v)==t for v in N[x]):continue
            c[x]=t
            if all(len({c[z] for z in N[v] if z in c})<=2 and
                   (not N[v]<=c.keys() or len({c[z] for z in N[v]})==2) for v in N[x]):
                sol=rec()
                if sol:return sol
            del c[x]
    return rec()
if __name__=='__main__':
    for m in range(3,11):
        e=[(i,(i+1)%(2*m)) for i in range(2*m)]+[(i,i+m) for i in range(m)]
        print(758,m,next((k for k in range(3,2*m+1) if check(2*m,e,k)),None))
