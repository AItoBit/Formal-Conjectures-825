from runpy import run_path
moments=run_path(__file__.replace('713.py','712.py'))['moments']
for n in (1,2,3):
    a,b=moments(n,n+1)
    assert b>=a*a and a>=1
    print(713,n,a,b,b/a**2)
