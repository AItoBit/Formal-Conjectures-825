"""Pair products with a single inversion and compare with ordinary binomials."""
from math import comb,isqrt


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def block(p,t,m):
    den = num = 1
    u = t*(t+1)*p*p
    for i in range(1,(p+1)//2):
        a = i*(p-i)
        den = den*a%m
        num = num*(a+u)%m
    return num*pow(den,-1,m)%m


def val(x,p):
    assert x>0
    k = 0
    while x%p==0:
        x //= p
        k += 1
    return k


# Exact shifted binomials include t=0 and t divisible by p or congruent to -1.
checks = 0
for p in range(11,1001):
    if not prime(p):
        continue
    m = p**5
    b = comb(2*p-1,p-1)
    assert b%m==block(p,1,m) and val(b-1,p)==3
    if p<=97:
        for t in range(p+2):
            c = comb((t+1)*p-1,p-1)
            assert c%m==block(p,t,m)
            assert (2*(c-1)-t*(t+1)*(b-1))%m==0
            if t:
                assert val(c-1,p)==3+val(t*(t+1),p)
            checks += 1
print(665,'exact shifted binomials',checks)
for p in (16843,2124679):
    assert prime(p)
    m = p**5
    b = block(p,1,m)
    assert val(b-1,p)==4
    if p==16843:
        assert comb(2*p-1,p-1)%m==b
    # Independent factorial ratio without pairing
    d = n = 1
    for i in range(1,p):
        d = d*i%m
        n = n*(i+p)%m
    assert n*pow(d,-1,m)%m==b
    assert (2*(block(p,p,m*p)-1)-p*(p+1)*(b-1))%(m*p)==0
    print(665,'Wolstenholme, next digit',p,(b-1)//p**4)
