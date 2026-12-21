from math import isqrt
def prime(x):
    return x>=2 and all(x%d for d in range(2,isqrt(x)+1))
def phi(x):
    y=x
    p=2
    while p*p<=x:
        if x%p==0:
            y-=y//p
            while x%p==0:x//=p
        p+=1
    return y-y//x if x>1 else y
f=[0,1]
for i in range(160):f.append(f[-1]+f[-2])
for q in filter(prime,range(3,32)):
    t=next(i for i in range(1,100) if f[i]%q==0 and f[i+1]%q==1)
    p=2*q+1
    if prime(p) and f[t]%p==0:
        assert t%next(i for i in range(1,t+1) if f[i]%p==0)==0
        print('774 witness',q,t,p)
    else:
        z=[next(i for i in range(r,161,t) if phi(f[i])%q) for r in range(1,t+1)]
        print('774 excluded',q,t,max(z))
