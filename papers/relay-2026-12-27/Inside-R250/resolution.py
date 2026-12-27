"""Check the clipped limiting curve, stability of the estimate and the two-step test."""
from math import pi,cos,log,expm1,exp,sqrt
from scipy.integrate import quad
from numpy.linalg import svd,norm
import numpy as np

def quad1(f,t):return quad(f,0,t,epsabs=1e-30,epsrel=1e-10)[0]
def b(u):return -2*log(cos(pi*u/2))
def over(x): # (1-exp(-x))/x - 1, for small x
    return x*(-.5+x*(1/6+x*(-1/24+x*(1/120-x/720)))) if x<.001 else -expm1(-x)/x-1
def h(u,z):
    t=max(u,z)
    return 1-t+z*log(t)
def scores(A,z):
    return sum(h(min(1.,s*s),z) for s in svd(A,compute_uv=False))
if __name__=='__main__':
    print('Large-system curve. Weak fraction, capacity deficit, return probability, ratio to fifth-power law')
    C=81*pi**4/2560
    for a in [.5,.25,.1,.05,.02,.01,.005]:
        t=b(a)
        delta=quad1(lambda u:1-b(u)/t,a)
        R=quad1(lambda u:b(u)*(over(b(u))-over(t)),a)
        print(f'{a:.3f} {delta:.7f} {R:.6e} {R/(C*delta**5):.6f}')
    assert abs(R/(C*delta**5)-1)<.0001
    # The path pattern removes the effect of entry phases for a single step.
    rng=np.random.default_rng(250)
    count=0
    for W in [2,3,7,12]:
        K=.5*(np.eye(W)+np.eye(W,k=-1))
        for _ in range(100):
            A=K*np.exp(2j*pi*rng.random(K.shape))
            Z=rng.standard_normal(K.shape)+1j*rng.standard_normal(K.shape)
            B=A+Z*10**rng.uniform(-6,-1)
            B/=max(1,norm(B,2))
            L=K*np.exp(1j*np.angle(B))
            assert norm(svd(L,compute_uv=False)-svd(K,compute_uv=False))<1e-13
            eps=2*norm(abs(B)-K)*sqrt(W)
            z=rng.uniform(.01,.99)
            assert abs(scores(B,z)-scores(K,z))<=eps+1e-12
            count+=1
    print(count,'phase and perturbation checks passed.')
    p=(5-sqrt(5))/8
    q=(5+sqrt(5))/8
    assert abs(p*q/2-5/32)<1e-14
    for D,R in [(2,p*q/2),(3,p*p/4)]:
        m=int(log(.05)/log(1-R))+1
        assert (1-R)**m<.05<=(1-R)**(m-1)
        print(f'Two-by-two. D={D}, return floor {R:.9f}, {m} ideal zero-hit trials reject at 5%.')
