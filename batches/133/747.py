"""Finite witness transfer for a moving polynomial, no density inference."""
from math import gcd, isqrt

def val(n,p):
    return (pow(n,n+1,p)+pow(3,pow(2,n,p-1),p)+pow(2,pow(3,n,p-1),p))%p

for n in range(1,6):
    exact=n**(n+1)+3**(2**n)+2**(3**n)
    for p in (5,7,11,13,17,19):
        assert val(n,p)==exact%p
N=8
assert (N+1)*(2*3**8+256) < 256*2*3**8
good=shifted=total=0
for p in range(1000,3000):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    total+=1
    if (p-1)%2**(N+1)==0 or (p-1)%3**(N+1)==0: continue
    c=pow(3,2**N,p)+pow(2,3**N,p)
    x=next((x for x in range(p) if (pow(x,N+1,p)+c)%p==0),None)
    if x is None:continue
    good+=1
    if val(N,p)==0:continue
    shifted+=1
    # (p-1)! is divisible by all orders needed but may contain p
    # only if the factorial argument reaches p, which it does not.
    from math import lcm
    m=lcm(*range(1,p))
    assert gcd(m,p)==1
    n=N+m*((x-N)*pow(m,-1,p)%p)
    assert n>p and n%p==x
    for j in range(4):assert val(n+j*p*m,p)==0
assert shifted>0
print(747,'primes, good roots, shifts required',total,good,shifted)
