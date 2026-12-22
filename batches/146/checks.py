"""Run with Python 3 and SymPy. For 821 supply the pinned checker specified in 821.md."""
from itertools import product
from pathlib import Path
from hashlib import sha256
from sys import argv
from sympy import symbols, expand, Matrix, diff
assert __debug__
for k in range(2,31):
 p=[(x,y) for y in range(k) for x in range(k-y)][1:]
 assert len(p)==k*(k+1)//2-1
 assert all((x-u)**2+(x-u)*(y-v)+(y-v)**2>=1 for i,(x,y) in enumerate(p) for u,v in p[:i])
print(819,'one-deletion lattice constructions through 30 rows')
# The Weyl commutator [D, X] acts by the identity. Test a family of shears.
x,t=symbols('x t')
def D(f):return diff(f,x)+(x**4-3*x+2)*f
for i in range(16):
 f=x**i
 assert expand(D(x*f)-x*D(f)-f)==0
print(820,'commutator on sixteen monomials')
if len(argv)>1:
 file=Path(argv[1])
 assert sha256(file.read_bytes()).hexdigest()=='9b52e4ffb362769dc9f346d94377f5e0e022dbd168b2ea0d2fb6c58bd98c09dd'
 import subprocess,sys
 subprocess.run([sys.executable,'-I',str(file)],check=True)
else: print(821,'external replay omitted without pinned path')
# Variable order x,t and determinant f_x*g_t-f_t*g_x
for i,j in product(range(2,6),repeat=2):
 F=x+t**i
 G=t+F**j
 assert expand(diff(F,x)*diff(G,t)-diff(F,t)*diff(G,x))==1
 assert expand(G-F**j)==t and expand(F-(G-F**j)**i)==x
print(822,'sixteen polynomial symplectic automorphisms')
U=Matrix([[1+x*t,x],[t,1]])
A=U*Matrix.diag(1,0)*U.inv()
assert (A*A-A).applyfunc(expand)==Matrix.zeros(2)
assert (A*U-U*Matrix.diag(1,0)).applyfunc(expand)==Matrix.zeros(2)
assert expand(A.trace())==1
print(823,'unimodular change of basis over Z[x,t], substitute t=x^(-1)')
