"""Independent checks of the conditional minimum, in unit source and curvature units."""
from fractions import Fraction as Q
from itertools import product
from math import sin,sinh,cos,cosh

# Affine gauge fields on a unit ball. Average x_i*x_j is delta_ij/5.
def frob(a,b):
    return sum(x*y for x,y in zip(a,b))
def solve(A,b):
    rows=[r[:]+[v] for r,v in zip(A,b)]
    for i in range(len(b)):
        p=rows[i][i]
        assert p
        rows[i]=[x/p for x in rows[i]]
        for j in range(len(b)):
            if i!=j:
                y=rows[j][i]
                rows[j]=[x-y*z for x,z in zip(rows[j],rows[i])]
    return [r[-1] for r in rows]

def unit(i):return [Q(j==i) for j in range(9)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
span=[unit(i) for i in range(9) if i%4]+[sub(unit(i),unit(8)) for i in (0,4)]
A=[[frob(x,y) for x in span] for y in span]
def residual(omega):
    b=[frob(x,omega) for x in span]
    coef=solve(A,b)
    return sub(omega,[sum(x[j]*w for x,w in zip(span,coef)) for j in range(9)])
for omega in (unit(8),sub(unit(0),unit(7)),[Q(i-2,3) for i in range(9)],unit(5)):
    s=sum(omega[::4])
    r=residual(omega)
    assert r==[s/3 if i%4==0 else 0 for i in range(9)]
    assert frob(r,r)/10==s*s/30
assert Q(2)**5==32 and (Q(2)**5)/(Q(2)**3)==4
print("Exact affine minimization over 8 free gradient coefficients. Unit source mean 1/30.")
print("Closed shift removes the excess. Nonzero divergence leaves a radial residual.")

# Independent shell integration. Divide area and enclosed volume by 4*pi.
def ball(r,K):
    if K==0:return r*r,r**3/3
    if r<0.01:
        w=K*r*r
        return r*r*(1-w/3+2*w*w/45-w**3/315),r**3/3*(1-w/5+2*w*w/105-w**3/945)
    if K==1:return sin(r)**2,(r-sin(2*r)/2)/2
    return sinh(r)**2,(sinh(2*r)/2-r)/2
def integrate(R,K,N):
    def at(i):
        r=R*i/N
        a,v=ball(r,K)
        return v*v/(2*a)
    t=R/(3*N)*(at(N)+sum((4 if i%2 else 2)*at(i) for i in range(1,N)))
    return t, t/ball(R,K)[1]
for K in (-1,0,1):
    t,m=integrate(0.05,K,4096)
    assert abs((t/(0.05**5/90)-1)/0.05**2+K/21)<0.00003
    assert abs((m/(0.05**2/30)-1)/0.05**2-16*K/105)<0.0002
print("Small-radius corrections to total and mean agree for K = -1, 0, 1.")
for R in (0.5,1,2,4,8,16):
    t,m=integrate(R,-1,8192)
    assert abs(m-integrate(R,-1,4096)[1])<1e-10
    flat=integrate(R,0,4096)[1]
    assert abs(flat-R*R/30)<1e-10
    print("Radius %4g    flat mean %.8f    hyperbolic mean %.8f"%(R,flat,m))
assert abs(m-1/8)<1e-9
