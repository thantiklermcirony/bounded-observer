"""First gap counts with no label. Direct position propagation and scaled limit."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from counts import walk, measurements, infer, batch
from math import sqrt, asin, acos, pi
import numpy as np

def setup(c,L,h,r,sign):
    p=r/L
    U=walk(c,p,sign*acos(h/(2*L*sqrt(p))))
    a,_,_,_,d2=infer(measurements(U))
    assert abs(2*L*sqrt(d2/(1-a*a))-h)<1e-8
    return U

def step(u,V):
    n=u.shape[-1]
    w=np.zeros((*u.shape[:-1],n+2),complex)
    for i in (0,2):
        r,l=u[i],u[i+1]
        right=V[1][0,0]*r+V[1][0,1]*l
        left=V[-1][1,0]*r+V[-1][1,1]*l
        w[i,...,2:]=right
        w[i+1,...,:n]=left
        # The stay acts by exchanging the two outgoing directions with phases.
        w[i,...,1:n+1]+=V[0][0,0]/V[-1][1,0]*left
        w[i+1,...,1:n+1]+=V[0][1,0]/V[1][0,0]*right
    return w

def direct(L,h,j,sign,wide=True):
    U,V=setup(.6,L,h,.6,1),setup(.8,L,j,.9,sign)
    state=np.eye(4,dtype=complex)[:,:,None,None]/2
    results=np.zeros((4,3))
    sites={}
    for z in range(1,3*L+1):
        state=step(state,V)
        state=step(state[[0,2,1,3]].swapaxes(-1,-2),U)[[0,2,1,3]].swapaxes(-1,-2)
        if z<L:continue
        for d in range(1+int(wide)):
            l=np.arange(2*(z-L)+d+1)
            k=2*L+l-d
            m=L-z+l
            prob=(abs(state[:,:,k,l])**2).sum(axis=(0,1))
            state[:,:,k,l]=0.
            idx=2*(k%2)+l%2
            for o in range(4):
                sub=idx==o
                results[o]+=[prob[sub].sum(),prob[sub].sum()*z/L,prob[sub]@m[sub]/L]
            if L<=3:
                for x,y in zip(m,prob):sites[z,x-d,x]=y
    assert abs(results[:,0].sum()+np.sum(abs(state)**2)-1)<1e-11
    if L<=3:
        ref=batch(U,V,L,3*L,1+int(wide))
        assert set(sites)==set(ref) and max(abs(ref[x]-v) for x,v in sites.items())<1.e-13
    return results

A,B=.6,.8
H1,H2=pi/2,pi/3
def integral(n):
    """Use u=a sin(alpha), v=b sin(beta) for the two R263 scalar densities."""
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (x+1)/2, w/2
    lower = asin((2/3-B)/A)
    width = pi/2-lower
    alpha = (lower+width*x*x)[:, None]
    u = A*np.sin(alpha)
    span = pi/2+np.arcsin((u-2/3)/B)
    beta = -pi/2 + span*x
    v = B*np.sin(beta)
    assert (u-v > 2/3).all()
    tau, site = 2/(u-v), (u+v)/(u-v)
    base = (2*width*x*w)[:, None]*span*w*sqrt((1-A*A)*(1-B*B))/pi**2
    density = base/((1-u*u)*(1-v*v))
    mass = density*2*(u-v)/((1+u)*(1-v))
    p = np.cos(.5*H1*tau*np.sqrt(1-u*u))**2
    q = np.cos(.5*H2*tau*np.sqrt(1-v*v))**2
    f = np.array([np.ones_like(tau), tau, site])
    result = np.array([np.sum(f*mass*h, axis=(1, 2))
                       for h in (p*q, p*(1-q), (1-p)*q, (1-p)*(1-q))])
    np.testing.assert_allclose(result.sum(axis=0), np.sum(f*mass, axis=(1, 2)),
                               atol=1e-14, rtol=0)
    return result



def show(label,S,target):
    vals=(*S[:,0],S[:,0].sum(),*abs(S-target).max(axis=0))
    print('%12s'%label,*(f'{x:.7f}' for x in vals))

if __name__=='__main__':
    print("Two directions per site, no timing label, uniform launch. End at 3L.")
    print("p=(.6,.9)/L. Exposures pi/2, pi/3 calibrated from p,f,o.")
    print("L and branch       ++        +-        -+        --      total   max errors mass, time, site")
    target=integral(80)
    assert np.max(abs(target-integral(48)))<1.e-11
    narrow=target.copy()
    narrow[[1,2]]=0
    for L in (3,8,16,24,32):
        S=direct(L,H1,H2,1)
        show(str(L)+' same',S,target)
        if L in (3,16,32):
            Z=direct(L,H1,H2,-1)
            show(str(L)+' opposite',Z,target)
            if L in (3,32):
                V=direct(L,H1,H2,1,False)
                show(str(L)+' vertex',V,narrow)
    show('wide limit',target,target)
    show('vertex limit',narrow,narrow)
    assert np.max(abs(S-target))<.03 and np.max(abs(Z-target))<.03 and np.max(abs(V-narrow))<.03
    print("Direct path comparison at L=3. Probability conserved in every case.")
