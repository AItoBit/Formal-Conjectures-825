"""Numerical semigroups and the forest bound. Python 3.11, no dependencies."""
from collections import Counter

def forest(masks, block):
    # Maximum spanning tree by Prim, including zero-weight edges.
    remaining = [a & block for a in masks]
    total = sum(v.bit_count() for v in remaining)
    best = [0]*len(remaining)
    while remaining:
        i = best.index(max(best))
        total -= best.pop(i)
        root = remaining.pop(i)
        for j,a in enumerate(remaining):
            best[j] = max(best[j],(a & root).bit_count())
    return total

def data(G):
    c = max(G,default=-1)+1
    m = next(j for j in range(1,c+2) if j not in G)
    atoms = [a for a in range(m,max(2,c+m)) if a not in G and
             not any(i not in G and a-i not in G for i in range(m,a//2+1))]
    if not G:
        assert atoms==[1]
        return atoms,0,None
    n = c-len(G)
    cap = (len(atoms)-1)*n
    P = sorted(f for f in G if not any(f+a in G for a in atoms))
    masks = [sum(1<<g for g in range(1,f+1) if f-g not in G) for f in P]
    assert set.union(*[{g for g in range(c) if a>>g&1} for a in masks])==G
    raw = sum(v.bit_count() for v in masks)
    def split(k):
        return sum(forest(masks,sum(1<<g for g in range(c) if g%m%k==i))
                   for i in range(k))
    one = split(1)
    two = split(2)
    assert len(G)<=two<=one<=raw<=len(P)*n
    return atoms,c,(len(P)*n,raw,one,two,cap)

def walk(G,limit):
    A,c,D = data(G)
    if D:
        yield G,D
    if len(G)<limit:
        for a in A:
            if a>=c:
                yield from walk(G|{a},limit)

counts=Counter()
stages=Counter()
examples={}
for G,D in walk(set(),17):
    counts[len(G)]+=1
    s=next((i for i,x in enumerate(D[:-1]) if x<=D[-1]),4)
    stages[s]+=1
    examples.setdefault(s,(sorted(G),D))
    assert len(G)<=D[-1]
assert [counts[j] for j in range(1,18)]==[1,2,4,7,12,23,39,67,118,204,343,592,1001,1693,2857,4806,8045]
print('663',sum(counts.values()),sorted(stages.items()))
for i in sorted(examples):print(i,examples[i])
assert [stages[i] for i in range(5)]==[19200,469,143,2,0]
for k in range(3,10):
    m=k*k
    A=set(range(k))|set(range(0,m,k))
    G=set(range(1,2*m))-{m+a for a in A}
    atoms,c,D=data(G)
    assert c==2*m and len(atoms)==2*k-1 and c-len(G)==2*k
    if k==7:assert D==(504,414,174,174,168)
    print('digit basis',k,len(G),D)
