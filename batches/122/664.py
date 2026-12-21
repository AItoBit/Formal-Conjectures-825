"""Wilson scan, unit lifts and shifted block checks. Requires Python 3.8+."""
from math import isqrt, factorial


def primes(n):
    for p in range(2,n+1):
        if all(p%d for d in range(2,isqrt(p)+1)):
            yield p


def lift(p, r, block, k):
    # Solve block * x^(p-1) = -1 from the prescribed nonzero residue.
    x = r
    M = p
    for _ in range(1,k):
        f = (block*pow(x,p-1,M*p)+1) % (M*p)
        d = block*(p-1)*pow(x,p-2,p)
        assert f%M == 0
        x += M*((-f//M)*pow(d,-1,p)%p)
        M *= p
    assert (block*pow(x,p-1,M)+1)%M == 0
    return x


hits = []
checks = 0
for p in primes(5000):
    F = factorial(p-1)
    if (F+1)%(p*p)==0:
        hits.append((p,(F+1)//(p*p)%p))
    if p == 2:
        assert (F+1)%4 != 0
        continue
    W = (F+1)//p%p
    assert lift(p,1,F,2) == 1+p*(-W%p)
    if p <= 43:
        good = [a for a in range(p*p) if (F*pow(a,p-1,p*p)+1)%(p*p)==0]
        assert sorted(lift(p,r,F,2) for r in range(1,p)) == good
    if 7 < p <= 127:
        m = p**5
        for t in range(p):
            G = 1
            for i in range(1,p):
                G = G*(i+p*t)%m
            for r in range(1,p):
                x = lift(p,r,F,5)
                y = lift(p,r,G,5)
                assert (y-x)%p**3==0
                assert ((p-1)*(y-x)*F+x*(G-F))%m==0
                checks += 1
assert [p for p,d in hits]==[5,13,563]
print(664,'Wilson, next digit',hits,'shifted pairs',checks)
