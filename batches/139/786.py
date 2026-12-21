from itertools import combinations,combinations_with_replacement
for n in range(2,6):
    M=2**n-2**(n.bit_length()-1)
    alternatives=[u for u in combinations_with_replacement(range(n),n) if len(set(u))<n]
    def valid(a,m):
        s=sum(a)%m
        return all(sum(a[i] for i in u)%m!=s for u in alternatives)
    count=0
    for m in range(1,M+1):
        for t in combinations(range(1,m),n-1):
            if valid((0,)+t,m):
                assert m==M
                count+=1
    assert count>0
    print('786 n,minimum,valid sets through zero',n,M,count)

# Independent DP for n=6. Track occupied sums and sums attained twice or more.
def six(m):
    n=6
    mask=(1<<m)-1
    def extend(start,k,total,one,many,sub):
        if k==n:return 1
        count=0
        for x in range(start,1 if k==0 else m-(n-k)+1):
            def rot(a):return ((a<<x)&mask)|(a>>(m-x))
            a=[1]
            b=[0]
            c=[1]
            for i in range(1,n+1):
                y=rot(a[-1])
                a.append(one[i]|y)
                b.append(many[i]|rot(b[-1])|(one[i]&y))
                c.append(sub[i]|rot(sub[i-1]))
                if c[-1]&b[-1]:break
            else:
                assert a[k+1]&(1<<((total+x)%m))
                count+=extend(x+1,k+1,total+x,a,b,c)
        return count
    return extend(0,0,0,[1]+[0]*n,[0]*(n+1),[1]+[0]*n)
spectrum={m:t for m in range(6,64) if (t:=six(m))}
assert set(spectrum)=={60,62,63}
print('786 n=6 admissible moduli and counts through zero',spectrum)
