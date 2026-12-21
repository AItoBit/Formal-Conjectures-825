from itertools import permutations,combinations,product
def std(w):
    rank={v:i for i,v in enumerate(sorted(w))}
    return tuple(rank[t] for t in w)
def patterns(w,k):
    return {std(s) for s in combinations(w,k)}
def profile(p,i,j,d,mask,m):
    # Insertion of m monotone points in gap i and value slot j.
    A=[(x*2,2*y) for x,y in enumerate(p) if mask>>x&1]
    y=[2*j-1]*m
    return std([(v,0) for x,v in A if x<2*i]+
               [(v,d*t) for t,v in enumerate(y)]+
               [(v,0) for x,v in A if x>=2*i])
for k in range(2,6):
    count=shrinks=0
    for p in permutations(range(k)):
        r=p[::-1]
        for i,j,d in product(range(k+1),range(k+1),[-1,1]):
            lab=[profile(p,i,j,d,s,k-s.bit_count()) for s in range(1<<k)]
            assert lab[-1]==p
            a=next(s for s,x in enumerate(lab) if x in (p,r))
            # Increasing mask order is a linear extension of inclusion.
            sub={l for t,l in enumerate(lab) if (t&a)==t}
            assert len(sub&{p,r})==1
            if k<=4:
                assert patterns(profile(p,i,j,d,a,2*k+1-a.bit_count()),k)==sub
                assert patterns(profile(p,i,j,d,2**k-1,k),k)==set(lab)
            count+=1
            shrinks+=a!=2**k-1
    print(769,k,count,shrinks)
