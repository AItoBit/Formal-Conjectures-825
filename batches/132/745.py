"""Enumerate labelled bipartite roots and test line-graph cuts exactly."""
from itertools import product,combinations

def analyze(a,b):
    edges=list(product(range(a),range(a,a+b)))
    eligible=twins=small=zero=0
    N=a+b
    allv=(1<<N)-1
    for mask in range(1<<len(edges)):
        if mask.bit_count()<2*max(a,b): continue
        E=[e for j,e in enumerate(edges) if mask>>j&1]
        A=[0]*N
        for x,y in E:
            A[x]|=1<<y
            A[y]|=1<<x
        if min(d.bit_count() for d in A)<2:continue
        X=1
        for j in range(N):
            for v in range(N):
                if X>>v&1:X|=A[v]
        if X!=allv:continue
        eligible+=1
        t=any(A[i]==A[j] and A[i].bit_count()==4 for i,j in combinations(range(N),2))
        twins+=t
        m=sum(d.bit_count()*(d.bit_count()-1)//2 for d in A)
        sparse=m+6<3*len(E)
        small+=sparse
        # Find two nonempty shores with a linear forest of crossing edges.
        for X in range(1,allv,2):
            Y=allv^X
            if not any(X>>i&1 and X&A[i] for i in range(N)):continue
            if not any(Y>>i&1 and Y&A[i] for i in range(N)):continue
            D=[A[i]&(Y if X>>i&1 else X) for i in range(N)]
            if max(d.bit_count() for d in D)>2:continue
            rem=allv
            for _ in range(N):
                for i in range(N):
                    if (rem&D[i]).bit_count()<2:rem&=~(1<<i)
            if rem==0:break
        else:
            zero+=1
            assert t and not sparse
    print(745,a,b,'connected min degree 2',eligible,'twins',twins,'sparse',small,'no cut',zero)
for a in range(2,5):
    for b in range(a,5):analyze(a,b)
# K(4,4) with three disjoint edges replaced by paths of length three.
E={(i,j+4) for i in range(4) for j in range(4)}
for i in range(3):
    E.remove((i,i+4))
    E.update([(i,8+2*i),(8+2*i,9+2*i),(9+2*i,i+4)])
A=[{x+y-v for x,y in E if v in (x,y)} for v in range(14)]
assert all(not A[x]&A[y] for x,y in E)
assert sorted(map(len,A))==[2]*6+[4]*8 and len(set(map(frozenset,A[:8])))==8
assert len(E)==22 and sum(len(s)*(len(s)-1)//2 for s in A)==54
print(745,'subdivision',len(E),54)
