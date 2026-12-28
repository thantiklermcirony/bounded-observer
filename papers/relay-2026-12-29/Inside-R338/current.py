"""R338. Compare a finite seam coupling with the projected harmonic response.
Uses R336 meshes and the lift convention of its twist.py. No empirical data.
"""
import numpy as np
from numpy.linalg import norm,eigh,eigvalsh
from meshes import complex_data
rng=np.random.default_rng(338)
J=np.array([[0,-1],[1,0]])
def close(A,B,tol=1.e-10):assert norm(A-B)<tol,norm(A-B)
def square(L):
    a,b=L.shape
    return np.block([[np.zeros((b,b)),L.conj().T],[L,np.zeros((a,a))]])
def pulse(A,t):
    lam,V=eigh(A)
    return (V*np.exp(-1j*t*lam))@V.conj().T
def test(kind,n,balance):
    P,Q,B,D,ef,tri=complex_data(kind,n)
    na,i,j,W=P
    nb,_,_,dual=Q
    ne=len(i)
    c=np.exp(.35*rng.normal(size=ne))
    m=np.exp(.35*rng.normal(size=na))
    r=np.exp(.35*rng.normal(size=nb))
    phi=np.linalg.lstsq(np.sqrt(c[:,None])*B,-np.sqrt(c[:,None])*W,rcond=None)[0]
    H=W+B@phi
    G=H.T@(c[:,None]*H)
    g,V=eigh(G)
    S=(V*np.sqrt(g))@V.T
    if balance:r*=m.sum()/(r.sum()*np.linalg.det(G))
    R=np.sqrt(m.sum()/(r.sum()*np.linalg.det(G)))
    close(D.T@H,np.zeros((nb,2)))
    close(B.T@(c[:,None]*H),np.zeros((na,2)))
    close(H.T@dual,W.T@dual)
    sign=(W.T@dual)[1,0]
    close(W.T@dual,sign*J)
    assert abs(sign)==1
    Z=np.zeros((na+nb+ne,4),complex)
    Z[:na,0]=np.sqrt(m/m.sum())
    Z[na:na+nb,1]=sign*np.sqrt(r/r.sum())
    Z[-ne:,2:]=1j*np.sqrt(c[:,None])*H@np.linalg.inv(S)
    close(Z.conj().T@Z,np.eye(4))
    L=np.column_stack((np.sqrt(c[:,None]/m)*B,D/np.sqrt(c[:,None]*r)))
    H0=square(L)
    close(H0@Z,np.zeros_like(Z))
    lam=np.sort(abs(eigvalsh(H0)))
    gap=lam[4]
    assert gap>1e-3 and lam[3]<1e-10
    paths={(u,v):w for u,v,w in zip(i,j,W)}
    paths.update({(v,u):-w for (u,v),w in list(paths.items())})
    words=np.zeros(L.shape+(2,))
    words[np.arange(ne),j]=W
    for f,(u,v,w) in enumerate(tri):
        lifts={u:np.zeros(2),v:paths[u,v],w:paths[u,w]}
        for e in ef[f]:
            close(lifts[j[e]]-lifts[i[e]],W[e])
            words[e,na+f]=-lifts[i[e]]
    close((D[:,:,None]*words[:,na:]).sum(axis=1),dual)
    curves=[]
    for xi in np.array([[1.,0],[0,1],[1,-.6]]):
        a=S@xi/np.sqrt(m.sum())
        target=square(np.column_stack((a,R*J@a)))
        w=words@xi
        B1=square(1j*L*w)
        close(Z.conj().T@B1@Z,target)
        gauge=rng.normal(size=len(H0))
        close(Z.conj().T@(B1+1j*(gauge[:,None]-gauge)*H0)@Z,target)
        C=norm(L*w**2)/2
        op=norm(B1,2)
        t=.6/(max(1,R)*norm(a))
        U=pulse(target,t)
        p=abs(U.trace()/4)**2
        r2=abs((U@U).trace()/4)**2
        d=abs(np.sqrt(r2)-2*p+1)
        a1,a2=np.arccos(np.clip(np.sqrt(p)+np.array([1,-1])*np.sqrt(d/2),-1,1))
        truth=np.sort([norm(a)*t,R*norm(a)*t])
        close(np.array([a1,a2]),truth,1.e-6)
        F=np.cos((a1-a2)/2)**2
        close(np.array(d),np.array(2*np.sin((a1+a2)/2)**2*(1-F)))
        errors=[]
        for eps in (.04,.01,.0025):
            X=L*np.exp(1j*eps*w)
            close(X[:,:na].conj().T@X[:,na:],np.zeros((na,nb)))
            Ht=square(X)
            eta=eps*op+eps**2*C
            bound=2*eta/gap+t*(C*eps+2*eta**2/gap/eps)
            actual=norm(pulse(Ht,t/eps)@Z-Z@U,2)
            assert actual<bound and (not errors or actual<errors[-1])
            errors.append(actual)
        curves.append(errors)
    return R,np.max(curves,axis=0),F
print("network  n  tuned     R         max vector error at eps=.04, .01, .0025    guarantee")
for kind in ('even','flipped','refined'):
    for tune in (False,True):
        R,errors,F=test(kind,3,tune)
        print('%-8s 3  %-5s  %.6f      %.7f  %.7f  %.7f             %.7f'%(kind,str(tune),R,*errors,F))
print("18 projected generators, 54 exact finite propagator comparisons passed.")
print("Gauge invariance, face cancellation and two-wait recovery checked in all three directions.")
