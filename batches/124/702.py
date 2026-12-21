"""Sharp finite cyclic checks. Each of three inputs is an independent bit string."""
from collections import Counter

def shifted(word, n, p):
    s = n % p
    return (word >> s) | ((word % (1 << s)) << (p - s))

for p in range(1, 7):
    m = 1 << p
    shifts = [[tuple(shifted(w, j*n, p) for n in range(1,7))
               for w in range(m)] for j in (1,2,3)]
    def outcomes(r,s):
        return {tuple(u & v for u,v in zip(a,b)) for a in r for b in s}
    possible = outcomes(outcomes(*shifts[:2]),shifts[2])
    hist = Counter()
    for a,b,c,d,e,f in possible:
        # Two fixed endpoint jumps, both >= 1/3.
        first = a ^ b
        # Given a!=b the second needs d=e=f opposite c.
        second = (c ^ d) & (c ^ e) & (c ^ f)
        count = (first & second).bit_count()
        assert count == sum(((a>>i)&1)!=((b>>i)&1) and
                           abs(sum((w>>i)&1 for w in (a,b,c))-
                               sum((w>>i)&1 for w in (d,e,f)))>=2
                           for i in range(p))
        hist[count] += 1
    print('702 period',p,'distinct records',len(possible),'max phases',max(hist))
