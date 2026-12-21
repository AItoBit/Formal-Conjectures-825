from fractions import Fraction as Q
# Cut a single corner of the unit square by (1-u,1),(1,1-v).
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
count=0
for i in range(1,21):
    for j in range(1,21):
        u,v=Q(i,20),Q(j,20)
        p=[(Q(0),Q(0)),(1,0),(1,1-v),(1-u,1),(0,1)]
        h=hull({((a-c)*Q(1,2),(b-d)*Q(1,2)) for a,b in p for c,d in p})
        assert area(h)==1-u*v/4 and area(p)==1-u*v/2
        if 80*area(h)**2<=81*area(p)**2:
            count+=1
            assert 5<=9*area(p)**2
print('795 clipped squares passing sufficient test',count,'of 400')
