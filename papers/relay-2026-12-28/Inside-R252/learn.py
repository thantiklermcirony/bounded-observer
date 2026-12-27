"""Recover the visible excitation spectrum up to scale from static probabilities."""
import numpy as np
from scipy.linalg import eigh,qr
from math import sqrt

def unit(v):return v/np.linalg.norm(v)
def measure(K,d,g):
    # Hermitian star pencil. One source at zero, arbitrary positive target.
    H=np.block([[np.zeros((1,1)),g*d.conj()[None,:]],[g*d[:,None],K]])
    E,Z=np.linalg.eigh(H)
    assert E[0]<0<E[1]
    return Z[:,0]
def data(K,d,gs):
    states=np.stack([measure(K,d,g) for g in gs],axis=1)
    return abs(states[0])**2,abs(d.conj()@states[1:])**2,abs(states.conj().T@states)**2

class Incomplete(ValueError):
    """Measurements have not exhausted the visible space at the chosen tolerance."""

def recover(P,Q,star):
    # Only the squared overlaps of setting 0 with 1,...,m-1 are supplied.
    # Remove repeated settings first. The returned ratios refer to retained settings.
    f=Q/P
    _,idx=np.unique(f,return_index=True)
    idx.sort()
    f,P,star=f[idx],P[idx],np.r_[1.,star][idx]
    u=np.sqrt(f)
    first=np.sqrt(star/(P[0]*P))-1
    ratio=(u-first*u[0])/(u[0]-first*u)
    s=ratio*u
    n=len(s)
    if n>1 and np.min(np.diff(np.sort(s)))<1.e-10*np.max(s):
        raise ValueError('Shifts too close. Remove near duplicates or use higher precision.')
    G=np.diag(1/P-1)
    for i in range(n):
        for j in range(i):
            G[i,j]=G[j,i]=(s[j]*f[i]-s[i]*f[j])/((s[j]-s[i])*u[i]*u[j])
    A=u[:,None]-G*u[None,:]
    assert np.min(A)>0
    T=A*ratio[None,:]
    assert abs(T-T.T).max()<1e-9
    return G,u,ratio,(T+T.T)/2

def solve(P,Q,star):
    # Illustrative numerical thresholds only. Exact rank requires exact data.
    G,u,ratio,T=recover(P,Q,star)
    _,R,order=qr(G,pivoting=True)
    r=np.count_nonzero(abs(np.diag(R))>1e-11*abs(R[0,0]))
    idx=order[:r]
    block=np.ix_(idx,idx)
    G,u,T=G[block],u[idx],T[block]
    residual=1-u@np.linalg.solve(G,u)
    if residual>1e-7:raise Incomplete('Positive port residual. Need more settings.')
    if residual < -1e-7:raise ValueError('Inconsistent or numerically unstable inputs.')
    E,Y=eigh(T,G)
    return E,(u@Y)**2,ratio,residual

def split(P,Q):
    # Two equal-weight lines. P is source probability, Q is port probability.
    z=(1-P)/P
    b=(1-P)/Q-1
    assert b>=-1e-11
    return sqrt(max(0,b))/(1-z*(1-b)/(1+b))

def model(L,lam):
    x=np.pi/L
    return np.diag(2*np.sin(x)*np.array([1-lam*np.cos(x),1+lam*np.cos(x)])),np.ones(2)/sqrt(2)

if __name__=='__main__':
    rng=np.random.default_rng(252)
    count=0
    print('L=64, two equal-weight transitions. One static setting, unknown strength.')
    print('lambda   g        source       port       recovered splitting')
    for L in [8,16,32,64]:
        for lam in [0,.25,.5,.9,1]:
            K,d=model(L,lam)
            for g in [.012,.07,.32]:
                P,Q,F=data(K,d,[g])
                val=split(P[0],Q[0])
                assert abs(val**2-(lam*np.cos(np.pi/L))**2)<1e-10
                if L==64 and lam in [.5,1]:
                    print(f'{lam:4.1f}  {g:6.3f}    {P[0]:.8f}  {Q[0]:.8f}    {val:.7f}')
                count+=1
    print(count,'ring tests passed with known equal weights.')
    cases=0
    for r in range(1,5):
        for trial in range(32):
            # Two inaccessible dimensions, one degenerate with a visible line.
            levels=2.**np.linspace(-2,2,r)
            Q=np.linalg.qr(rng.normal(size=(r+2,r+2))+1j*rng.normal(size=(r+2,r+2)))[0]
            weight=unit(rng.uniform(.4,1.2,r))
            K=(Q@np.diag(np.r_[levels,levels[0],8.])@Q.conj().T)
            d=Q[:,:r]@weight
            gs=np.geomspace(.08,8.,r)*rng.uniform(.83,1.17,r)
            P,Q,F=data(K,d,gs)
            E,W,R,miss=solve(P,Q,F[0,1:])
            G,_,_,_=recover(P,Q,F[0,1:])
            assert abs(np.outer(P,P)*(1+G)**2-F).max()<1e-8
            assert abs(miss)<1e-7 and np.max(abs(R-gs/gs[0]))<1e-8
            assert np.max(abs(E*gs[0]-levels))<1e-6 and np.max(abs(W-weight**2))<1e-6
            cases+=1
    print(cases,'complex models. Up to four visible levels. Two additional directions not resolved.')

    K=np.eye(2);d=unit(np.ones(2))
    for gs in ([1.,2.],[1.,1.]):
        P,Q,F=data(K,d,gs)
        E,W,_,_=solve(P,Q,F[0,1:])
        assert len(E)==1 and abs(E[0]-1)<1.e-9 and abs(W[0]-1)<1.e-9
    K=np.diag([1.,3.,7.]);d=unit(np.ones(3))
    P,Q,F=data(K,d,[.4,2.])
    try: solve(P,Q,F[0,1:])
    except Incomplete: pass
    else: raise AssertionError('Incomplete spectrum was accepted')
    print('Star comparisons suffice. Redundant and duplicate settings handled. Incomplete case refused.')
