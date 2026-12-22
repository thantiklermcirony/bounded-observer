"""Recheck the degree hierarchy on an exact homogeneous Hamiltonian test
and integrate the limiting three-dimensional countermodel detector law.
The homogeneous calculation does not calculate the 3D retarded coefficient.
"""
from math import exp, sqrt, pi, cos
import numpy as np
from scipy.integrate import quad, solve_ivp
H=.04
def gate(s):
    d=1-(2*s-1)**2
    if d<=0:return 0.,0.
    g=exp(1-1/d)
    return g,-4*(2*s-1)*g/d**2
def solve(f,y):
    sol=solve_ivp(f,(0,3),y,rtol=5e-14,atol=3e-16,method="DOP853",max_step=.015)
    assert sol.success
    return sol.y[:,-1]
def run(a,mu,p):
    def step(s,y):
        l,P,T,b,q,r=y
        w,dw=gate(T)
        v=mu*exp(6*l)*q**(2*p)/p
        D=H**2*P*P/6-b*b-r*r-3*exp(4*l)-w*v
        return sqrt(2/D)*np.array([-H**2*P/6,-6*exp(4*l)-3*w*v,b,
                                   -.5*dw*v,r,-mu*exp(6*l)*w*q**(2*p-1)])
    return solve(step,[0,-6/H,0,1,a,0])[2]
def leading(p):
    def step(s,y):
        l,w,v=y
        return H*sqrt((1+exp(4*l))/2),v,-.5*exp(6*l)*gate(s)[1]/p
    return solve(step,[0,0,0])[1]
print("Homogeneous sector, new gate on vs off. Not the 3D coefficient.")
for p in (2,3):
    z=leading(p)
    print("p",p,f"limiting coefficient {z:.8f}")
    for a in ([.5,.25,.125,.0625,.03125] if p==2 else [.5,.25,.125,.0625]):
        base=run(a,0,p)
        assert abs(base-3)<1e-11
        ans=(run(a,1,p)-base)/a**(2*p)
        print(f"a={a:<8g}   scaled change={ans:.8f}    abs error={abs(ans-z):.7f}")
    assert abs(ans-z)<.001
# Smooth compact launch densities supported inside certified intervals
norm=quad(lambda t:gate(t)[0]**2,0,1)[0]
def click(p,mu,lo,hi,v):
    def integrand(t):
        q=(1-t)*lo+t*hi
        return gate(t)[0]**2*cos(pi*mu*q**(2*p))
    return .5+.5*v*quad(integrand,0,1,epsabs=1e-13)[0]/norm
print("Limiting clock law, visibility .90, mu=0 and mu=1")
for p in (2,3,5,10):
    low=0.3**(1/(2*p))
    for mu in (0,1):
        a=click(p,mu,-low,low,.9)
        b=click(p,mu,.68**(1/(2*p)),1.32**(1/(2*p)),.9)
        print(f"p={p:2} mu={mu}   low={a:.8f}   high={b:.8f}   gap={a-b:.8f}")
        assert (abs(a-b)<1e-11 if not mu else a-b>=.45)
for n,gap in [(120,.2),(150,.18)]:
    risk=exp(-n*gap*gap)
    print(f"per group={n}, margin={gap}, error bound={risk:.8f}")
    assert risk<.01
