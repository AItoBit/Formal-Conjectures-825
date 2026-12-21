from tempfile import TemporaryDirectory
from pathlib import Path
from subprocess import run
from itertools import permutations,combinations,combinations_with_replacement
for n in range(1,9):
    count=0
    for a in permutations(range(n)):
        diffs={(j-i,a[j]-a[i]) for i,j in combinations(range(n),2)}
        good=len(diffs)==n*(n-1)//2
        if good:count+=1
        sums={(j+i,a[j]+a[i]) for i,j in combinations_with_replacement(range(n),2)}
        assert good==(len(sums)==n*(n+1)//2)
    print(701,n,count)
with TemporaryDirectory() as d:
    name=d+'/check'
    run(['g++','-std=c++17','-O3',str(Path(__file__).with_suffix('.cpp')),'-o',name],check=True)
    run([name],check=True)
