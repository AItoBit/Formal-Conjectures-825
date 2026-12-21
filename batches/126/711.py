"""ID 711. Exact GF(2) ranks of swap minus a sum of Kronecker products."""
from itertools import product
from random import Random


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            k = x.bit_length()
            if k not in pivots:
                pivots[k] = x
                break
            x ^= pivots[k]
    return len(pivots)


def swap(n):
    return [1 << (j*n+i) for i in range(n) for j in range(n)]


def kron(n, a, d):
    mask = (1 << n) - 1
    return [sum(((d >> (j*n)) & mask) << (k*n)
                for k in range(n) if (a >> (i*n+k)) & 1)
            for i in range(n) for j in range(n)]


def check(n, cs):
    rows = swap(n)
    for c in cs:
        rows = [x ^ y for x,y in zip(rows,c)]
    t = len(cs)
    lower = n*n if not t else sum(max(0,n-max(1,t-1)*i) for i in range(1,n+1))
    r = rank(rows)
    assert r >= lower
    return r


if __name__ == "__main__":
    terms = [kron(2,a,d) for a,d in product(range(16), repeat=2)]
    for s in range(3):
        hist = [0]*5
        for cs in product(terms,repeat=s):
            hist[check(2,cs)] += 1
        print("n=2", "s=", s, "counts by residual rank", hist)
    rng = Random(711)
    trials = 0
    for n in range(1,11):
        eye = sum(1 << (i*(n+1)) for i in range(n))
        for t in (1,2):
            assert check(n,[kron(n,eye,eye)]+[[0]*(n*n)]*(t-1)) == n*(n-1)//2
        for t in range(1,6):
            for _ in range(30):
                check(n,[kron(n,rng.getrandbits(n*n),rng.getrandbits(n*n)) for _ in range(t)])
                trials += 1
    print("seeded tests", trials)
    # The polynomial T²+T+1 shows that dependence may require extension.
    assert all((y,x^y) != (x,y) for x,y in [(1,0),(0,1),(1,1)])
