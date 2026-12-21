from math import isqrt
N=100000
S=[0]*(N+21)
for d in range(1,len(S)):
    for n in range(d,len(S),d):S[n]+=d
odd={i for i in range(1,len(S)) if S[i]%2}
assert odd=={a*t*t for a in (1,2) for t in range(1,isqrt((len(S)-1)//a)+1)}
pairs=[(h,k,n) for h in range(1,21) for n in sorted(odd) if n<=N and n+h in odd
       for k in [S[n+h]//S[n]] if k%2 and S[n+h]==k*S[n]]
print('793 both odd, h<=20 n<=100000',pairs)
print('793 all counts h=1 k=1..6',[sum(S[n+1]==k*S[n] for n in range(1,N+1)) for k in range(1,7)])
