"""Test all cyclic transition orders for a proposed directed rectangle."""
from itertools import permutations, product, combinations
assert __debug__

def extended(q):
    # Contract each outside join to its color. Retained arcs form edges.
    edges=[(e[1],f[0]) for e,f in zip(q,q[1:]+q[:1])]
    reached={q[0][0]}
    for _ in range(4):
        for u,v in edges:
            if u in reached or v in reached:
                reached.update((u,v))
    return len(reached)==4

for m,n in [(2,2),(2,3),(3,3)]:
    cells=list(product(range(m),range(m,m+n)))
    rects=[set(product(a,b)) for a in combinations(range(m),2)
           for b in combinations(range(m,m+n),2)]
    total=survive=0
    for p in permutations(cells[1:]):
        w=(cells[0],)+p
        total+=1
        if not any(extended(tuple(x for x in w if x in R)) for R in rects):
            survive+=1
    print(734,m,n,total,survive)
    assert survive=={(2,2):2,(2,3):6,(3,3):0}[m,n]
