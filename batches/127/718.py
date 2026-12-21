"""Exact necessary-condition sieve for Ryser designs. Python 3.10+."""
from math import lcm,isqrt,prod
from collections import Counter

def spectra(v,t):
    N=v+1
    r=N-2*t
    target=t*(N-t)
    den=(t-1)*(v-t)
    data=[]
    for d in range(1,v):
        y,rem=divmod((v-1)*d-t*(t-1),r)
        if rem==0 and 0<=y<=v:
            data.append((d,y))
    if not data:
        return
    scale=lcm(den,*(d for d,y in data))
    def visit(start,n,total,inv,w):
        if not n:
            if total==inv==0:
                yield w
            return
        if start==len(data) or total<=0 or inv<=0 or total*inv<n*n*scale:
            return
        lo,hi=data[start][0],data[-1][0]
        if n*lo>total or total>n*hi or inv*lo*hi>scale*((lo+hi)*n-total):
            return
        for i in range(start,len(data)):
            d,y=data[i]
            if n*d>total:
                break
            if any((y+z-d-e)%2 or abs(y-z)>d+e or
                   d+e>min(y+z,2*v-y-z) for e,z in set(w)):
                continue
            yield from visit(i,n-1,total-d,inv-scale//d,w+((d,y),))
    for w in visit(0,N,target,scale//den*(v-1)**2,()):
        det,rem=divmod(prod(d for d,y in w)*(v-1)**2,den)
        yield tuple(d for d,y in w),rem==0 and isqrt(det)**2==det

def pair_test(v,t,ds):
    # For every row i, restrict to pairs of columns both negative at i.
    # Bound total contributions of each row class to these pairs.
    groups=Counter(ds)
    scale=lcm(v-t,*groups)
    target=scale//(v-t)*(t-1)
    weights={d:((v-1)*d-t*(t-1))//(v+1-2*t) for d in groups}
    def pairs(n):
        return n*(n-1)//2
    for d,y in weights.items():
        if y<2:
            continue
        for e,z in weights.items():
            terms={scale//d}
            for f,m in groups.items():
                if f!=e and weights[f]>=2:
                    terms={a+j*(scale//f) for a in terms for j in range(m-(d==f)+1)
                           if a+j*(scale//f)<=target}
            valid=[j for j in range(groups[e]-(d==e)+1)
                   if target-j*(scale//e) in terms]
            total=(groups[e]-(d==e))*pairs((y+z-d-e)//2)
            if not valid or not min(valid)*pairs(y)<=total<=max(valid)*pairs(y):
                return False
    return True

def main():
    stats=Counter()
    examples=[]
    for v in range(2,51):
        for t in range(2,v//2+1):
            for ds,square in spectra(v,t):
                if len(set(ds))==1:
                    continue
                exceptional=max(Counter(ds).values())==v
                stats['type1 pattern' if exceptional else 'other pattern',square]+=1
                if square and pair_test(v,t,ds):
                    stats['pair survivor', exceptional]+=1
                if square and not exceptional and pair_test(v,t,ds) and len(examples)<3:
                    examples.append((v,t,dict(Counter(ds))))
    print('Orders 2..50. Pattern counts by multiplicity and square determinant',dict(stats))
    print('First non-type-1 patterns surviving both tests',examples)
    assert not examples and stats["other pattern",True]==25 and stats["pair survivor",True]==88
    assert not pair_test(10,4,(2,)*5+(3,)*6)
    assert pair_test(7,3,(1,)+(2,)*7)
    assert ((1,)+(2,)*7,True) in list(spectra(7,3))

if __name__=="__main__":
    main()
