"""Exact ensemble at the first emission for a deliberately polarized input."""
import numpy as np
from math import exp, sqrt, log
from chain import kernel
def values(b,r=5):
    D=2**b
    # n=b-1. A fresh |0> and pure initial body.
    w=kernel(b-1,1,r)
    local=(4*w[0]+12*w[1])/20
    whole=(2*D-1)/(5*(D*D-1))
    floor=(1-2/b)**(r*b)/10
    assert local>=floor and abs((4*kernel(b-1,1,None,None)[0]+
         12*kernel(b-1,1,None,None)[1])/20-whole)<1.e-12
    return [sqrt(x) for x in (local,floor,whole)]
def asymptote(r=5,t=8):
    z=exp(-6*t/5)/(2+exp(-6*t/5))
    den=1-z+z*exp(-6*r/5)
    k=z*exp(-6*r/5)/den
    f=k+(1-z)*exp(-8*r/5)/den
    return sqrt((f+k)/10)
def main():
    print("One polarized arrival, two uniformly selected outgoing options.")
    print("b       local RMS     skip lower    global RMS")
    for b in (3,5,8,12,16,20,24,32,48,64,96,128):
        v=values(b)
        print("%3d   "%b+" ".join("%.7e"%x for x in v))
    print("Asymptotic lower bound %.8f"%(exp(-5)/sqrt(10)))
    print("Limit from the no-spread contribution %.9f"%(exp(-4)/sqrt(10)))
    print("Full continuous branching limit %.9f"%asymptote())
    from scipy.integrate import solve_ivp
    for r in [1,3,5,8]:
        z=exp(-9.6)/(2+exp(-9.6))
        def rates(t,state):
            u,f=state
            return [6*u*(u-1)/5,(6*u-8)*f/5+2*u/5]
        y=solve_ivp(rates,(0,r),[z,1.],rtol=1e-11,atol=1e-14).y[:,-1]
        assert abs(sqrt(sum(y)/10)-asymptote(r))<1e-10
        for b in [4,7,12,20]:
            q=(1-2/b)**(r*b)
            assert exp(-2*r*b/(b-2))<=q<=exp(-2*r)
    first=next(b for b in range(3,100) if (1-2/b)**(5*b)/10>
               (2*2**b-1)/(5*(4**b-1)))
    print("First b where the skip bound alone exceeds global Haar RMS",first)
    print("First b for the stronger no-spread bound",next(b for b in range(3,100)
        if (1-8/(5*b))**(5*b)/10>(2*2**b-1)/(5*(4**b-1))))
if __name__=="__main__":main()
