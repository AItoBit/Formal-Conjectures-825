"""Exact cubic norm and split-prime checks for the two-generator example."""
from math import isqrt

# Multiplication in Z[t]/(t^3-t-1).
def mul(a,b):
    v=[0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    for j in (4,3):
        v[j-2]+=v[j]
        v[j-3]+=v[j]
    return v[:3]

u=(-3,-4,-4)
v=(-4,0,-4)
w=[a+23*b for a,b in zip(mul(u,u),mul(v,v))]
assert w==[409,440,1160]
a,b,c=w
d,e,f=mul(w,[0,1,0])
g,h,i=mul(w,[0,0,1])
p=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
assert p==1355433049 and all(p%q for q in range(2,isqrt(p)+1))
def power(n):
    w=[1,0,0]
    t=[0,1,0]
    while n:
        if n%2: w=[x%p for x in mul(w,t)]
        t=[x%p for x in mul(t,t)]
        n//=2
    return w
assert power(p)==[0,1,0]
assert pow(-23,(p-1)//2,p)==1
# Only identity in C3 preserves the chosen ramification support.
assert [k for k in range(3) if {(j+k)%3 for j in (0,1)}=={0,1}]==[0]
print(744,'norm',w,p,'trial divisors through',isqrt(p),'cubic splits')
