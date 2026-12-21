"""Both sign experiments. Only integer arithmetic and trial division."""
from collections import Counter
from math import isqrt
def prime(x):
    return x >= 2 and (x == 2 or (x % 2 and all(x%j for j in range(3,isqrt(x)+1,2))))
def check(s):
    hist=Counter()
    first={}
    for p in range(2,100001):
        if not prime(p):
            continue
        a=p
        seq=[]
        while prime(a):
            seq.append(a)
            a=2*a+s
        k=len(seq)
        assert a==(p+s)*2**k-s and a>1
        for i,b in enumerate(seq):
            assert b==(p+s)*2**i-s and b>=2**i+1
            assert (b+s)*2**(k-i)-s==a
        hist[k]+=1
        first.setdefault(k,p)
    assert sum(hist.values())==9592
    print(704 if s==1 else 705, sorted(hist.items()),sorted(first.items()))
    cases=0
    for q in range(3,200,2):
        if not prime(q):
            continue
        for k in range(1,21):
            for e in range(1,4):
                M=q**(e+1)
                p=((s+q**e)*pow(2**k,-1,M)-s)%M
                p+=M*((s-p)*pow(M,-1,4)%4)
                term=lambda i:(p+s)*2**i-s
                assert p%4==s%4 and term(k)%M==q**e
                assert all(term(i)%q for i in range(k))==all(pow(2,j,q)!=1 for j in range(1,k+1))
                cases+=1
    print("order criterion checks",cases)
if __name__=="__main__":
    check(1)
