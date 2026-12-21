"""Integer-only tests of cyclic perfect sequences. Python 3.10+."""
from itertools import product
from math import gcd, isqrt

def admissible(n,h):
    return h*h % n == 0 and (n % 4 != 2 or h % 4 == 0)

def construct(n,h):
    k = max(i for i in range(1,isqrt(n)+1) if n % (i*i)==0)
    m = n//(k*k)
    d = k*m
    u = m*gcd(2,m)
    assert h%d == h%u == 0
    return tuple((h//d * r*s + h//u * s*s) % h for s in range(d) for r in range(k))

def perfect(w,h):
    n=len(w)
    for a in range(1,n//2+1):
        diff=[(w[(i+a)%n]-w[i])%h for i in range(n)]
        if h<=6:
            c=[diff.count(j) for j in range(h)]
            if h == 6:
                if c[0]-c[3]!=c[2]-c[5] or c[1]-c[4]!=c[5]-c[2]:
                    return False
            elif h==4:
                if c[:2]!=c[2:]:
                    return False
            elif h==1 or len(set(c))>1:
                return False
        else:
            # For these constructed witnesses the multiset is a union of
            # regular polygons of one common order, certified by translation.
            from collections import Counter
            c=Counter(diff)
            if not any(all(c[(j+b)%h]==x for j,x in c.items()) for b in range(1,h) if h%b==0):
                return False
    return True

def main():
    count=0
    for n in range(1,129):
        for h in range(1,129):
            if admissible(n,h):
                assert perfect(construct(n,h),h), (n,h)
                count+=1
    print("Constructed and certified",count,"pairs in [1,128]^2")
    total=0
    for h in range(1,7):
        counts=[]
        for n in range(1,9):
            c=sum(perfect((0,)+tail,h) for tail in product(range(h),repeat=n-1))
            assert bool(c)==admissible(n,h)
            counts.append(c)
            total+=h**(n-1)
        print(h,counts)
    print("Normalized words exhaustively tested",total)

if __name__=="__main__":
    main()
