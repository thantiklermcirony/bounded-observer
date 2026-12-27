"""R291. Scalar Jacobi chains and bandwidth-limited handoff.
x are dimensionless energies in [-1,1]. A fixed endpoint scalar chain
is reconstructed directly from the normalized reciprocal products.
For long chains the weight log ratios are more reliable than recurrence.
"""
from math import pi,sin,cos,sqrt,log,exp,acosh,comb
import numpy as np
from scipy.special import jv
from scipy.linalg import expm

def weights(x):
    n=len(x)
    assert np.all(np.diff(x)>0)
    logs=np.empty(n)
    for i,a in enumerate(x):
        dist=abs(x-a)
        dist[i]=1.
        logs[i]=-np.log(dist).sum()
    logs-=logs.max()
    w=np.exp(logs)
    return w/w.sum()

def chain(x,w):
    # Multiplication by x in a discrete orthonormal polynomial basis.
    n=len(x)
    a=np.polynomial.chebyshev.chebvander(x,n-1)*np.sqrt(w[:,None])
    q,r=np.linalg.qr(a)
    q=q*np.sign(r.diagonal())
    H=q.T@(x[:,None]*q)
    assert np.linalg.norm(H-np.triu(np.tril(H,1),-1))<1e-8
    assert min(H.diagonal(1))>0
    assert np.max(np.abs(np.linalg.eigvalsh(H)-x))<2.e-12
    return H

def loss(x,time,w=None):
    if w is None:w=weights(x)
    # Pair symmetry makes the phased amplitude real. Stable near 1.
    n=len(x)-1
    phases=time*x-pi*(np.arange(n+1)-n/2)
    short=2*w@(np.sin(phases/2)**2)
    return short*(2-short)

def clipped(n,alpha):
    u=pi*(np.arange(n+1)/n-.5)
    return np.sign(u)*np.minimum(abs(u)/alpha,np.sin(abs(u)))

def weighted_bound(x,time):
    """Exact transfer amplitude lower bound from the total out-of-phase mass."""
    n=len(x)-1
    w=weights(x)
    bad=float(w[np.abs(time*x-pi*(np.arange(n+1)-n/2))>1.e-9].sum())
    return min(1.,4*bad)

def squeeze(n,delta):
    # Phase nodes on j*pi except for inward displaced endpoints.
    t=n*pi/2-delta
    nodes=(np.arange(n+1)-n/2)*pi
    nodes[0],nodes[-1]=-t,t
    x=nodes/t
    return loss(x,t)

def cheb_front(n,a):
    assert 0<a<1
    b=acosh(1/a)
    return min(1,2*exp(-n*(b-a*np.sinh(b)))/(1-exp(-b)))

def check():
    total=0
    for n in range(1,21):
        for alpha in (.7,1.,1.05,1.2,1.32,1.54,pi/2):
            x=clipped(n,alpha)
            w=weights(x)
            t=alpha*n
            H=chain(x,w)
            U=expm(-1j*t*H)
            assert abs(abs(U[-1,0])**2+loss(x,t,w)-1)<1.e-10
            assert np.max(abs(H-H[::-1,::-1]))<2.e-9
            assert loss(x,t,w)<=weighted_bound(x,t)+1.e-12
            if alpha==pi/2:
                assert np.max(abs(w-np.array([comb(n,j)/2**n for j in range(n+1)])))<1.e-12
            total+=1
    print(total,"scalar paths diagonalized. Spectra, mirror symmetry and propagation passed.")
    print(" L    fixed alpha     clipped loss    outside bound    uniform-ladder loss")
    for n in (12,24,48,96,192,384,768):
        a=1.2
        x=clipped(n,a)
        # Phase-aligned nodes set exactly, avoiding a numerical floor.
        u=pi*(np.arange(n+1)/n-.5)
        defect=np.where(np.abs(u)/a<=np.abs(np.sin(u)),0.,n*(a*x-u))
        short=2*weights(x)@(np.sin(defect/2)**2)
        p=short*(2-short)
        assert p<=weighted_bound(x,n*a)*(1+1e-9)
        print(f"{n:3}       {a}          {p:.4e}     {weighted_bound(x,n*a):.4e}           {1-sin(a)**(2*n):.7f}")
    print(" L   pre-front amplitude bound   Bessel witness at alpha=.75")
    for n in (12,24,48,96,192):
        val=abs(jv(n,.75*n))
        assert val<=cheb_front(n,.75)
        print(f"{n:3}    {cheb_front(n,.75):.5e}             {val:.5e}")
    print(" L    sampled ratio loss/delta^2     limit        ladder coefficient")
    for n in (1,2,3,4,8,12,16):
        d=.0001
        value=squeeze(n,d)/d**2
        assert abs(2**(n-1)*value-1)<.0007
        print(f"{n:3}        {value:.8e}        {2.**(1-n):.8e}   {1/n:.7f}")
if __name__=='__main__':check()
