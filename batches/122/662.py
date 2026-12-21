# Integer-only primality sieve and a separate floor sum
from math import isqrt
n=5_000_000
s=bytearray([1])*(n+1)
for p in range(2,isqrt(n)+1):
    if s[p]:s[p*p::p]=bytes((n-p*p)//p+1)
records=[]
b,c=1,1
hits=[]
count=0
for p in range(2,n+1):
    if not s[p] or p==47:continue
    count+=1
    x=pow(47,p-1,p*p)-1
    assert x%p==0
    q=x//p
    if p<=1300:
        u=sum((47*i//p)*pow(i,-1,p) for i in range(1,p))
        assert (u-47*q)%p==0
    if q==0:hits.append(p)
    d=min(q,p-q)
    if d*c<b*p:
        b,c=d,p
        records.append((p,q if q<=p//2 else q-p))
print(662,count,'eligible primes. hits',hits,'records',records)
assert not hits and pow(47,46,47**2)==0
for p in [262148693,347850691,502176491,1139746919,1387837067,5291181761,92653098679,202259581243]:
    x=pow(47,p-1,p*p)-1
    assert x%p==0 and x
    q=x//p
    print('listed candidate',p,q if q<=p//2 else q-p)
assert pow(47,16,289)==239 and pow(47,38692,38693**2)==1+10*38693
