"""GateBands.md. Finite midpoint and phase-integration controls."""
import sys
sys.dont_write_bytecode=True
from hand import b,h,I,D,J,angles,midpoint,np,op,close,tr,expm,product
rng=np.random.default_rng(57091)
def endpoints(r,delta=0.):
    a=-1+(4*np.arange(1,r+1)-3)/(2*r)+delta
    return np.stack((a,a+1/r),axis=1)
def projectors(V,intervals):
    q=len(V)
    W=np.kron(V,V.conj())
    X=(W+D(W))/2
    lam,U=np.linalg.eigh(X)
    Ps=[]
    for a,b0 in intervals:
        Z=U[:,(lam>=a)&(lam<=b0)]
        P=Z@D(Z)
        close(P@I(q).ravel(),0.)
        close(P@X,X@P)
        Ps.append(P)
    A=sum(Ps)
    close(A@A,A)
    return X,lam,Ps
def partial(A,P):
    # P need not commute with any block of A.
    n=len(P)
    H=np.einsum('ab,ibja->ij',P,A.reshape(4,n,4,n))
    close(H,D(H))
    for i in (0,2):
        for j in (0,2):
            U=H[i:i+2,j:j+2]
            close(U,J@U.conj()@D(J))
        close(H[i:i+2,i:i+2],I(2)*H[i,i])
    return H
def finite(q=8,r=8):
    M=2**int(np.ceil(3*np.log2(q)))
    shifts=(np.arange(M)-(M-1)/2)/(8*r*q*M)
    # Deliberately choose a commuting list covering all eight bands at small q.
    for _ in range(4096):
        z=rng.uniform(-np.pi,np.pi,q)
        # One pair starts exactly on the first unshifted lower boundary.
        z[0]=0.;z[1]=np.arccos(endpoints(r)[0,0])
        lam0=np.cos(z[:,None]-z).ravel()
        if all(any((lam0>=a+.002)&(lam0<=b0-.002)) for a,b0 in endpoints(r)):break
    else:raise AssertionError('phase coverage')
    U0=np.array([np.diag(np.exp(1j*z))]+[
        np.diag(np.exp(1j*rng.uniform(-np.pi,np.pi,q))) for _ in range(3)]+[I(q)])
    Y=rng.normal(size=U0.shape)+1j*rng.normal(size=U0.shape)
    Y=(Y+D(Y))/(2*np.sqrt(q));Y[-1]=0
    U=np.array([expm(1j*2.e-5*y)@v for y,v in zip(Y,U0)])
    W=np.kron(U[0],U[0].conj())
    vals=np.linalg.eigvalsh((W+D(W))/2)
    dist=abs(vals[:,None,None]-endpoints(r).ravel()[None,:,None]-shifts)
    hit=dist<=q**-4
    assert hit.sum(axis=-1).max()<=1+32*r
    bad=hit.any(axis=(0,1))
    assert bad.sum()<=2*r*q*q*(1+32*r)
    assert 0<bad.sum()<M
    shift=shifts[-1] # Fixed public test value, independent of both spectra.
    intervals=endpoints(r,shift)
    X0,x0,P0=projectors(U0[0],intervals)
    X,x,P=projectors(U[0],intervals)
    guard=abs(x[:,None]-intervals.ravel()).min()
    assert guard>q**-4 and op(X-X0)<q**-4/2
    Q0,_,A0=midpoint(U0,3)
    Q,_,A=midpoint(U,3)
    err=op(Q-Q0)
    cross=drift=0.
    counts=[]
    for p,p0 in zip(P,P0):
        n=round(tr(p).real); counts.append(n)
        assert n>0
        close(tr(p0),n)
        close(p.diagonal().reshape(q,q),p.diagonal().reshape(q,q).T)
        assert np.linalg.norm(p-p0)<=q**4*np.linalg.norm(X-X0)+1.e-10
        # The actual spectral projector still cancels the commuting cross.
        h0=partial(A0,p)/n
        close(h0[:2,2:],0.)
        close(tr(h0),2.)
        ht=partial(A,p)/n
        assert op(ht-h0)<=err+1.e-10
        close(np.linalg.eigvalsh(ht)[::2],np.linalg.eigvalsh(ht)[1::2])
        cross=max(cross,op(ht[:2,2:]))
        drift=max(drift,abs(tr(ht)-2))
    print(f'Synthetic q={q}, L=3, ranks',*counts)
    print(f'Guard {guard:.3e}, threshold {q**-4:.3e}, shifts inside threshold {bad.sum()}/{M}')
    print(f'Max normalized cross {cross:.3e}, trace defect {drift:.3e}, midpoint distance {err:.3e}')

def integrate(a,b0,m=8):
    # Gauss-Legendre in the first angle (both signs), periodic grid on the rest.
    x,w=np.polynomial.legendre.leggauss(6)
    lo,hi=np.arccos([b0,a])
    nodes=(hi+lo)/2+(hi-lo)*x/2
    phase=np.exp(2j*np.pi*np.arange(m)/m)
    sl=np.array(list(product(phase,repeat=3)))
    H=np.zeros((4,4),complex)
    for t,weight in zip(nodes,w):
        z=np.ones((len(sl),5),complex)
        z[:,0]=np.exp(1j*t);z[:,1:4]=sl
        z=np.vstack((z,z.conj()))
        y=abs(z.sum(axis=1))**2
        u=2+2*np.cos(t)
        close(y.mean(),u+3)
        close((y*y).mean(),u*u+12*u+15)
        B,C,T=angles(z)
        lam,U=np.linalg.eigh(T)
        V=U[:,[0,1,4,5],4:]
        A=V@D(V)
        bound=b*h/(h*h-y)
        assert np.all(np.linalg.eigvalsh(A[:,:2,:2])[:,-1]<=bound+1.e-10)
        assert np.all(np.linalg.eigvalsh(I(2)-A[:,2:,2:])[:,-1]<=bound+1.e-10)
        H+=weight*A.mean(axis=0)/2
    p=H[0,0].real
    close(H,np.diag([p,p,1-p,1-p]))
    assert 0<p<102913/523181
    return (hi-lo)/np.pi,p

if __name__=='__main__':
    finite()
    print('band    Haar mass   upper p     spin per paired color')
    for j,(a,b0) in enumerate(endpoints(8),1):
        c,p=integrate(a,b0)
        print(f'{j:4}    {c:.7f}   {p:.7f}   {(.5-p):.7f}')
    print('Constructed finite matrices and conditional quadrature only.')
