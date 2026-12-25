"""Two exact four-shift response examples. Known top node U=1."""
from fractions import Fraction as F
from math import prod

U = F(1)
nodes = [F(-1),F(1,2),U]
z = [F(2),F(3),F(4)]
def Q(x): return prod(h-x for h in z)

def recover(reads):
    # Lagrange interpolation of x**j at the three z nodes
    return [sum(h**j*r/prod(g-h for g in z if g!=h)
                for h,r in zip(z,reads)) for j in range(3)]

for k in (8,4):
    nu = [1,k,2]
    mass = [v*Q(x) for v,x in zip(nu,nodes)]
    readings = [sum(m/(h-x) for m,x in zip(mass,nodes)) for h in z]
    s,t,u = recover(readings)
    assert [s,t,u]==[sum(v*x**j for v,x in zip(nu,nodes)) for j in range(3)]
    q = (U*t-u)/(U*s-t)
    assert U*s>t and q<U
    v = (U*s-t)/(U-q)
    w = s-v
    assert v>0 and w>0
    assert all(v*Q(q)/(h-q)+w*Q(U)/(h-U)==r for h,r in zip(z,readings))
    assert (q==0)==(k==8)
    print('Cauchy readings',' '.join(map(str,readings)),'anchor offset omitted')
    print('Only two-node fit uses',q,'and',U)
    print('Minimum finite poles',3 if q==0 else 2)
