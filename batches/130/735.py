"""Reproduce the 62-vertex counterexample of Du and Zhan, arXiv:2612.21926, Theorem 1."""
from collections import Counter
assert __debug__
links=[(2,19,36),(4,6),(9,11),(13,15),(18,20),(22,24),(27,29),(31,33),(10,28)]
links+=[(1,i) for i in [3,5,7,8,21,23,25,26]]
links+=[(i,37) for i in [12,14,16,17,30,32,34,35]]

def graph(links,n):
    V=range(1,n+len(links)+1)
    g={v:set() for v in V}
    def join(u,v):
        assert u!=v and v not in g[u]
        g[u].add(v)
        g[v].add(u)
    for i in range(1,n):
        join(i,i+1)
    for t,nb in enumerate(links,n+1):
        for v in nb:
            join(t,v)
    return g

def connected(g,excluded):
    vertices=set(g)-excluded
    seen={min(vertices)}
    todo=list(seen)
    while todo:
        for v in g[todo.pop()]-excluded-seen:
            seen.add(v)
            todo.append(v)
    return seen==vertices

def histogram(g,x,y):
    # Every simple x-y path is generated exactly once, with its edge count.
    totals=Counter()
    def visit(u,used):
        if u==y:
            totals[len(used)-1]+=1
            return
        for v in g[u]-used:
            visit(v,used|{v})
    visit(x,{x})
    return totals

if __name__=="__main__":
    g=graph(links,37)
    assert len(g)==62 and sum(map(len,g.values()))==174
    assert connected(g,set()) and all(connected(g,{v}) for v in g)
    S=set(range(1,38))
    assert all(g[v]&S==({v-1,v+1}&S) and g[v]-S for v in S)
    counts=histogram(g,1,37)
    assert max(counts)==36
    assert sum(counts.values())==16554 and counts[36]==1072
    print(735,len(g),sum(counts.values()),max(counts),counts[36])
