"""Finite conjugacy and packing certificates for simple-group instances."""
from itertools import permutations

def alternating(n):
    return [p for p in permutations(range(n))
            if sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2==0]

def linear():
    return sorted((0,a,b,a^b,c,a^c,b^c,a^b^c)
                  for a,b,c in permutations(range(1,8),3) if a^b!=c)

def projective(p):
    def act(a,b,c,d,x):
        u,v=((a,c) if x==p else (a*x+b,c*x+d))
        return u*pow(v,-1,p)%p if v%p else p
    return sorted({tuple(act(a,b,c,d,x) for x in range(p+1))
                   for a in range(p) for b in range(p)
                   for c in range(p) for d in range(p) if (a*d-b*c)%p==1})

def audit(name,T,n):
    assert n==len(T)==len(set(T)) and T[0]==tuple(range(len(T[0])))
    idx={x:i for i,x in enumerate(T)}
    mul=[[idx[tuple(x[i] for i in y)] for y in T] for x in T]
    inv=[row.index(0) for row in mul]
    conj=[[mul[mul[g][x]][inv[g]] for x in range(n)] for g in range(n)]
    diff=[[mul[x][inv[y]] for y in range(n)] for x in range(n)]
    def closure(gens):
        todo=[0]
        seen={0}
        for a in todo:
            for g in gens:
                x=mul[a][g]
                if x not in seen:
                    todo.append(x)
                    seen.add(x)
        return frozenset(seen)
    reps=[(frozenset([0]),())]
    covered={reps[0][0]}
    tests={}
    for H,gens in reps:
        if len(H)==n:continue
        family=frozenset(frozenset(c[x] for x in H) for c in conj)
        assert len(family)>1 or len(H)==1
        U=frozenset().union(*family)
        if U not in tests:
            # Greedy packing in the graph of ratios outside U.
            adj=[sum(1<<y for y in range(n) if row[y] not in U) for row in diff]
            R=[0]
            options=adj[0]
            while options:
                x=max((j for j in range(n) if options>>j&1),
                      key=lambda j:(options&adj[j]).bit_count())
                R.append(x)
                options&=adj[x]
            assert all(diff[x][y] not in U for x in R for y in R if x!=y)
            tests[U]=len(R)
        assert tests[U]**2*len(H)>=n,(name,len(H),len(U),tests[U])
        # Each left coset gH gives the same overgroup for every representative.
        left=set(range(n))-H
        while left:
            g=min(left)
            left.difference_update(mul[g][x] for x in H)
            K=closure(gens+(g,))
            if K not in covered:
                reps.append((K,gens+(g,)))
                covered.update(frozenset(c[x] for x in K) for c in conj)
    print(736,name,n,len(covered),'subgroups including whole, proper class orders',
          sorted(len(H) for H,_ in reps if len(H)<n),len(tests),'packings')

audit('A5',alternating(5),60)
audit('GL(3,2)',linear(),168)
audit('A6',alternating(6),360)
audit('PSL(2,11)',projective(11),660)
