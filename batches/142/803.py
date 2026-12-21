from fractions import Fraction as Q
# f=exp(-1) exp(sum b_k z^k), a_n=e*[z^n]f.
N=28
checks=0
for m in range(1,N+1):
    for j in range(13):
        t=Q(j,12)
        b=[-2*(t+(1-t)*(-1)**(k//m)) if k%m==0 else Q(0) for k in range(N+1)]
        a=[Q(1)]
        for n in range(1,N+1):
            a.append(sum(k*b[k]*a[n-k] for k in range(1,n+1))/n)
            assert abs(a[n])<=2
            if n==m and j in [0,12]:assert abs(a[n])==2
            if n==2*m and j==6:assert abs(a[n])==2
            checks+=1
print('803 exact two-atom pullback tests',checks)
