from progression import *
best=None
for r in entries(571):
    n,h,p,l,u=r
    assert 2*l>1
    if not best or u<best[-2]:best=r
    else:assert l>best[-1]
report('738 smallest',best)
assert 2*row(570)[-1]<1
report('738 endpoint',(570,*row(570)))
