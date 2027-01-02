"""R569. Direct small-system checks of Decay.md, with no equilibrium sampling."""
from itertools import combinations
import numpy as np
from scipy.linalg import expm
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(56973)
dag=lambda a:a.conj().T
op=lambda a:np.linalg.norm(a,2)
def close(x,y,tol=3e-10):
    err=np.linalg.norm(x-y)
    assert err<=tol,err
def herm(q):
    a=(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))/np.sqrt(q)
    return (a+dag(a))/2
def path(U):
    q=len(U[0])
    Y=[v@dag(w) for v in U for w in U]
    W=sum(np.kron(v,v.conj()) for v in Y)/25
    X=sum(np.kron(v,v.conj()) for v in U)/5
    close(W,X@dag(X))
    close(W,dag(W))
    close(W@np.eye(q).ravel(),np.eye(q).ravel())
    return W
def ring(U):
    return .5*sum(np.linalg.norm(U[i]@dag(U[j])@U[k]-U[k]@dag(U[j])@U[i])**2
                  for i,j,k in combinations(range(5),3))
def check(U,W,n):
    q=len(U[0])
    V=[v@dag(U[-1]) for v in U]
    S=ring(U)
    xx=np.eye(q*q)-W
    for t in V+[herm(q)]:
        energy=np.vdot(t.ravel(),xx@t.ravel()).real
        eff=sum(np.linalg.norm(a@dag(b)@t-t@a@dag(b))**2 for a,b in combinations(V,2))/25
        close(energy,eff)
    for t in V:
        e=np.vdot(t.ravel(),xx@t.ravel()).real
        assert e<=16*S/25+1e-11
    powW=np.linalg.matrix_power(W,n)
    rho=powW.reshape(q,q,q,q).transpose(0,2,1,3).reshape(q*q,q*q)/q
    ref=np.eye(q*q)/q**2
    assert np.linalg.eigvalsh(rho).min()>-2.e-10
    close(np.trace(rho.reshape(q,q,q,q),axis1=0,axis2=2),np.eye(q)/q)
    close(np.trace(rho.reshape(q,q,q,q),axis1=1,axis2=3),np.eye(q)/q)
    x,y=herm(q),herm(q)
    close(np.trace(rho@np.kron(dag(x),y.T)),np.vdot(x.ravel(),powW@y.ravel())/q)
    D=np.kron(x,np.eye(q))-np.kron(np.eye(q),x.T)
    close(np.trace(rho@dag(D)@D),2*np.vdot(x.ravel(),(np.eye(q*q)-powW)@x.ravel()).real/q)
    lam=np.linalg.eigvalsh(W)[:-1]
    close(np.linalg.norm(rho-ref)**2,sum(lam**(2*n))/q**2,1e-8)
    d=.5*sum(abs(np.linalg.eigvalsh(rho-ref)))
    assert d<=q/2*lam[-1]**n+1.e-9
    x=V[0]; var=1-abs(np.trace(x)/q)**2
    e=np.vdot(x.ravel(),xx@x.ravel()).real/q
    assert d>=.5*var*(1-e/var)**n-1.e-9
    return rho
def slow(H,Z):
    q=Z.shape[1];L=np.zeros((q,q))
    for a,b in combinations(range(q),2):
        z=Z[:,a]*Z[:,b].conj();h=H[:,a,b]
        R=np.stack([np.ones(5),z],axis=1)
        proj=h-R@np.linalg.lstsq(R,h,rcond=None)[0]
        rate=.4*np.linalg.norm(proj)**2
        # Direct ten-edge least-squares derivation, independent of the five-slot projection.
        t=np.array([z[i]*z[j].conj()-1 for i,j in combinations(range(5),2)])
        y=np.array([h[i]-z[i]*z[j].conj()*h[j] for i,j in combinations(range(5),2)])
        close(rate,2/25*np.linalg.norm(y-t*(np.vdot(t,y)/np.vdot(t,t)))**2)
        L[a,b]=L[b,a]=-rate
        L[a,a]+=rate;L[b,b]+=rate
    return L
def test(q):
    angles=rng.uniform(0,2*np.pi,size=(5,q))
    Z=np.exp(1j*angles);H=np.stack([herm(q) for i in range(5)])
    L=slow(H,Z)
    r=np.linalg.eigvalsh(L)[1:]
    assert r[0]>0
    D=[np.diag(z) for z in Z]
    commute=path(D)
    assert np.count_nonzero(abs(np.linalg.eigvalsh(commute)-1)<1e-10)==q
    # A common infinitesimal frame rotation has no projected energy.
    A=herm(q);B=herm(q)
    gauge=np.stack([A+d@B@dag(d) for d in D])
    close(slow(gauge,Z),np.zeros((q,q)))
    close(slow(H+gauge,Z),L)
    t=.58
    S=np.zeros_like(commute)
    J=np.arange(q)*(q+1)
    S[np.ix_(J,J)]=expm(-t*L)
    print('size',q,'predicted gap coefficient',f'{r[0]:.7f}')
    print('delta    gap/delta²    max rate error    channel op error')
    for delta in (.05,.01,.002,.0004):
        U=[expm(1j*delta*h)@d for h,d in zip(H,D)]
        W=path(U)
        check(U,W,13)
        n=round(t/delta**2)
        P=np.linalg.matrix_power(W,n)
        eig=(1-np.linalg.eigvalsh(W)[-2:-q-1:-1])/delta**2
        err=max(abs(eig-r))
        op_err=op(P-S)
        print(f'{delta:.4f}   {eig[0]:11.7f}   {err:14.7f}   {op_err:14.7f}')
    assert err<.005 and op_err<.005
def tube(q=24):
    # An exactly soluble tube straddling two independent target images.
    k=q//3; J=np.eye(q,dtype=complex)[:,:k]
    Z=np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0]
    J,K,L=np.split(Z,3,axis=1)
    A=K@dag(J)+J@dag(K);B=L@dag(J)+J@dag(L)
    H=herm(q);Y=herm(q)
    s=np.repeat([1,1,-1,-1],k);t=np.repeat([1,-1,1,-1],k)
    print('tube perturbation     Gram error       RMS A        RMS B')
    for eps in [0.,.001,.01,.05]:
        X=A+eps*H;V=B+eps*Y
        M=np.hstack([J,X@J,V@J])
        gram=op(dag(M)@M-np.eye(3*k))
        U,_,W=np.linalg.svd(M,full_matrices=False)
        polar=U@W
        Q=np.vstack([np.hstack([np.eye(k),a*np.eye(k),b*np.eye(k)])
                     for a,b in [(1,1),(1,-1),(-1,1),(-1,-1)]])/2
        app=Q@dag(polar)
        close(dag(app)@app,np.eye(q))
        e=np.linalg.norm((s[:,None]*app-app@X)@J)/np.sqrt(k)
        f=np.linalg.norm((t[:,None]*app-app@V)@J)/np.sqrt(k)
        assert max(e,f)<=2*gram+1.e-12
        print(f'{eps:17.4f} {gram:14.7f} {e:11.7f} {f:11.7f}')
for q in [3,5,8]:test(q)
tube()
print('Controls use deterministic perturbation scales and synthetic finite inputs.')
