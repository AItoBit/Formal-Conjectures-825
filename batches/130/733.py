"""Restrict one chosen off-cycle color per position, up to renaming."""
from collections import Counter
from itertools import combinations
assert __debug__

def passes(w,cyclic):
    n=len(w)
    z=w+(w[:2] if cyclic else ())
    edges=list(zip(z,z[1:]))[:n]
    if len(set(edges))!=len(edges) or any(x==y for x,y in edges):
        return False
    if not set(edges).isdisjoint(zip(z,z[2:])):
        return False
    # Only triples ending in the last edge need testing on a new prefix.
    # On a substituted word this is a relaxation, safe for rejection.
    u,v=edges[-1]
    for i,(a,b) in enumerate(edges[:-1]):
        if a==v or len({a,b,u,v})!=3:continue
        for c,d in edges[i+1:-1]:
            if b==c or d==u:continue
            if sorted((a,b,c,d,u,v))==sorted([a,b,u,v]+list({a,b,u,v}-{a,b})+list({a,b,u,v}-{u,v})):
                return False
    return True

def aug4(w):
    # Four pairs, and the graph of retained arcs is a simple 4-cycle.
    es=list(zip(w,w[1:]+w[:1]))
    for ts in combinations(es,4):
        labels=sum(ts,())
        if len(set(labels))!=4 or any(labels.count(i)!=2 for i in set(labels)):continue
        lr=[frozenset((e[1],f[0])) for e,f in zip(ts,ts[1:]+ts[:1])]
        if all(len(x)==2 for x in lr) and len(set(lr))==4:return True
    return False

def feasible(w,t,strict):
    for a in range(t):
        places=0
        for i in range(len(w)):
            q=w[:i]+(a,)+w[i+1:]
            if passes(q,True) and (not strict or not aug4(q)):
                places+=1
                if places==3:break
        if places<3:return False
    return True

def generate(w,t):
    if len(w)>=t*(8-t) and passes(w,True):
        counts[len(w)]+=1
        if feasible(w,t,False):
            filt[len(w)]+=1
            if not aug4(w) and feasible(w,t,True):
                post[len(w)]+=1
    for a in range(min(t,max(w)+2)):
        if a!=w[-1] and passes(w+(a,),False):
            generate(w+(a,),t)
for t in (5,6):
    counts,filt,post=Counter(),Counter(),Counter()
    generate((0,),t)
    print(733,t,sorted(counts.items()),sorted(filt.items()),sorted(post.items()))
    assert not post
