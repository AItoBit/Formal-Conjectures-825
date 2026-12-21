from itertools import product
def strategy(q):
    Q=range(q)
    def extend(y,decoder,pair):
        if y==q:return pair,decoder
        for a,b in product(Q,repeat=2):
            if y in (a,b):continue
            bad={(i,j):y for i,j in product(Q,repeat=2) if i not in (y,a) and j not in (y,b)}
            if bad.keys()&decoder.keys():continue
            out=extend(y+1,decoder|bad,pair+[(a,b)])
            if out:return out
    return extend(0,{},[])
pair,decoder=strategy(4)
for a,b,c in product(range(4),repeat=3):
    if c not in (a,b):assert pair[c][0]==a or pair[c][1]==b or decoder.get((a,b),0)==c
assert strategy(5) is None
print(767,pair,decoder)
