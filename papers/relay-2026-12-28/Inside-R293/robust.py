"""Conditional errors at fixed hidden gap, with real witnesses and complex tests."""
import numpy as np
from math import sqrt,asin,pi
from multi import decode,check
from rank import unitary

def envelope(g,t,eps):
    h=sqrt(1-g*g)
    return t if eps>=h*t else h*eps+g*sqrt(t*t-eps*eps)

def required(g,delta,eps):
    h=sqrt(1-g*g)
    if eps>=h*delta:return delta
    if g==0:return np.inf
    return np.hypot(eps,(delta-h*eps)/g)

def run():
    rng=np.random.default_rng(293)
    N=0
    for spectrum in ([.8,.2],[.5,.5],[1.,0.],[.4,.4,.1,.1],[.33,.33,.17,.17]):
        m,v,T,_,s,_=decode(spectrum)
        h=2*s-1
        g=sqrt(max(0.,1-h*h))
        for t in (.0,.12,.5,1.):
            for eps in (0.,.06,.11,.7,1.):
                r=min(t*h,eps)
                l=sqrt(max(0,t*t-r*r))
                D=np.einsum("aki,ab,bkj->ij",T,[[r,l],[l,-r]],T)
                delta=envelope(g,t,eps)
                check(v@D@v,delta)
                assert np.linalg.norm(D,2)<=t+1e-12
                z=required(g,delta,eps)
                assert z<=t+1e-12
                check(envelope(g,z,eps),delta)
                for _ in range(12):
                    U=unitary(m,rng)[:,:m//2]
                    P=U@U.conj().T
                    for Q in (P,np.eye(m)-P):
                        w=(Q@v.reshape(m,m)).ravel()
                        assert abs(np.vdot(w,D@w))<=eps*np.vdot(w,w).real+1e-12
                        N+=1
    print(N,"conditional checks on two- and four-level signals.")
    for eps in (0.,.06,.12,.24,.30):
        z=required(.8,.4,eps)
        print("tolerance %.2f  required norm %.8f  minimum width/pi %.8f"%(eps,z,3+asin(z)/(2*pi)))
if __name__=="__main__":run()
