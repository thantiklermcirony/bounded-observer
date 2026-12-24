"""Exact mean-energy tradeoff evaluated by convex allocation and explicit unitary sectors."""
import numpy as np
from math import sqrt,cos,sin,pi
def costs(a,q,b):
    return np.dot(q,(a*b)**2/(2*(1+np.sqrt(1-(a*b)**2))))
def allocate(amp,m,budget):
    # Budget in units of the smallest nonzero energy gap.
    q=np.sum(amp**2,axis=1)/2
    a=(amp[:,0]**2-amp[:,1]**2)/(2*q)
    fac=2.**np.arange(m)
    slope=lambda b:(q*a*a)@(b[None,:]/np.sqrt(1-(a[:,None]*b[None,:])**2))
    cap=slope(np.ones(m))
    lo=0.;hi=cap.max()
    if budget==0:return np.zeros(m),float(costs(a,q,1))
    if 2*budget>=sum(fac):return np.full(m,.5),0.
    for _ in range(57):
        mu=(lo+hi)/2
        low=np.zeros(m);high=np.ones(m)
        for _ in range(53):
            b=(low+high)/2
            mask=slope(b)<mu*fac
            low=np.where(mask,b,low);high=np.where(mask,high,b)
        beta=(1-(low+high)/2)/2
        if beta@fac>budget:lo=mu
        else:hi=mu
    assert abs(beta@fac-budget)<1e-10
    assert np.max(np.abs(slope(1-2*beta)-np.minimum(cap,mu*fac)))<1e-10
    return beta,float(np.mean([costs(a,q,1-2*t) for t in beta]))

def physical(amp,beta):
    # Only the matched clock bit is used. First row/column is the zero-energy level.
    err=0.
    for pair in amp:
        src=np.outer(pair/sqrt(2),np.sqrt([1-beta,beta]))
        v=src[[0,1],[1,0]].copy()
        # Desired off-diagonal amplitudes A01:A10 = A11:A00.
        w=src[[1,0],[1,0]].copy()
        def rot(x):
            x=x/np.linalg.norm(x)
            return np.array([x,[-x[1],x[0]]])
        U=rot(w).T@rot(v)
        assert np.allclose(U.T@U,np.eye(2),atol=1e-14)
        old=np.linalg.norm(src)
        src[[0,1],[1,0]]=U@v
        assert abs(old-np.linalg.norm(src))<1e-13
        err+=np.linalg.norm(src[0]-src[1])**2/2
    return err
if __name__=='__main__':
    for v in [.18,sqrt(.75)]:
        angles=pi/8+pi/4*np.array([v,1.])
        amp=np.array([np.cos(angles),np.sin(angles)])
        for E in [0,.125,.5,1,1.5,2.5,3.5]:
            b,e=allocate(amp,3,E)
            assert abs(np.mean([physical(amp,y) for y in b])-e)<1e-12
            print("v=%.6f  E=%5.3f  bit populations"% (v,E),*(f"{x:.6f}" for x in b)," mean error %.9f"%e)
    rng=np.random.default_rng(117)
    for _ in range(1200):
        # More general than the quadrant chosen for the menu.
        a=rng.uniform(.001,pi/2-.001,2)
        amp=np.array([np.cos(a),np.sin(a)])
        q=np.sum(amp**2,axis=1)/2
        b=(amp[:,0]**2-amp[:,1]**2)/(2*q)
        x=rng.uniform()
        assert abs(physical(amp,x)-costs(b,q,1-2*x))<1e-12
    print("1200 additional sector rotations attained the single-setting bound.")
