"""Dyadic certificate for 46 points, adapted from azakhtyamov PR 6966.
Run Python 3 without -O. No dependencies. Read 700.md for the proof.
"""
from math import isqrt
if not __debug__: raise RuntimeError("Enable assertions")
S = 1 << 416
R = S // 10**48
O = (0,0)
U = (S,S)
def rat(n,d):
    assert d>0
    return n*S//d, -(-n*S//d)
def neg(x):
    return -x[1],-x[0]
def add(x,y):
    return x[0]+y[0],x[1]+y[1]
def sub(x,y):
    return x[0]-y[1],x[1]-y[0]
def mul(x,y):
    if x==O or y==O: return O
    t=x[0]*y[0],x[1]*y[0],x[0]*y[1],x[1]*y[1]
    return min(t)//S,-(-max(t)//S)
def inv(x):
    assert x[0]>0
    return S*S//x[1],-(-S*S//x[0])
def root(x):
    assert x[0]>0
    return isqrt(x[0]*S),isqrt(x[1]*S)+1
def mag(x):
    return max(abs(x[0]),abs(x[1]))

# Real first jets in the two helix parameters.
def const(x):
    return (x,O,O)
def plus(x,y):
    return tuple(map(add,x,y))
def minus(x,y):
    return tuple(map(sub,x,y))
def prod(x,y):
    if x[1:]==(O,O): return tuple(mul(x[0],z) for z in y)
    if y[1:]==(O,O): return tuple(mul(y[0],z) for z in x)
    return (mul(x[0],y[0]),)+tuple(add(mul(x[0],y[j]),mul(x[j],y[0])) for j in (1,2))
def unary(x,value,deriv):
    return value,mul(x[1],deriv),mul(x[2],deriv)
def sqrt(x):
    a=root(x[0])
    return unary(x,a,inv(add(a,a)))
def reciprocal(x):
    a=inv(x[0])
    return unary(x,a,neg(mul(a,a)))

# Complex jets.
zero=const(O),const(O)
one=const(U),const(O)
def csub(z,w):
    return minus(z[0],w[0]),minus(z[1],w[1])
def cmul(z,w):
    a,b=z
    c,d=w
    return minus(prod(a,c),prod(b,d)),plus(prod(a,d),prod(b,c))
def cinv(z):
    a,b=z
    s=reciprocal(plus(prod(a,a),prod(b,b)))
    return prod(a,s),minus(const(O),prod(b,s))
def pivot_size(z):
    return sum((a[0][0]+a[0][1])**2 for a in z)

# Exact parameters from the external 46-point certificate. Keep the
# rational rotation itself, without rounding points to midpoints.
N=685930529198825463380874179177993836428333332312773298096071048879689764276
D=10**76
B=301899619823684910039407341117171786396603682459437763370865376869900723964
rot=(const(rat(D*D-N*N,D*D+N*N)),const(rat(2*N*D,D*D+N*N)))
def block(radius,parity=0):
    pts=[]
    box=(-radius,radius)
    t=(box,U,O)
    b=plus(const(rat(B,10**75)),(box,O,U))
    tt=prod(t,t)
    w=reciprocal(plus(const(U),tt))
    twist=cmul(rot,(prod(minus(const(U),tt),w),prod(plus(t,t),w)))
    z=twist
    step=cmul(twist,twist)
    for k in range(23):
        x,y,h=z[1],prod(const(rat(2*k+1,1)),b),z[0]
        pts.extend([(x,y,h),(minus(const(O),x),minus(const(O),y),h)])
        z=cmul(z,step)
    a=[]
    for i in range(0,46,2):
        row=[one]
        for j in range(46):
            if i==j: continue
            x,y,h=map(minus,pts[j],pts[i])
            assert y[0][0]>0 or y[0][1]<0
            d=minus(sqrt(plus(plus(prod(x,x),prod(y,y)),prod(h,h))),h)
            s=reciprocal(d)
            q=prod(s,x),prod(s,y)
            row=[csub(cmul(v,q),w) for v,w in zip(row+[zero],[zero]+row)]
        a.append(row[parity::2])
    return a

def residual(a,order):
    # Gaussian elimination. The midpoint scores only choose the permutation.
    for i in range(22):
        if i==len(order):
            order.append(max(((j,k) for j in range(i,23) for k in range(i,23)),
                             key=lambda jk:pivot_size(a[jk[0]][jk[1]])))
        j,k=order[i]
        a[i],a[j]=a[j],a[i]
        for row in a: row[i],row[k]=row[k],row[i]
        v=cinv(a[i][i])
        for j in range(i+1,23):
            m=cmul(a[j][i],v)
            for k in range(i+1,23):
                a[j][k]=csub(a[j][k],cmul(m,a[i][k]))
    return a[22][22]

order=[]
cen=residual(block(0),order)
assert any(z[0][0]>0 or z[0][1]<0 for z in cen)
box=residual(block(R),order)
a,b,c,d=[sum(row[k])//2 for row in cen for k in (1,2)]
# P is S times the inverse of the integer midpoint matrix. Compare
# with the absolute determinant without dividing.
det=a*d-b*c
assert det!=0
sign=1 if det>0 else -1
def scale(t,x):
    return (t*x[0],t*x[1]) if t>=0 else (t*x[1],t*x[0])
for i,(u,v) in enumerate([(d,-b),(-c,a)]):
    def apply(z,j):
        return add(scale(sign*u,z[0][j]),scale(sign*v,z[1][j]))
    offset=mag(apply(cen,0))*S
    defect=sum(mag(sub((t,t),apply(box,j+1))) for j in range(2)
               for t in [abs(det) if i==j else 0])
    print("700 row",i,"floor of 10^30 times upper bounds",
          offset*10**30//(R*abs(det)),defect*10**30//abs(det))
    assert 2*offset<=R*abs(det)
    assert 2*defect<=abs(det)
print("700 verified 22 pivots and both contraction bounds")

# The complementary odd block stays invertible on the same square.
odd=residual(block(R,1),[])
assert any(z[0][0]>0 or z[0][1]<0 for z in odd)
print("700 odd block: 22 pivots and nonzero final residual")
