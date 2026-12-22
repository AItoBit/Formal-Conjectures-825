"""Finite tests accompanying the five statements. Standard Python 3."""
from itertools import product
from fractions import Fraction
from collections import Counter
import heapq
from math import isqrt
assert __debug__
for m in range(1,7):
 for c in product(range(3),repeat=m):
  if not c[0]:continue
  x=(1,)+(0,)*(m-1)
  seen=set();a=[]
  while x not in seen:
   seen.add(x);a.append(x[0])
   x=tuple((u+x[-1]*v)%3 for u,v in zip((0,)+x[:-1],c))
  if len(a)==3**m-1:break
 assert len(a)==3**m-1
 u=3**(m-1)
 for s in range(1,len(a)):
  assert Counter((v-a[(j+s)%len(a)])%3 for j,v in enumerate(a))==Counter({0:u-1,1:u,2:u})
 print(809,len(a),c,'all shifts')
a=S=D=area=0
seen={0};A=Fraction()
for i in range(1,500001):
 prev=a
 a=a-i if a>i and a-i not in seen else a+i
 seen.add(a)
 S+=int(a<prev)
 D+=1 if a>prev else -1
 assert D==i-2*S and a==i*D-area and D>=0
 area+=D
 if i<=600:
  assert Fraction(a,i)+A==D
  A+=Fraction(a,i*(i+1))
 if i in (10,1000,500000):print(810,811,'N a S D',i,a,S,D)
edges=set();v=4
for d,M in [(3,[(0,1),(2,3)]),(4,[(0,2),(1,3)]),(5,[(0,3),(1,2)])]:
 for x,y in M:
  path=[x]+list(range(v,v+d-1))+[y];v+=d-1
  edges.update(tuple(sorted(e)) for e in zip(path,path[1:]))
deg=Counter(x for e in edges for x in e)
assert (v,len(edges),Counter(deg.values()))==(22,24,{3:4,2:18})
col={0:0}
for _ in range(v):
 for x,y in edges:
  if x in col:col[y]=1-col[x]
  if y in col:col[x]=1-col[y]
assert len(col)==v and all(col[x]!=col[y] for x,y in edges)
for p in (Fraction(1,7),Fraction(9,10)):
 gap=p**24/7
 assert (1-gap/(2*p**24))*p**24>p**24-gap
print(812,v,len(edges),sorted(Counter(col.values()).values()),'vertices, edges, bipartition')
# Discard every power once the next exponent is feasible.
N=200000
prime=bytearray([1])*(N+1)
for p in range(2,isqrt(N)+1):
 if prime[p]:prime[p*p::p]=bytes((N-p*p)//p+1)
events={}
for q in range(2,N+1):
 if prime[q]:
  t=q
  while t<=N:events[t]=q;t*=q
heap=[];best=(0,0)
for n in range(2,N+1):
 if n in events:
  P=n;heapq.heappush(heap,(n,events[n]))
 while heap[0][0]*heap[0][1]<=n:heapq.heappop(heap)
 u,q=heap[0]
 assert u*u>n and n-P<u
 best=max(best,(n-P,n))
print(813,'all n through',N,'largest threshold and last row',best)
