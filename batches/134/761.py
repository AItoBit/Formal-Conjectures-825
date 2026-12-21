from importlib import import_module
from itertools import combinations
rows=import_module("760").rows
for n in (2,3,4):
    m=3*n-1
    E={e:1<<i for i,e in enumerate(combinations(range(m),2))}
    sets=[sum(E[e] for e in row) for row in rows(m,n)]
    calls=0
    def search(red,blue):
        global calls
        calls+=1
        while True:
            R=B=0
            freq={}
            for S in sets:
                if S&red and S&blue:continue
                U=S&~(red|blue)
                if not U:return False
                if U&(U-1)==0:
                    if S&red:B|=U
                    else:R|=U
                else:
                    while U:
                        v=U&-U;U-=v;freq[v]=freq.get(v,0)+1
            if R&B:return False
            if R|B:red|=R;blue|=B;continue
            if not freq:return True
            bit=max(freq,key=freq.get)
            return search(red|bit,blue) or search(red,blue|bit)
    assert not search(1,0)
    print(761,n,m,len(sets),calls,flush=True)
