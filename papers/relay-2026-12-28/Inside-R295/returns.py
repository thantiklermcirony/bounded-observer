"""R295. A single arbitrary input under a static generator.
Fresh trials, independent delays. Use amplitudes internally.
"""
from math import acos,sqrt,pi
from scipy.optimize import brentq
import numpy as np

def bound(t):
    return (1-5*t*t+sqrt(2)*(1-t)**1.5*(3*t-1))/(4*(1-2*t))

def dual(t):
    v=t/(1-t)
    b=sqrt((1+v)/2)
    h=3/(4*b)+1/(4*(1+b))
    d=-(3/b**2+1/(1+b)**2)/(16*b)
    return np.array([.5-(h-v*d)/2,.5-d/4,(h-v*d)/2,d/4])

def state(t):
    a=acos(t/(1-t))
    p=(1-t*t)/4
    q=(1-t)**3/(2*(1-2*t))
    r=(1-5*t*t)/(4*(1-2*t))
    return np.array([-pi,-a,0,a,pi]),np.array([p/2,q/2,r,q/2,p/2])

def check(x,y):
    assert np.max(np.abs(x-y))<2.e-11

def run():
    roots=[brentq(lambda t:bound(t)+t,0,.1),brentq(bound,0,.1)]
    u=np.linspace(-1,1,2049)
    f=(2*u-1)*np.sqrt((1+u)/2)
    for t in list(np.linspace(0.,1/sqrt(5),101))+roots:
        K,w=state(t)
        check(w.sum(),1.)
        assert min(w)>-1.e-14
        y=np.exp(-1j*np.outer([1,2,3,1.5],K))@w
        check(y,np.array([t,t,-t,bound(t)]))
        c=dual(t)
        assert c[1]>0 and c[2]>0 and c[3]<0
        check(c[0]+sum(abs(c[1:]))*t,bound(t))
        Q=np.polynomial.chebyshev.chebval(u,c)
        v=t/(1-t)
        assert min(Q-f-(19/256)*(1-u*u)*(u-v)**2)>-1.e-12
    t=roots[0]
    check(9*t**3+47*t*t-25*t+1,0.)
    c=dual(t)
    w=np.r_[c[1],1.,c[2],-c[3]]
    w/=w.sum()
    check(-c[0]/(1+sum(abs(c[1:]))),t)
    print("103 five-energy examples. 2049 majorant points per example.")
    print("Zero integer returns. Forced probability %.12f"%bound(0)**2)
    print("Minimax amplitude %.12f. Probability %.12f."%(t,t*t))
    print("Optimal sampling weights at 1, 1.5, 2, 3:"," ".join("%.10f"%x for x in w))
    print("First zero of the conditional floor at amplitude %.12f"%roots[1])
    print("Integer return cap       minimum at 1.5")
    for t in (0.,.01,.02,.04,roots[0],.05,.07,.08,.1):
        print("%14.9f           %.9f"%(t*t,max(0.,-bound(t))**2))
if __name__=='__main__':run()
