from importlib import import_module
check=import_module("758").check
for m in range(3,10):
    H=[(i,(i+1)%(2*m)) for i in range(2*m)]+[(i,i+m) for i in range(m)]
    ids={};e=[]
    for a,b in H:
        u=ids[a]=ids.get(a,0)+1
        v=ids[b]=ids.get(b,0)+1
        e.append((3*a+u-1,3*b+v-1))
    e.extend((3*i+j,3*i+(j+1)%3) for i in range(2*m) for j in range(3))
    c=check(6*m,e,3)
    assert c
    print(759,6*m,''.join(map(str,c)))
