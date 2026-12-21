from progression import *
small=[]
for n in range(5,4096,2):
    h,P,l,u=row(n)
    k,Q,v,w=row(2*n)
    assert k==h and Q>=P
    if Q==P: assert w<l
    if u<1 and v>1:small.append((n,P,Q))
print(740,'upcrossings of one',len(small),small[:4])
for m in (64,128,256,512,1024,2048):
    r=min(entries(m,2*m-1),key=lambda t:t[-1])
    report(740,r)
