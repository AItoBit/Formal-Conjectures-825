from itertools import permutations,combinations
def compose(f,g):return tuple(f[k] for k in g)
def subgroup(gens):
    G={tuple(range(len(gens[0])))}
    stack=list(G)
    while stack:
        x=stack.pop()
        for g in gens:
            y=compose(g,x)
            if y not in G:G.add(y);stack.append(y)
    return G
def fixed(G):
    return [i for i in range(len(next(iter(G)))) if all(x[i]==i for x in G)]
for p in (2,3,5,7,11):
    affine=[tuple((a*i+b)%p for i in range(p)) for a in range(1,p) for b in range(p)]
    count=0
    for pair in combinations(affine,2):
        G=subgroup(pair)
        if len(G)%p:
            assert fixed(G)
            count+=1
    print('802 p',p,'prime-to-p affine generating pairs',count)
G=subgroup([(1,0,3,4,2)])
assert len(G)==6 and not fixed(G)
