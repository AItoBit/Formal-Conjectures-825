from itertools import product
assert __debug__
# All 2 by 2 idempotents over F2[C2], represented by a+b*g with g^2=1.
def mul(x,y):
 return (x if y&1 else 0)^((((x&1)<<1)|(x>>1)) if y&2 else 0)
total=0
for a,b,c,d in product(range(4),repeat=4):
 if (mul(a,a)^mul(b,c),mul(a,b)^mul(b,d),mul(c,a)^mul(d,c),mul(c,b)^mul(d,d))==(a,b,c,d):
  total+=1
  assert (a^d)&2==0
print(824,'idempotents over F2[C2]',total)
for n in range(4,17,2):
 count=0
 for tail in product((-1,1),repeat=n-1):
  a=(1,)+tail
  if all(sum(a[j]*a[(j+s)%n]*(1 if s%2==0 or j%2==0 else -1) for j in range(n))==0 for s in range(1,n)):
   count+=1
   assert n%4==0
   z=sum(a[j]*(-1)**(j//2) for j in range(n))
   assert z*z==n
 print(825,'even cycle',n,'phase patterns with first sign fixed',count)
