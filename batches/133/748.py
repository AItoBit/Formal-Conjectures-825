"""Give many recurring divisors along a common progression by exact CRT."""
from math import isqrt, lcm

def F(n,p):
    return (n*n+2*n+2+pow(4*n+2,pow(2,n,p-1)+p-1,p)+pow(n+1,pow(2,n,p-1)+p-1,p))%p

for n in range(1,8):
    z=n*n+2*n+2+(4*n+2)**(2**n)+(n+1)**(2**n)
    for p in (3,5,7,11,13,17):assert F(n,p)==z%p

def period(p):
    u=p-1
    while u%2==0:u//=2
    x=2%u
    t=1
    while x!=1%u:
        t+=1
        x=2*x%u
    return lcm(p,t)

n,M=17,14
chosen=[]
for p in range(11,4000):
    if any(p%k==0 for k in range(2,isqrt(p)+1)):continue
    j=next((j for j in range(60) if F(n+M*j,p)==0),None)
    if j is None:continue
    chosen.append(p)
    n+=M*j
    M=lcm(M,period(p))
    if len(chosen)==16:break
assert len(chosen)==16 and n%14==3 and M%14==0
for p in chosen:
    assert n>=p.bit_length() and M%period(p)==0
    for j in range(10):assert F(n+j*M,p)==0
print(748,'n, step, simultaneous divisors',n,M,chosen)

# A moving polynomial exponent, constant P and two terms with exponent 2^n.
def moving(n,p):
    exponent=pow(2,n,p-1)+p-1
    return (1 + pow(2*n+1,(n*n+1)%(p-1)+p-1,p)
            + pow(n,exponent,p) + pow(n+2,exponent,p))%p

for n0 in range(1,10):
    direct=1+(2*n0+1)**(n0*n0+1)+n0**(2**n0)+(n0+2)**(2**n0)
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        assert moving(n0,p)==direct%p

def moving_family(start,step):
    n=start
    M=step
    primes=[]
    for p in range(11,8000):
        if any(p%k==0 for k in range(2,isqrt(p)+1)):continue
        j=next((k for k in range(100) if not moving(n+M*k,p)),None)
        if j is None:continue
        primes.append(p)
        n+=M*j
        M=lcm(M,period(p),p-1)
        if len(primes)==16:break
    assert len(set(primes))==16 and (n-start)%step==0 and M%step==0
    assert n>max(primes)
    for p in primes:
        assert M%lcm(period(p),p-1)==0
        for j in range(10):assert moving(n+j*M,p)==0
    print(748,'moving family',start,step,'=>',n,M,primes)

moving_family(17,14)
moving_family(20,14)
