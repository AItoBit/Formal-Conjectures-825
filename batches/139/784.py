from fractions import Fraction
from math import isqrt,prod
blocks=[]
for p in range(3,2000,4):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    a,b=1,0
    z=[]
    for i in range(1,p+1):
        a,b=(a-i*b)%p,(b+i*a)%p
        if not a:
            assert b
            z.append(i)
    assert a and not b
    if z:blocks.append((p,z))
assert blocks[0]==(19,[5,13])
survive=prod(Fraction(p-len(z),p) for p,z in blocks)
print('784 blocks, excluded density',len(blocks),1-survive)
a,b=1,0
hits=[]
for i in range(1,10001):
    a,b=a-i*b,b+i*a
    if not a:
        assert b
    elif b%a==0:hits.append(i)
assert hits==[1,2,3,4]
print('784 integer hits through 10000',hits)

# Compare arctan(1/k) with the difference of the corrected potential.
# log((k+1/2)/(k-1/2)) = 2 atanh(1/(2k)).
for k in range(2,1001):
    x=Fraction(1,k)
    y=x/2
    loglo=2*(y+y**3/3)
    loghi=loglo+2*y**5/(5*(1-y*y))
    corr=Fraction(5,24)*(Fraction(4,(2*k+1)**2)-Fraction(4,(2*k-1)**2))
    alo=x-x**3/3
    ahi=alo+x**5/5
    assert -x**5<alo-loghi-corr<=ahi-loglo-corr<x**5
print('784 corrected angular increments: rational enclosures for 2..1000')
