from basis import bases,sigma
for m in range(1,21):
    r,f=bases(m)
    sizes=sorted(set(map(len,f)))
    removable=0
    for a in f:
        c=sigma(m,a)
        essential={x for x in a if any(c[(x+y)%m]==(1 if x==y else 2) for y in a)}
        removable+=int(len(essential)<len(a))
        if len(essential)<len(a):assert len(a)-1 in sizes
    print('781',m,r,len(f),sizes,removable)
