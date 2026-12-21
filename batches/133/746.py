"""Dense line test and a direct normalized search over small square fields."""
from itertools import product
from math import isqrt

def field(p,k,red):
    # base-p digits are coefficients modulo X^k - sum red_i X^i
    q=p**k
    def val(a):return sum(x%p*p**i for i,x in enumerate(a))
    def digs(a):return [a//p**i%p for i in range(k)]
    def mul(a,b):
        c=[0]*(2*k)
        for i,x in enumerate(digs(a)):
            for j,y in enumerate(digs(b)):c[i+j]+=x*y
        for i in reversed(range(k,2*k)):
            for j,x in enumerate(red):c[i-k+j]+=x*c[i]
        return val(c[:k])
    sub=[[val(x-y for x,y in zip(digs(a),digs(b))) for b in range(q)] for a in range(q)]
    times=[[mul(a,b) for b in range(q)] for a in range(q)]
    assert all(len(set(row))==q for row in times[1:])
    return sub,times

def check(p,k=1,red=(0,)):
    q=p**k
    sub,times=field(p,k,red)
    sq={times[a][a] for a in range(1,q)}
    delta=min(set(range(1,q))-sq)
    def square(x,y):
        return sub[times[x][x]][times[delta][times[y][y]]] in sq
    masks=[]
    for a,b in product(range(q),range(1,q)):
        mask=sum(1<<x for x in range(q) if square(sub[x][a],b))
        assert mask.bit_count()==(q-1)//2
        # only one representative for each conjugate pair
        if b<sub[0][b]:masks.append(mask)
    bound=(q-3+isqrt(4*q))//4
    peak=max((masks[0]&m).bit_count() for m in masks[1:])
    # All pairs reduce to this test by affine changes of x on the line.
    assert peak<=bound
    if q>19:
        print(746,q,'pair peak',peak,'upper',bound)
        return
    vertices=list(product(range(q),repeat=2))
    nbr=[sum(1<<j for j,(u,v) in enumerate(vertices) if square(sub[x][u],sub[y][v])) for x,y in vertices]
    gap=(q+q%4)//2
    # Maximal cliques containing the edge (0,0)--(1,0) via Bron-Kerbosch.
    sizes={}
    def bk(n,P,X):
        if n+P.bit_count()<gap:return
        if not P|X:
            assert n<=gap or n==q
            sizes[n]=sizes.get(n,0)+1
            return
        z=P|X
        candidates=P&~nbr[(z&-z).bit_length()-1]
        while candidates:
            bit=candidates&-candidates
            adj=nbr[bit.bit_length()-1]
            bk(n+1,P&adj,X&adj)
            P^=bit
            X|=bit
            candidates^=bit
    bk(2,nbr[0]&nbr[q],0)
    assert q in sizes
    print(746,q,'pair peak',peak,'sizes',sorted(sizes.items()))
for p in (3,5,7,11,13,17,19,23,29,31,43,59,83):check(p)
check(3,2,(2,0))
check(5,2,(2,0))
check(3,3,(1,1,0))
