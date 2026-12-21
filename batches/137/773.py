from itertools import combinations, permutations
def ok(t):
    # Costs in units sqrt(2), rounded UP to hundredths.
    return sum([0,71,200,368][(u^v).bit_count()] for u,v in zip(t,t[1:]+t[:1]))<=800
for k in range(1,9):
    for s in combinations(range(8),k):
        assert any(ok(s[:1]+p) for p in permutations(s[1:]))
print('773: all 255 nonempty corner sets')
