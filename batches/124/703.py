"""Finite two-slope schedule. Maximize the passing fraction over *all* periods."""
from fractions import Fraction
from itertools import product

# Shift the two tracks separately to read f(i+n)g(i-n) from positions
# n-1 and 6-n of the word starting at i. Tracks 0 and 1 are independent.
def passes(word):
    s = [(word[n-1] & 1) & (word[6-n] >> 1) for n in range(1,7)]
    S = [sum(s[:j]) for j in range(7)]
    return int(all(any(3*abs(v*S[u]-u*S[v])>=u*v
                       for v in range(a+1,b+1) for u in range(a,v))
                   for a,b in [(1,2),(3,6)]))

states = list(product(range(4),repeat=5))
edges = [(i,(4*i+b)%len(states),passes(x+(b,)))
         for i,x in enumerate(states) for b in range(4)]
def potential(p,q):
    # Longest weight paths from an arbitrary start, at scores q*w-p.
    d = [0]*len(states)
    for it in range(len(states)):
        old = d.copy()
        for i,j,w in edges:
            d[j] = max(d[j],old[i]+q*w-p)
        if old==d:
            assert all(q*w-p<=d[j]-d[i] for i,j,w in edges)
            return True
    return False

witness = (1, 1, 3, 2, 2)
z = witness * 2
best = Fraction(sum(passes(z[j:j+6]) for j in range(5)), 5)
assert best == Fraction(3,5) and potential(3,5)
print('703 two-slope schedule',len(states),len(edges),best,witness)
