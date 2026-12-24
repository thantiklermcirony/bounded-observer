"""Exact three-mark checks and near-periods."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt, pi, sin, cos
def d(j,a,b,c):
    return a**j+c**j-2*b**j
count=0
for a,b,c in product([Q(i,11) for i in range(1,14)],repeat=3):
    D=2*d(3,a,b,c)-3*b*d(2,a,b,c)
    assert D==(a-b)**2*(2*a+b)+(c-b)**2*(2*c+b)
    assert (D==0)==(a==b==c)
    assert D>=b*((a-b)**2+(c-b)**2)
    count+=1
print(count,"exact triples, identity, positivity and bound passed")
for t in (Q(1,20),Q(1,10),Q(1,3)):
    assert d(2,1-t,1,1+t)==2*t*t and d(3,1-t,1,1+t)==6*t*t
def outputs(x,j):
    a,b=x+3,4-x
    return (b**3/a**2)*(a/b)**j
for x in (Q(-1),Q(0),Q(1)):
    for j in (2,3):
        assert outputs(x-1,j)+outputs(x+1,j)==2*outputs(x,j)
    assert outputs(x-1,0)+outputs(x+1,0)!=2*outputs(x,0)
print("Two-channel common-gain finite-interval impostor and third-channel veto passed")
# Mean-value theorem twice on z=(1+0.1 sin theta)^j
# |z''| <= j*.1*1.1^(j-1) + j*(j-1)*.01*1.1^(j-2) <= .429 .
print("Exact null at spacing 1, upper bound on |d_j| at sqrt(2), slope of u at 0")
for n in [5,29,169,985,5741]:
    m=round(n*sqrt(2))
    assert abs(2*n*n-m*m)==1
    delta=2*pi/(n*sqrt(2)+m)
    bound=.429*delta**2
    print(f"{n:5d}   {bound:.8f}    {n*pi/5:.3f}")
print("PASS")
