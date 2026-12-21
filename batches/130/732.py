"""Check certificates with trial division, independently of discover.cpp."""
from pathlib import Path
from functools import lru_cache

@lru_cache(None)
def largest(x):
    assert x >= 2
    d = 2
    while d*d <= x:
        while x % d == 0:
            x //= d
            last = d
        d += 1
    return x if x > 1 else last

def check(l,k,p):
    assert k > 0 and largest(p) == p
    x = p
    seen = set()
    for _ in range(l):
        assert x not in seen
        seen.add(x)
        q = largest(x)
        x = x+k if q == x else q
    assert x == p
    return sum(largest(t)!=t for t in seen)

certs = {}
for row in Path(__file__).with_name('periods.txt').read_text().splitlines():
    l,k,p = map(int,row.split())
    assert l not in certs and l >= 2
    certs[l] = check(l,k,p)
assert set(range(2,450)) <= certs.keys() and 631 in certs
print(732,len(certs), 'periods, first gap',min(set(range(2,633))-certs.keys()),'maximum',max(certs))
print(732,'one drop examples',sorted(l for l,v in certs.items() if v==1))
for p in (2,3,5,7,11,13,17,19,23,29,31):
    for a in range(1,12):
        k = p**a-1
        if k>300000: break
        if all(largest(p+j*k)==p+j*k for j in range(1,p)):
            assert check(p+1,k,p)==1
            print('one drop',p,k,p+1)
