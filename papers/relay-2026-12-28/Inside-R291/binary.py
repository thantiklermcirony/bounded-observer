"""Binary record challenge. Models only. No access to intermediate events."""
from math import pi, cos, sqrt
import numpy as np
from nearclock import constants, norm, evolve

def guarantee(n,A):
    b,_,K,_=constants(n)
    angle=b-K*A
    if angle<pi/2: return 0.
    a=-cos(angle)
    return 1-((sqrt(a*a+8)-a)/4)**2

def challenge(n,d,U):
    """Specify a subset, a normalized preparation on it, and the miss rate."""
    J=np.arange(n*d)//d
    S=np.zeros_like(U)
    for j in range(n):
        k=np.ix_(J==(j+1)%n,J==j)
        X,_,Y=np.linalg.svd(U[k])
        S[k]=X@Y
    V=S.conj().T@U
    B=V*(J[:,None]==J)
    assert norm(B-B.conj().T)<1.e-10
    c=np.linalg.eigvalsh(B)[0]
    assert c>=-1.e-10
    z,Q=np.linalg.eig(V)
    k=np.argmin(z.real)
    v=Q[:,k]/np.linalg.norm(Q[:,k])
    m=np.vdot(v,B@v).real
    assert c-1.e-10<=m<=1+1.e-10
    total=0.
    best=(-1.,None,None)
    for mask in range(1<<n):
        inside=((mask>>J)&1).astype(bool)
        w=v*inside
        prob=np.vdot(w,w).real
        out=U@w
        wrong=out[~np.roll(inside,d)]
        leak=np.vdot(wrong,wrong).real
        total+=leak
        if prob>1.e-20 and leak/prob>best[0]:
            best=leak/prob,mask,w/sqrt(prob)
    mean=total/(1<<(n-1))
    assert abs(mean-(1-m*z[k].real)/2)<1.e-10
    assert best[0]+1.e-10>=mean
    # The full optimum also includes the worst single-reading preparation.
    return best,mean,max(1-c*c,best[0])

def model(n,d,A,rng):
    j=np.arange(n*d)//d
    gap=abs(j[:,None]-j)
    U=np.eye(n*d,dtype=complex)
    for f in (.25,.4,.35):
        X=rng.normal(size=U.shape)+1j*rng.normal(size=U.shape)
        H=(X+X.conj().T)*(np.minimum(gap,n-gap)<=1)
        U=evolve(H*(A*f/np.ptp(np.linalg.eigvalsh(H))))@U
    return U

if __name__=='__main__':
    rng=np.random.default_rng(291)
    runs=0
    for n in (4,5,6,8,10,12):
        b,_,K,_=constants(n)
        for d in (1,2):
            for A in (1.,.7*(b-pi/2)/K):
                U=model(n,d,A,rng)
                (rate,mask,w),mean,seen=challenge(n,d,U)
                assert seen>=guarantee(n,A)-1.e-9
                assert abs(np.linalg.norm(w)-1)<1.e-10
                runs+=1
    print(runs,'piecewise constant examples. Subset averages and miss floors checked.')
    print('N    guaranteed worst binary miss, A=1')
    for n in (4,6,8,12,16,32,64,128):
        print('%3d   %.7f'%(n,guarantee(n,1.)))
