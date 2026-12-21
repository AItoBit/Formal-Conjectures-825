from itertools import combinations
# A longest path starting at v. Distances of k chosen neighbors include 1.
for k in range(3,13):
    for n in range(k+1,3*k+3):
        def possible(t):
            return all((y-x+2)%k for x,y in combinations((1,)+t,2))
        if any(possible(t) for t in combinations(range(2,n),k-1)):
            print('776 first surviving fan',k,n)
            break
    else:raise AssertionError(k)
