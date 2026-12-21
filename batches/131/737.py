from progression import *
best=None
for r in entries():
    n,h,p,l,u=r
    assert u<3
    if not best or l>best[-1]:best=r
    elif r!=best:assert u<best[-2]
report('737 largest',best)
assert row(3)[2]>3
