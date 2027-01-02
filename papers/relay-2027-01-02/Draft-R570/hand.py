"""R570 Hand. Synthetic tuples and a direct one-copy Fock calculation."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from itertools import product, combinations
from scipy.linalg import expm
if not __debug__: raise RuntimeError('Enable assertions')
rng=np.random.default_rng(57082)
b=.75; h=5+b
I=np.eye
D=lambda a:a.conj().swapaxes(-1,-2)
tr=lambda a:a.trace(axis1=-1,axis2=-2)
op=lambda a:np.linalg.norm(a,2)
def close(x,y,tol=2.e-9):
    err=np.max(abs(x-y))
    assert err<tol,err
J=np.array([[0.,1.],[-1.,0.]])
basis=np.array([I(2),[[0,1j],[1j,0]],J,np.diag([1j,-1j])])
r=np.zeros((5,4))
for k in range(1,5):
    r[:k,k-1]=1
    r[k,k-1]=-k
    r[:,k-1]*=np.sqrt(5/(4*k*(k+1)))
G=np.einsum('ik,kab->iab',r,basis)
def transfer(B,C):
    R=np.linalg.inv(B)
    n=B.shape[-1]
    T=np.zeros(B.shape[:-2]+(2*n,2*n),complex)
    T[...,:n,:n]=R
    T[...,:n,n:]=-R@C
    T[...,n:,:n]=-D(C)@R
    T[...,n:,n:]=B+D(C)@R@C
    return (T+D(T))/2
def full(U):
    V=[np.kron(u,u.conj()) for u in U]
    S=np.kron(I(2),sum(V))
    M=sum(np.kron(g,v) for g,v in zip(G,V))
    R=sum(np.kron(D(g),v) for g,v in zip(G,V))
    O=np.zeros_like(S)
    B=h*I(2*len(S))-np.block([[O,S],[D(S),O]])
    C=np.block([[O,M],[-D(R),O]])
    return B,C,transfer(B,C)
def proj(W):
    Y=np.linalg.qr(W,mode='reduced')[0]
    return Y@D(Y)
def midpoint(U,L):
    B,C,T=full(U)
    n=len(B); m=L//2
    lam,V=np.linalg.eigh(T)
    half=(V*np.sqrt(lam))@D(V)
    F=np.linalg.matrix_power(T,m)[:,n:]
    Q=proj(half@F if L%2 else F)
    R=np.kron(I(m),B)-np.kron(I(m,k=-1),I(n))
    Z=np.kron(I(m),C)
    W=np.block([[R,Z],[-D(Z),D(R)]])
    Y=np.linalg.solve(W,I(2*m*n)[:,-n:])[(m-1)*n:m*n]
    graph=np.vstack((Y,I(n)))
    close(proj(half@graph if L%2 else graph),Q)
    ind=np.concatenate([a*np.shape(U)[1]**2+np.arange(n//4) for a in (0,1,4,5)])
    A=Q[np.ix_(ind,ind)]
    M=A.reshape(4,n//4,4,n//4).trace(axis1=1,axis2=3)/(n//4)
    R=M[:2,2:]
    close(R,J@R.conj()@D(J))
    for X in (M[:2,:2],M[2:,2:]): close(X,X[0,0]*I(2))
    # Project roundoff onto the verified quaternionic symmetry before normalizing.
    R=(R+J@R.conj()@D(J))/2
    if op(R)>1.e-10:
        V=D(R)@J/op(R)
        close(D(V)@V,I(2));close((R@V).diagonal(),0)
    return Q,M,A
def angles(z):
    S=np.einsum('ni,ab->nab',z,I(2))
    A=np.einsum('ni,iab->nab',z,G)
    B=np.broadcast_to(h*I(4),(len(z),4,4)).astype(complex)
    C=np.zeros_like(B)
    B[:,:2,2:]=-S; B[:,2:,:2]=-D(S)
    C[:,:2,2:]=A; C[:,2:,:2]=-J@A.conj()@D(J)
    return B,C,transfer(B,C)
def anti():
    z=np.exp(1j*rng.uniform(-3,3,(21,5)))
    z[0]=1
    B,C,T=angles(z)
    for L in (2,3,4):
        la,V=np.linalg.eigh(T)
        F=((V*la[:,None,:]**(L/2))@D(V))[:,:,4:]
        Q=proj(F)
        R=Q[:,:2,4:6]
        close(R,-J@R.conj()@D(J))
        close(tr(Q[:,:2,:2])+tr(Q[:,4:6,4:6]),2)
    print('Single-phase anti-quaternionic cross and spin-trace sum passed at L=2,3,4.')
def unit(q):
    Z=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
    return np.linalg.qr(Z)[0]
def perturb(q,L):
    U=np.array([np.diag(np.exp(1j*rng.uniform(-3,3,q))) for _ in range(4)]+[I(q)])
    Q,M,_=midpoint(U,L)
    close(M[:2,2:],0); close(tr(M),2)
    X=np.stack([unit(q) for _ in range(4)]+[I(q)])
    H=(X+D(X))/2
    for eps in (.02,.002,.0002):
        V=np.stack([expm(1j*eps*y)@u for y,u in zip(H,U)])
        Qt,Mt,_=midpoint(V,L)
        delta=op(Qt-Q)
        cross=op(Mt[:2,2:])
        assert cross<=delta+1.e-12
        print(f'{q:2}  {L:2}   {eps:.4f}   {delta:.3e}   {cross:.3e}')
def quadrature(side):
    z0=np.exp(2j*np.pi*np.arange(side)/side)
    rest=np.array(list(product(z0,repeat=3)))
    mean=np.zeros((4,4),complex)
    second=occ=0.
    for a in z0:
        z=np.ones((len(rest),5),complex)
        z[:,0]=a; z[:,1:4]=rest
        B,C,T=angles(z)
        la,V=np.linalg.eigh(T)
        assert np.max(la[:,3])<=b+1.e-10 and np.min(la[:,4])>=1/b-1.e-10
        W=V[:,:,4:]
        P=W@D(W)
        bound=b*h/(h*h-abs(z.sum(axis=1))**2)
        for part in (P[:,:2,:2],I(2)-P[:,4:6,4:6]):
            assert np.max(np.linalg.eigvalsh(part)[:,-1]-bound)<1.e-10
        ix=[0,1,4,5]
        A=P[:,ix][:,:,ix]
        mean+=np.sum(A,axis=0)
        second+=np.vdot(A,A).real; occ+=tr(A).real.sum()
    mean/=side**4; second/=side**4; occ/=side**4
    p=mean[0,0].real
    close(mean,np.diag([p,p,1-p,1-p]))
    gamma=occ-second; delta=second-tr(mean@mean).real
    close(gamma+delta,4*p*(1-p))
    assert p<=209/989
    print(f'{side:4}   {p:.8f}   {(.5-p):.8f}   {gamma:.8f}   {delta:.8f}')

def fock(A):
    # Enumerate all 256 occupations of one spin copy for q=2.
    n=len(A)//4
    ix=np.r_[0:n,2*n:3*n]
    C=A[np.ix_(ix,ix)]
    probs,U=np.linalg.eigh(C)
    assert probs.min()>-1.e-10 and probs.max()<1+1.e-10
    probs=np.clip(probs,0,1)
    x=np.kron(np.array([[0,1],[1,0]]),I(n))/2
    z=np.diag(np.repeat([-.5,.5],n))
    y=np.kron(1j*J,I(n))/2
    bins={}
    mgf=0.; t=.45
    for k in range(2*n+1):
        occ=list(combinations(range(2*n),k)); dim=len(occ)
        if k==0:
            rho=np.array([[np.prod(1-probs)]])
            X=Y=Z=np.zeros((1,1))
        else:
            masks=np.array(occ)
            wedge=np.linalg.det(U[masks[:,None,:,None],masks[None,:,None,:]])
            w=np.array([np.prod([p if i in a else 1-p for i,p in enumerate(probs)]) for a in occ])
            rho=(wedge*w)@D(wedge)
            def lift(H):
                R=np.zeros((dim,dim),complex)
                loc={o:i for i,o in enumerate(occ)}
                for j,a in enumerate(occ):
                    for pos,b0 in enumerate(a):
                        tmp=list(a);tmp.pop(pos)
                        for row in np.flatnonzero(H[:,b0]):
                            if row in tmp: continue
                            target=tuple(sorted(tmp+[row]))
                            R[loc[target],j]+=H[row,b0]*(-1)**(pos+target.index(row))
                return R
            X,Y,Z=[lift(H) for H in (x,y,z)]
        close(X@Y-Y@X,1j*Z)
        J2=X@X+Y@Y+Z@Z
        mgf+=tr(rho@expm(t*X)).real
        for m in set(Z.diagonal().real):
            g=np.flatnonzero(Z.diagonal().real==m)
            ev,V=np.linalg.eigh(J2[np.ix_(g,g)])
            j=(np.sqrt(1+4*ev)-1)/2
            close((D(V)@(X@X)[np.ix_(g,g)]@V).diagonal(),.5*(ev-m*m))
            values=(D(V)@rho[np.ix_(g,g)]@V).diagonal().real
            for u,p in zip(j,values):
                label=(round(2*u)/2,m)
                bins[label]=bins.get(label,0)+p
    close(sum(bins.values()),1)
    close(sum(m*p for (j,m),p in bins.items()),tr(C@z))
    close(mgf,np.linalg.det(I(2*n)+C@(expm(t*x)-I(2*n))))
    assert mgf<=np.exp(t*tr(C@x).real+n*t*t)
    top=sum(p for (j,m),p in bins.items() if j==m)
    print(f'One-copy Fock check, q=2. Top probability {top:.8f}, mean defect {sum((j-m)*p for (j,m),p in bins.items()):.8f}.')
if __name__=='__main__':
    anti()
    print(' q   L   shift    projector    mean cross')
    for q,L in ((2,3),(3,4),(4,3)): perturb(q,L)
    U=np.array([unit(2) for _ in range(4)]+[I(2)])
    Q,M,A=midpoint(U,4)
    assert op(M[:2,2:])>1.e-7
    print(f'Noncommuting q=2. Mean cross norm {op(M[:2,2:]):.8f} before calibration.')
    fock(A)
    print('side   upper p      spin/N       gamma        Delta')
    for m in (4,8,12,16): quadrature(m)
    print('Synthetic finite inputs and grid quadrature. No equilibrium sampling.')
