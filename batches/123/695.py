"""Exact tangent-space ranks. Lanes encode residues mod 127, 16 bits per coordinate."""
from random import Random
from itertools import product

P = 127

def check(a, b, c, r):
    rng = Random(695)
    n = a*b*c
    mask = P * (((1 << (16*n))-1)//65535)
    basis = {}
    for term in range(r):
        vectors = [[rng.randrange(P) for _ in range(m)] for m in (a,b,c)]
        rows = [0]*(a+b+c)
        for t,(i,j,k) in enumerate(product(range(a),range(b),range(c))):
            x,y,z = vectors[0][i], vectors[1][j], vectors[2][k]
            rows[i] |= (y*z % P) << (16*t)
            rows[a+j] |= (x*z % P) << (16*t)
            rows[a+b+k] |= (x*y % P) << (16*t)
        for w in rows:
            for j in range(n):
                e = (w & 65535) % P
                if e:
                    if j not in basis:
                        basis[j] = (pow(e,-1,P), w)
                        break
                    u,v = basis[j]
                    w += (-e*u % P)*v
                    # Each lane <= 128*127 = 16256, so no overflow into its neighbour.
                    # First fold <= 253, second <= 128. 2^7 = 1 mod 127.
                    w = (w & mask) + ((w >> 7) & mask)
                    w = (w & mask) + ((w >> 7) & mask)
                    assert ((w & 65535) % P) == 0
                w >>= 16
    print(695,(a,b,c),r,len(basis),n)
    return len(basis)

for a,b,c in [(5,7,21),(5,7,22),(5,7,23)]:
    den = a+b+c-2
    r = (a*b*c+den-1)//den
    assert a <= b <= c < (a-1)*(b-1)
    assert check(a,b,c,r)==a*b*c
assert check(3,3,3,4)==26
assert check(3,3,3,5)==27
