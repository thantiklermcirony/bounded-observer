"""R347. Stop and extrapolate from one ideal Gram matrix. Synthetic examples.

Run python -B stop.py with Python 3.11 and NumPy. Input words are binary
strings, earliest slot first, in lexicographic order. At fixed length,
G[x,y]=Tr(rho L_x^* L_y), with L_x the ordered laboratory product of
U_0=B, U_1=BW. This is the transpose of the normalized record density
matrix multiplied by the number of paths. It has diagonal entries one.
Only the laboratory and the audit know the clock matrices.
"""
import os
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[var]='1'
import numpy as np

if not __debug__:
    raise RuntimeError('Assertions required.')
TOL=1.e-8
RANK_TOL=1.e-10

def adj(x):
    return x.conj().T

def check(x,y):
    assert np.max(np.abs(np.subtract(x,y)))<TOL

def root(rho):
    e,Q=np.linalg.eigh(rho)
    assert e.min()>-RANK_TOL
    check(e.sum(),1.)
    s=(Q*np.sqrt(np.where(e>RANK_TOL,e,0.)))@adj(Q)
    check(s@s,rho)
    return s

def laboratory(B,W,rho,t):
    """Full path amplitudes at one length. No stationary assumption here."""
    L=[np.eye(len(B))]
    for _ in range(t):
        L=[U@x for x in L for U in (B,B@W)]
    R=root(rho)
    lab=np.column_stack([(x@R).ravel() for x in L])
    # z_x=L_x sqrt(rho) B^(-len(x)). Flatten matrices row by row.
    right=np.linalg.matrix_power(adj(B),t)
    Z=np.column_stack([(x@R@right).ravel() for x in L])
    G=adj(lab)@lab
    check(G,adj(Z)@Z)
    check(G.diagonal(),1.)
    return G,Z

def dimension(G):
    e=np.linalg.eigvalsh(G)
    assert e.min()>-RANK_TOL
    return int(sum(e>RANK_TOL))

def learn(G):
    """Use only G_(n+1). Under idle stationarity, z_(0x)=z_x.
    x is a length n index. Padding 0x leaves index x unchanged.
    Appending s gives index 2*x+s. F contains abstract z_x columns.
    """
    N=len(G)//2
    assert G.shape==(2*N,2*N)
    eig,Q=np.linalg.eigh(G[:N,:N])
    keep=eig>RANK_TOL
    F=np.sqrt(eig[keep,None])*adj(Q[:,keep])
    check(adj(F)@F,G[:N,:N])
    pinv=np.linalg.pinv(F,rcond=RANK_TOL)
    polar=[]
    sigma=[]
    for s in (0,1):
        cross=G[:N,s::2]
        A=adj(pinv)@cross@pinv
        check(adj(F)@A@F,cross)
        L,D,R=np.linalg.svd(A)
        assert D[0]<1+TOL
        # L@R is a unitary completion even if A is singular.
        polar.append(L@R)
        sigma.append(float(min(1.,D[-1])))
    return F,polar,sigma,dimension(G)

def predict(F,polar,t):
    Z=F[:,0:1]
    for _ in range(t):
        Z=np.stack([U@Z for U in polar],axis=-1).reshape(len(F),-1)
    return Z

def audit(B,W,rho,n):
    """Compare the learner with the actual purified evolution."""
    check(adj(B)@B,np.eye(len(B)))
    check(adj(W)@W,np.eye(len(B)))
    check(B@rho@adj(B),rho)
    G,Z=laboratory(B,W,rho,n+1)
    F,polar,sigma,next_rank=learn(G)
    # The lift exists only for checking against the laboratory.
    lift=Z[:,:2**n]@np.linalg.pinv(F,rcond=RANK_TOL)
    check(adj(lift)@lift,np.eye(len(F)))
    delta=[]
    for U,S,s in zip((B,B@W),polar,sigma):
        V=np.kron(U,B.conj())
        check(V@Z[:,:2**n],Z[:,len(delta)::2])
        error=np.linalg.norm(V@lift-lift@S,2)
        check(error**2,2*(1-s))
        delta.append(error)
    # No leakage for words through n, even before rank stabilization.
    for t in range(n+1):
        g,z=laboratory(B,W,rho,t)
        pred=predict(F,polar,t)
        check(lift@pred,z)
        check(adj(pred)@pred,g)
    if next_rank==len(F):
        assert max(delta)<TOL
    return F,polar,sigma,next_rank,lift,max(delta)

def stationary(name,B,W,rho):
    ranks=[1]
    for n in range(8):
        F,S,sigma,r,lift,err=audit(B,W,rho,n)
        assert len(F)==ranks[-1] and r>=len(F)
        ranks.append(r)
        if r==len(F):break
    else:raise AssertionError('Fixture exceeded replay budget.')
    # Four full lengths beyond the sole training matrix.
    for t in range(n+2,n+6):
        g,z=laboratory(B,W,rho,t)
        y=predict(F,S,t)
        check(lift@y,z)
        check(adj(y)@y,g)
    print('%-18s d=%d rank(rho)=%d ranks=%s n=%d verified to %d'%(
        name,len(B),dimension(rho),','.join(map(str,ranks)),n,n+5))

def rotation(angle):
    c,s=np.cos(angle),np.sin(angle)
    return np.array([[c,-s],[s,c]])

def pure(v):
    return np.outer(v,np.conjugate(v))/np.vdot(v,v)

def shift(n):
    return np.roll(np.eye(n),1,axis=0)

def delayed(d):
    """No idle stationarity. All paths leave the same hidden ray at a given time."""
    B=shift(d)
    W=np.eye(d)
    W[-1,-1]=-1
    rho=pure(np.eye(d)[0])
    assert np.linalg.norm(B@rho@adj(B)-rho)>1
    G,_=laboratory(B,W,rho,2)
    F,S,_,r=learn(G)
    assert len(F)==r==1
    check(G,1.)
    # W is diagonal. Before slot j, every history gives e_j up to phase.
    # For j<d-1 that phase is unchanged by the choice at j.
    v=np.eye(d)[0]
    p=F[:,0]
    for j in range(d):
        check(v,np.eye(d)[j])
        true=np.vdot(B@v,(B@W)@v).real
        pred=np.vdot(S[0]@p,S[1]@p).real
        check(true,-1. if j==d-1 else 1.)
        check(pred,1.)
        v=B@v
        p=S[0]@p
    print('Nonstationary d=%d. First final-kick discrepancy at length %d: +1 predicted, -1 actual.'%(d,d))

def near_flat():
    """A small per-slot defect with a deliberately long extrapolation."""
    L=1024
    angle=np.pi/(2*L)
    B=rotation(angle)
    W=np.diag([1.,-1.])
    rho=np.eye(2)/2
    F,S,s,r,lift,err=audit(B,W,rho,1)
    assert len(F)==2 and r==4
    check(s,np.cos(2*angle))
    check(err,2*np.sin(angle))
    G,_=laboratory(B,W,rho,2)
    tail=np.linalg.eigvalsh(G)[:2]
    check(tail,1-np.cos(2*angle))
    # Check every path at short horizons, then two paths out to L+1.
    for t in range(1,10):
        g,z=laboratory(B,W,rho,t)
        y=predict(F,S,t)
        # Real unit-sphere angular distances add. Before saturation,
        # the words 1 followed by idle slots attain this sharper bound.
        theta=(t-1)*2*np.arcsin(err/2)
        worst=np.max(np.linalg.norm(z-lift@y,axis=0))
        check(worst,2*np.sin(min(np.pi,theta)/2))
        assert worst<=(t-1)*err+TOL
        assert np.max(abs(g-adj(y)@y))<=2*np.sin(min(np.pi/2,theta))+TOL
    V=[np.kron(U,B.conj()) for U in (B,B@W)]
    true=root(rho).ravel()
    predicted=F[:,0]
    # Compare 1 0^(L-1) 1 against all-idle at the final length.
    start=true.copy()
    for j in range(L+1):
        bit=int(j in (0,L))
        true=V[bit]@true
        predicted=S[bit]@predicted
        actual=np.linalg.norm(true-lift@predicted)
        assert actual<=j*err+TOL
        check(actual,2*np.sin(j*angle))
        if j==1:check(actual,err)
    check(actual,2.)
    check(np.vdot(start,true),-1.)
    check(np.vdot(F[:,0],predicted),1.)
    print('Near-flat ranks 2 to 4. Two small eigenvalues %.10f each. Polar defect %.10f.'%(tail[0],err))
    print('All words through length 9 satisfy the bound. The path 1 then idles attains 2 sin(t angle) through t=1023.')
    print('Length %d, two kicks: state error 2, interference +1 predicted, -1 actual.'%(L+1))

def fragile():
    """Near dependence can hide a direction in an unweighted rank diagnostic."""
    B=rotation(np.pi/4)
    W=np.diag([1.,np.exp(.01j)])
    rho=np.eye(2)/2
    F,S,s,r,lift,err=audit(B,W,rho,1)
    G,_=laboratory(B,W,rho,2)
    tail=np.linalg.eigvalsh(G)[:2]
    check(s,0.)
    check(err,np.sqrt(2.))
    assert len(F)==2 and r==4 and tail.sum()<.00003
    print('Ill-conditioned case. Tail sum %.10f but worst-direction defect %.10f.'%(tail.sum(),err))

if __name__=='__main__':
    print('Ideal unnormalized Gram entries. Rank threshold 1e-10. Absolute checks 1e-8.')
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    Z=np.diag([1.,-1.])
    w=np.exp(2j*np.pi/3)
    R=np.diag([1,w,w*w])
    Q=np.array([[w**(i*j) for j in range(3)] for i in range(3)])/np.sqrt(3)
    stationary('single-phase',np.eye(1),np.array([[1j]]),np.eye(1))
    stationary('commuting',R,R,np.diag([.2,.3,.5]))
    stationary('cyclic-pure',shift(4),np.diag([1,1,1,-1]),pure(np.ones(4)))
    stationary('qubit-pure',H,Z,pure(np.array([1.,np.sqrt(2)-1])))
    stationary('qubit-mixed',H,Z,np.eye(2)/2)
    stationary('qutrit-mixed',Q,R,np.eye(3)/3)
    stationary('complex-mixed',R,Q,np.diag([.2,.3,.5]))
    near_flat()
    fragile()
    for d in (4,17,128):delayed(d)
