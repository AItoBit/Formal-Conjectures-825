from itertools import combinations
from fractions import Fraction as Q
def area(p):
    return abs(sum(x*b-y*a for (x,y),(a,b) in zip(p,p[1:]+p[:1])))/2
def hull(s):
    def chain(p):
        t=[]
        for x,y in p:
            while len(t)>1:
                a,b=t[-2]
                c,d=t[-1]
                if (c-a)*(y-b)>(d-b)*(x-a):break
                t.pop()
            t.append((x,y))
        return t[:-1]
    return chain(sorted(s))+chain(sorted(s,reverse=True))
grid=[(Q(i),Q(j)) for i in range(4) for j in range(3)]
polys={tuple(hull(s)) for k in range(3,9) for s in combinations(grid,k)}
det=lambda u,v:u[0]*v[1]-u[1]*v[0]
tested=fails=0
for p in polys:
    if len(p)<3:continue
    A=area(p)
    D=area(hull({((x-u)/2,(y-v)/2) for x,y in p for u,v in p}))
    E=[(y-v,u-x) for (x,y),(u,v) in zip(p,p[1:]+p[:1])]
    def w(t):
        values=[x*t[0]+y*t[1] for x,y in p]
        return max(values)-min(values)
    B=min(w(u)*w(v)/abs(det(u,v)) for u,v in combinations(E,2) if det(u,v))
    assert 3*B<=4*D
    if 80*D*D<=81*A*A:assert 5*B*B<=9*A*A
    tested+=1
    fails+=5*B*B>9*A*A
print('796 convex grid polygons',tested,'two-strip failures',fails)
