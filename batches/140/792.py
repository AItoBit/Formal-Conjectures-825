def T(a):return a*(a+1)//2
for m in range(1,181):
    tri={T(a)%m for a in range(1,2*m+1)}
    prod={a*b%m for a in tri for b in tri}
    got={(s*s-t)%m for t in prod for s in range(1,m+1)}
    assert got=={n for n in range(m) if m%9 or n%9 not in (2,5)}
for n in range(-200,201):
    if n%9!=8:continue
    M=(64*n+1)//9
    u,v,r={0:(1,1,1),1:(1,0,0),2:(1,1,0)}[M%3]
    F=lambda t:t*t+v*v+64*r*r-9*t*t*v*v-M
    for j in range(1,35):
        assert F(u)%3**j==0
        lifts=[u+k*3**j for k in range(3) if F(u+k*3**j)%3**(j+1)==0]
        u,=lifts
    assert (((3*u)**2-1)*((3*v)**2-1)+64*n-64*(3*r)**2)%3**37==0
print('792 all moduli 1..180, exceptional lifts through 3^35')
