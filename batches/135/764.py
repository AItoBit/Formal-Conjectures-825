from math import comb
def carries(n,t):
    c=z=0
    for _ in range(t):
        n,r=divmod(n,3)
        c=(2*r+c)//3
        z+=c
    return z
for n in range(1,501):
    x=comb(2*n,n)
    assert (x%4!=0)==(n.bit_count()==1)
    assert (x%9!=0)==(carries(n,10)<2)
for t in range(2,13):
    p=2*3**(t-1)
    x=1
    count=0
    for k in range(p):
        count+=carries(x,t)<2
        x=2*x%3**t
        assert (x==1)==(k==p-1)
    expected=2**(t-1)+2**(t-2)+2**(t-2)+(t-2)*2**(t-3) if t>=3 else 4
    assert count==expected
    print(764,t,count,p)
