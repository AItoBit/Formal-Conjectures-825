"""Simultaneous tiling versus a single integer convolution on the 2 by 3 torus."""
from itertools import product,combinations
G=list(product(range(2),range(3)))
subs=[{x for x,b in zip(G,B) if b} for B in product(range(2),repeat=6)]
def conv(F,A):
    return [sum(((x-u)%2,(y-v)%3) in A for u,v in F) for x,y in G]
cases=works=bad=0
for F,H in combinations(subs[1:],2):
    b=1+max(len(F),len(H))
    for A in subs:
        cases+=1
        g,h=conv(F,A),conv(H,A)
        separate=g==h==[1]*6
        works+=separate
        assert separate==all(x+b*y==1+b for x,y in zip(g,h))
        if not separate and all(x+y==2 for x,y in zip(g,h)):
            bad+=1
print(726,cases,works,bad)
assert works>0 and bad>0
