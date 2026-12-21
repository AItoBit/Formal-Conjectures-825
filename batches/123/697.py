"""Integer dual certificates for honeycomb arrays, Python 3."""
from itertools import accumulate

def hexagon(t):
    return [(abs(i),abs(j),abs(i+j)) for i in range(-t,t+1)
            for j in range(-t,t+1) if abs(i+j)<=t]

def subtotal(v):
    return 2*sum(v)-v[0]

def reject(r,t,iters):
    R=r+t
    n=2*r+1
    w=[0]*(R+1)
    d=[2*R+1-i for i in range(R+1)]
    if iters:
        cells=hexagon(t)
        u=[10**6]*len(cells)
    for step in range(iters+1):
        if iters:
            m=[0]*(2*t+1)
            for (i,j,k),v in zip(cells,u):
                m[t+i]+=v
            for i in range(1,t+1):
                assert m[t+i]%2==0
                m[t-i]=m[t+i]=m[t+i]//2
            E=sum(v*v for v in u)
        else:
            m=[10000*(2*t+1-abs(i)) for i in range(-t,t+1)]
            E=10000*sum(m)
        z=sum(m)
        prefix=[0]+list(accumulate(m))
        f=[z-prefix[max(0,i+t-r)] for i in range(R+1)]
        def rows():
            if iters:
                return [sum(max(0,w[i]+w[abs(j)]+w[abs(i+j)]) for j in range(-R,R-i+1)) for i in range(R+1)]
            s=list(accumulate(w))
            return [d[i]*w[i]+2*(s[R-i]+s[R]-s[0]) for i in range(R+1)]
        for _ in range(3 if iters else 14):
            row=rows()
            w=[v+(f[i]-row[i])//(2*d[i]) for i,v in enumerate(w)]
        if step==iters:break
        s=list(accumulate(w))
        b=[s[r+i]+s[r-i]-s[0]+m[t+i] for i in range(t+1)]
        score=[b[i]+b[j]+b[k] for i,j,k in cells]
        shift=max((total-z*(n+2))//j for j,total in enumerate(accumulate(sorted(score,reverse=True)),1))
        u=[max(0,(v-shift)//(n+2)) for v in score]
    if iters:
        sym={}
        for p,v in zip(cells,u):
            assert v>=0 and sym.setdefault(tuple(sorted(p)),v)==v
        assert sum(u)==z
    cost=(n+2)*E+z*z-3*sum(v*v for v in m)
    dual=3*subtotal([(2*a-b)*v for a,b,v in zip(f,rows(),w)])
    return dual-cost

for lo,hi in [(42,69),(70,699)]:
    gaps=[reject(r,r//3,40 if r<45 else 9) if r<70 else reject(r,r//5,0) for r in range(lo,hi+1)]
    assert min(gaps)>0
    print(697,lo,hi,'minimum strict gap',min(gaps))
assert reject(41,13,40)<0
assert 3*1103**2*23<4*10**6*21

# Independent small-radius search for an extra orbit.
from itertools import permutations
def classify(r):
    found=set()
    I=set(range(-r,r+1))
    def visit(a,ys,zs,diffs):
        i=len(a)-r
        if i>r:
            found.add(min(tuple(sorted(tuple(e*p[j] for j in s) for p in a))
                          for s in permutations(range(3)) for e in (-1,1)))
            return
        for y in ys:
            z=-i-y
            if z not in zs:continue
            add={(i-x,y-v) for x,v,_ in a}
            if not add & diffs:
                visit(a+[(i,y,z)],ys-{y},zs-{z},diffs|add)
    visit([],I,I,set())
    return len(found)
sizes=[classify(r) for r in range(6)]
assert sizes==[1,1,0,2,2,0]
print(697,'small orbit counts',sizes)
