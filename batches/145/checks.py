from math import gcd,isqrt
from itertools import product
n=3**21+3**6+3
def leastfactor(x):
 for d in range(2,isqrt(x)+1):
  if x%d==0:return d
 return x
def power(x):
 p=leastfactor(x)
 while x%p==0:x//=p
 return x==1
P=next(x for x in range(n,1,-1) if power(x))
b=n-P
assert n==10460353935 and n%2==1 and not power(n)
assert P==10460353873==leastfactor(P) and b==62 and n*P%9!=0
assert n-1==3**21+3**6+2
K=[1+i+3**6*j+3**21*t for i,j,t in product(range(3),range(2),range(2))]
assert all(not(b<k<P and gcd(n,k)==1) for k in K)
print(814,n,P,b,n*P%9,[(k,gcd(n,k)) for k in K])
from math import comb
from collections import Counter
assert __debug__
counts=Counter()
for r in range(6,6001,6):
 n=2**r+2
 k=2**(r-2)+1
 assert gcd(k,n)==1 and 2<k<n-2 and n%9==3 and gcd(5,n)==1
 j=1;u=3
 while True:
  if ((n-1)//u)%3 and gcd(u+2,n)==1 and u+2<n-2:break
  j+=1;u*=3
  assert u<n
 counts[j]+=1
 if r<=12:
  assert gcd(*(comb(n,t) for t in range(3,n//2+1,2) if gcd(n,t)==1))==4*n
print(815,'exponent counts for coprime witnesses 3^j+2',sorted(counts.items()))
# The signed permutations are transitive on the four axial unit directions,
# not the whole square. The averaged quadratic form detects that failure.
def energy(x,y):
 return sum(2*a*a+2*a*b+3*b*b for u,v in [(x,y),(y,x)]
            for a,b in product([u,-u],[v,-v]))
for x,y in product(range(-8,9),repeat=2):
 assert energy(x,y)==20*(x*x+y*y)
assert energy(1,1)!=energy(1,0)
print(816,'invariant quadratic form, 289 inputs')
# Rational Sweedler algebra in the basis g^a x^b. All coefficients are integers.
def mul(u,v):
 a,b=u;c,d=v
 return (0,(0,0)) if b+d>=2 else ((-1)**(b*c),((a+c)%2,b+d))
B=list(product(range(2),repeat=2))
for a,b,c in product(B,repeat=3):
 t,d=mul(a,b);u,e=mul(d,c)
 h,f=mul(b,c);k,l=mul(a,f)
 assert (t*u,e if t*u else None)==(h*k,l if h*k else None)
def act(a,w,eps):
 i,j=a
 return {(m+j):v*eps**i*(-1)**(i*(m+j)) for m,v in w.items() if m+j<2}
for sign in [1,-1]:
 for a,b,j in product(B,B,range(2)):
  t,d=mul(a,b)
  assert act(a,act(b,{j:1},sign),sign)=={k:t*v for k,v in act(d,{j:1},sign).items() if t*v}
 # d sends e to xe and xe to zero. Test linearity for both signs.
 def diff(w):return {1:w[0]} if 0 in w else {}
 for a,j in product(B,range(2)):
  assert diff(act(a,{j:1},sign))==act(a,diff({j:1}),-sign)
  assert not diff(diff({j:1}))
print(817,818,'associative basis triples, module actions, consecutive differentials verified')
