from itertools import combinations,product
from math import comb
assert __debug__
# Degree pairing, including a dummy vertex for odd orders
count=0
for n in range(1,7):
 E=list(combinations(range(n),2))
 for mask in range(1<<len(E)):
  e=[p for j,p in enumerate(E) if mask>>j&1]
  v=sorted(range(n+n%2),key=lambda x:-sum(x in p for p in e))
  vals=[]
  for bits in product(range(2),repeat=len(v)//2):
   A={v[2*i+b] for i,b in enumerate(bits)}
   a=sum(x in A and y in A for x,y in e)
   b=sum(x not in A and y not in A for x,y in e)
   assert 2*abs(a-b)<=n-1
   vals.append(max(a,b))
  assert 4*min(vals)<=len(e)+n-1
  count+=1
print(804,'labelled graphs checked',count)
for r in range(2,31):
 m=comb(2*r-1,r)
 assert (2*r-1)*comb(2*r-2,r-1)==r*m
 for n in range(r,12*r):
  assert (2*r-1)*(comb(n,r)-comb(n-n//r,r))>=r*comb(n,r)
print(805,'complete hypergraphs through r=30 and n<12r')
def ruler(xs,unit):
 d=sorted(y-x for x,y in combinations(xs,2))
 return all(y-x>=unit for x,y in zip([0]+d,d))
ok=0
for t in combinations(range(1,51),3):
 xs=(0,)+t
 if not ruler(xs,5):continue
 if max(x%5 for x in xs)<=2:
  ys=next(tuple((x+c)//5 for x in xs) for c in range(5) if max((x+c)%5 for x in xs)<=2)
  assert ruler(ys,1) and 5*ys[-1]<=xs[-1]
  ok+=1
assert ok and ruler((0,5,20,30),5)
print(806,'small fractional parts, 4 marks on fifth grid',ok)
# Exterior product on nonempty subsets of two generators
def mul(i,j):
 return (0,0) if i&j else (-1 if i&2 and j&1 else 1,i|j)
for i,j,k in product(range(1,4),repeat=3):
 a,b=mul(i,j)
 assert a==-mul(j,i)[0] and a*mul(b,k)[0]==0
assert mul(1,2)==(1,3)
print(807,'exterior algebra basis checks passed')
# Orbit search using the action of multiplication by X modulo X^7+X+1.
e=[];z=1
for _ in range(127):
 e.append(z)
 z=(z<<1)^(131 if z&64 else 0)
assert len(set(e))==127 and z==1
log={v:i for i,v in enumerate(e)}
def canonical(S):
 T=[log[v] for v in S]
 return min(tuple(sorted((u-t)%127 for u in T)) for t in T)
def lines(S):
 return {tuple(sorted([x,y,x^y])) for x,y in combinations(S,2)}
L={canonical((1,x,1^x)) for x in range(2,128)}
B={canonical((1,x,y,1^x,1^y,x^y,1^x^y)) for x,y in combinations(range(2,128),2) if x^y!=1}
assert (len(L),len(B))==(21,93)
C=[]
for T in sorted(B):
 F=lines([e[t] for t in T])
 assert len(F)==7
 cover={canonical(l) for l in F}
 if len(cover)==7:C.append(cover)
solutions=sum(a|b|c==L for a,b,c in combinations(C,3))
assert not solutions
print(808,'line orbits',len(L),'block orbits',len(B),'eligible',len(C),'triples',comb(len(C),3),'covers',solutions)
