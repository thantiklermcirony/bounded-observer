"""Unconditional output probabilities for direct writers. Real angles are phase neutral."""
from math import pi,exp,sin,cos,tanh,sqrt,cosh
from scipy.integrate import cumulative_trapezoid,simpson
import numpy as np
from numpy.polynomial.legendre import leggauss
def time_gains(n,d):
    u,w=leggauss(n)
    f=np.array([2/3,1,3,8,15,30])[:,None]
    z=(1+u)/2
    a=f*u*d
    dp=30*z**2*(1-z)**2/(2*d)
    ddp=60*z*(1-z)*(1-2*z)/(2*d)**2
    j=2*dp*np.cos(a)+ddp*np.sin(a)/f
    return np.max(abs((j*np.exp(1j*a))@w*d-1))
for d in (.25,1.25):
    for n in (72,96):assert time_gains(n,d)<1.e-11
    print("half-span",d,"6 gains agree within 1e-11 at 72 and 96 nodes")
def evaluate(n):
    q=np.linspace(0,13,n+1)
    def integ(y):return simpson(y,x=q)
    f=lambda z: np.exp(-z*z/2)/sqrt(2*pi)
    r=(f(q-1)+f(q+1))/2
    delta=f(q-1)-f(q+1)
    p=.67*np.tanh(.68812*q)
    dp=.67*.68812/np.cosh(.68812*q)**2
    num=delta*np.cos(2*p)
    V=-cumulative_trapezoid(num[::-1],q[::-1],initial=0)[::-1]
    A=integ(delta*(np.sin(2*p)-2*p*np.cos(2*p)))
    denom=integ(V*V/r)
    D=1-2*.2382136704
    bound=(D-A)**2/(4*denom)
    example=integ(r*dp**2)
    error=(1-integ(delta*np.sin(2*p)))/2
    assert D>A and bound<example and error<.2382136704
    print("n",n," A %.9f   integral %.9f   error %.10f   fractional gap %.7f"%(A,denom,error,example/bound-1))
    return np.array([bound,example])
a=evaluate(12000)
b=evaluate(48000)
assert np.max(abs(a/b-1))<1.e-6
for g,h in [(216*pi,.25),(96,.45)]:
    W=g*g*31.612829965*(.25/h)**3/.075579680
    print("B=%.4f r=%.2f lower %.6f  achieved %.6f phase %.6f"%(g,h,W*b[0],W*b[1],W*.4301667945**2/2))
