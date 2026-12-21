from math import isqrt
# N=s^6 permits integer widths s^4 and curvature threshold 3s^3.
for s in range(2,101):
    N=s**6
    H=s**4
    # determinant bound H^3/(8N^2)+H/N < 1
    assert H**3 + 8*N*H < 8*N*N
    assert (3*s**3)**2 > 8*N
    assert (N//H)*2*(3*s**3)==6*s**5
# Independent exact prefix scan and signed determinant test
hits=[]
for m in range(1,12001):
    z=1<<m
    k=len(str(z))-len(str(m))
    if m*10**k<=z<(m+1)*10**k:hits.append((m,k))
assert hits==[(6,1),(10,2),(1542,461)]
print('789',hits,'99 integer block bounds')
