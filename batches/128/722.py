from fractions import Fraction as Q
from itertools import product
# At stage n remove a total length (1-p)/2^n, equally across old intervals.
for j in range(1,32):
    p=Q(j,32)
    width=Q(1)
    for n in range(1,16):
        gap=(1-p)/2**(2*n-1)
        assert 0<gap<width
        width=(width-gap)/2
        assert width*2**n==p+(1-p)/2**n
count=[0,0,0]
for i,j in product(range(1,32),repeat=2):
    K=Q(1,2)
    omega=Q(1,4)*(2-Q(i+j,32))
    assert (2*omega>K)==(i+j<32)
    count[0 if 2*omega>K else 1 if 2*omega==K else 2]+=1
assert count==[465,31,465]
print(722,"excluded / equality / below threshold",count)
for n in range(1,9):
    w=[1+i*(n-i) for i in range(n)]
    for colors in product(range(3),repeat=n):
        K=[i for i,x in enumerate(colors) if x]
        A=[i for i,x in enumerate(colors) if x==2]
        assert sum(w[(i-j)%n] for i in A for j in K)==sum(w[(i-j)%n] for i in K for j in A)
print(722,"even-kernel finite checks",sum(3**n for n in range(1,9)))
