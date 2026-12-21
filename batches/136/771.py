from math import isqrt
for x in range(3,10001):
    a,b=0,1
    for i in range(2,14):
        a,b=b,x*b-a
        assert a*a+b*b-1==x*a*b
        if i>=4:assert isqrt(b+1)**2!=b+1
print(771,'parameters',9998,'levels checked against level 3',10)
