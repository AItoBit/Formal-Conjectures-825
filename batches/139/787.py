from itertools import combinations_with_replacement
from functools import lru_cache,reduce
from operator import xor
for s in (2,3,4):
    n=2**s
    @lru_cache(None)
    def profiles(mask):
        if not mask:return {()}
        x=(mask&-mask).bit_length()-1
        rest=mask^(1<<x)
        return {tuple(sorted(t+(x^y,))) for y in range(x+1,n) if rest>>y&1
                for t in profiles(rest^(1<<y))}
    required={t for t in combinations_with_replacement(range(1,n),n//2)
              if reduce(xor,t)==0}
    assert profiles((1<<n)-1)==required
    print('787',s,len(required))
