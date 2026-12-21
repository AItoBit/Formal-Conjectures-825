from itertools import product
from collections import Counter
def words(n):
    for w in product((1,-1),repeat=n-1):yield (1,)+w
def corr(x,k):
    return sum(a*b for a,b in zip(x,x[k:]))
def check(n,*seqs):
    assert [len(x) for x in seqs]==[n+1,n+1,n,n]
    assert all(abs(t)==1 for x in seqs for t in x)
    assert all(sum(corr(x,k) for x in seqs)==0 for k in range(1,n+1))
def pairs(m,n,long,filtering):
    W=list(words(m))
    H={x:tuple(corr(x,k) for k in range(1,n+1)) for x in W}
    C=Counter()
    for x in W:
        for y in W:
            if filtering:
                u=tuple(a*b for a,b in zip(x,y))
                if long:
                    if u[-1]!=-1 or u[1:-1]!=u[-2:0:-1]:continue
                elif u!=u[::-1]:continue
            C[tuple(a+b for a,b in zip(H[x],H[y]))]+=1
    return C
for n in range(1,9):
    def total(f):
        l=pairs(n+1,n,True,f)
        r=pairs(n,n,False,f)
        return sum(c*r[tuple(-v for v in x)] for x,c in l.items())
    t=total(True)
    assert t==total(False)>0
    print('699 normalized ordered',n,t)
check(0,[1],[1],[],[])
x=y=(1,)
for i in range(10):
    check(2**i,x+(1,),x+(-1,),y,y)
    x,y=x+y,x+tuple(-a for a in y)
print('699 Golay powers through 512')
