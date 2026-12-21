from fractions import Fraction as F
import math
# Check the rational reduction independently for several orders and signs.
tests=0
for n in range(2,13):
    z=[i*i for i in range(n)]
    for j in range(-1,n):
        x=F(z[j]+z[j+1],2) if 0<=j<n-1 else F(-1 if j<0 else z[-1]+1)
        for k in range(2,8):
            c=[(-1)**i*(i+1)*(1 if x>t else -1) for i,t in enumerate(z)]
            f=sum(a/(x-t)**k for t,a in zip(z,c))
            fp=-k*sum(a/(x-t)**(k+1) for t,a in zip(z,c))
            reduced=sum(a*(z[0]-t)/(x-t)**(k+1) for t,a in zip(z,c))
            assert k*(x-z[0])**(k-1)*f+(x-z[0])**k*fp==k*(x-z[0])**(k-1)*reduced
            tests+=1
print('791 rational derivative tests',tests)
