# Interval endpoints stand for lo * 10^scale and hi * 10^scale.
lo=hi=1
scale=0
hits=[]
for m in range(1,1000001):
    lo*=2
    hi*=2
    if lo>=10**28:
        lo//=10
        hi=(hi+9)//10
        scale+=1
    assert len(str(lo))==len(str(hi))
    k=len(str(lo))-len(str(m))
    assert k>=0
    low=m*10**k
    high=low+10**k
    if low<=lo and hi<high:hits.append(m)
    else:assert hi<low or lo>=high
print('788 certified hits through one million',hits)
bounds=[]
for d in range(1,101):
    t=10**(len(str(1<<d))-1)
    bounds.append(((d+1)*t-1)//((1<<d)-t))
print('788 largest possible starting point for gaps 1..100 by ratio test',max(bounds))

small=[]
for m in range(1,10001):
    z=1<<m
    k=len(str(z))-len(str(m))
    if m*10**k<=z<(m+1)*10**k:small.append(m)
assert small==[m for m in hits if m<=10000]
