from itertools import permutations
# Anchor one vertex of a spanning cycle, normalize first block by colour symmetry.
ps=list(permutations(range(4)))
count=0
for rest in permutations(range(1,8)):
    cycle=(0,)+rest
    if cycle[1]>cycle[-1]:continue
    for p in ps:
        c=tuple(range(4))+p
        if all(c[x]!=c[y] for x,y in zip(cycle,cycle[1:]+(0,))):break
    else:raise AssertionError(cycle)
    count+=1
print(762,count)
assert count==2520
