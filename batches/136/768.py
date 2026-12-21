def parts(n,m):
    if n==0:yield ()
    for i in range(1,min(n,m)+1):
        for p in parts(n-i,i):yield (i,)+p
total=0
for n in range(26):
    for sizes in parts(n,n):
        C=[i for i,m in enumerate(sizes) for _ in range(m)]
        def val(i,t):
            return int(i%2==t)+sum(i!=j and max(i,j)%2==t for j in C)
        for i in range(len(sizes)):
            for j in range(i):
                assert val(i,i%2)>val(j,i%2)
        total+=1
print(768,total)
