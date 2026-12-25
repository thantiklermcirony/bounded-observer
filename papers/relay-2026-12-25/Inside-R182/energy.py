"""Exact clock grids and floating point minorant checks for Energy.md."""
from fractions import Fraction as Q
from math import cos, sin, pi, sqrt, fsum

for n in range(2,101):
    grid=[Q(2*j,n) for j in range(n)]
    mean=sum(grid)/n
    var=sum((x-mean)**2 for x in grid)/n
    assert mean==1-Q(1,n)
    assert var==(1-Q(1,n*n))/3
    assert max(grid)-min(grid)==2*mean
print("Exact attaining grids n=2..100: mean, variance and width.")

def solve(rows):
    n=len(rows)
    for i in range(n):
        p=max(range(i,n), key=lambda j:abs(rows[j][i]))
        rows[i],rows[p]=rows[p],rows[i]
        assert abs(rows[i][i])>1.e-11
        rows[i]=[z/rows[i][i] for z in rows[i]]
        for j in range(n):
            if j!=i:
                rows[j]=[x-rows[j][i]*y for x,y in zip(rows[j],rows[i])]
    return [r[-1] for r in rows]

def row(x,n,der=False):
    if der:
        return [0.]+[t for i in range(1,n) for t in (-i*sin(i*x),i*cos(i*x))]
    return [1.]+[t for i in range(1,n) for t in (cos(i*x),sin(i*x))]

def val(f,x,n):
    return fsum(a*b for a,b in zip(f,row(x,n)))

print("Illustrative floating-point witnesses, e=f=0.001, hbar=tick=1")
for n in (2,3,4,5,8,9,12,16):
    nodes=[2*pi*i/n for i in range(n)]
    c=[x-pi*(n-1)/n for x in nodes]
    mean=solve([row(x,n)+[x] for x in nodes]+[row(x,n,True)+[1.] for x in nodes[1:]])
    var=solve([[cos(i*x) for i in range(n)]+[x*x] for x in c if x>-1e-10] +
              [[-i*sin(i*x) for i in range(n)]+[2*x] for x in c if x>1e-10])
    assert abs(mean[0]-pi*(1-1/n))<1.e-10
    assert abs(var[0]-pi*pi/3*(1-1/n**2))<1.e-10
    for i in range(4097):
        x=2*pi*i/4096
        assert val(mean,x,n)<=x+1.e-10
        assert fsum(a*cos(k*(x-pi)) for k,a in enumerate(var))<=(x-pi)**2+1.e-10
    err=[sqrt(.001)*(1+(i<n-1)) for i in range(n)]
    low=mean[0]-fsum(err[k]*sqrt(mean[2*k-1]**2+mean[2*k]**2) for k in range(1,n))
    v=var[0]-fsum(err[k]*abs(var[k]) for k in range(1,n))
    print("n=%2d  mean %.5f  sd %.5f  width %.5f  corrected mean %.5f  corrected sd %.5f" %
          (n,mean[0],sqrt(var[0]),2*mean[0],low,sqrt(max(0,v))))
print("4097 sampled phases per case. Proof is analytic.")
