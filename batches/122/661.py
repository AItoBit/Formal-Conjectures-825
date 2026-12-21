from math import prod
from fractions import Fraction
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,int(p**0.5)+1))]
def hit(a,p):
    return a==0 or pow(a,p-1,p*p)==1
if __name__=='__main__':
    count=0
    for p in primes(113):
        for a in range(1,151):
            for k in (1,2,3,4,5,6,p,2*p,p+1):
                assert hit(a**k,p)==(hit(a,p) or (k%p==0 and a%p!=0))
                count+=1
    print(661,count,'power tests')
    for a in (2,47,210):
        for ps in ([2,3,5,7],[2,3,5,7,11,13,17]):
            M=prod(ps)
            missing=[p for p in ps if a%p and not hit(a,p)]
            N=sum(all(hit(a**k,p) for p in ps if a%p) for k in range(1,M+1)) if M<=210 else None
            if N is not None:assert N*prod(missing)==M
            print(a,ps[-1],prod(missing),N)
