from itertools import product
for k in range(5,15):
    for d in range(2,7):
        # If both attachments have size d, enumerate cyclic label words.
        best=10**6
        for common in range(d+1):
            t=2*d-common
            # 0 = X only, 1 = Y only, 2 = both
            if t>9:continue
            for w in product(range(3),repeat=t):
                if w.count(2)!=common or w.count(0)!=d-common:continue
                l=sum(2 if x==y!=2 else k+1 for x,y in zip(w,w[1:]+w[:1]))
                assert l>=min((k+1)*d,4*d+2*(k-1))
                best=min(best,l)
        if 2*d<=9:assert best==min((k+1)*d,4*d+2*(k-1))
print('779: endpoint words through nine sites, k=5..14')
