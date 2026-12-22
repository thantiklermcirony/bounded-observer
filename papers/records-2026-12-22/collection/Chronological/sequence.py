"""Independent finite-dimensional stress tests for the ordered gate bound."""
import numpy as np
from math import sqrt,exp
from itertools import product
from numpy.polynomial.hermite_e import hermegauss

rng=np.random.default_rng(20261221)
def adj(X):return X.conj().T
def random_matrix(d):
    return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
def herm(d):
    m=random_matrix(d)
    return (m+adj(m))/sqrt(4*d)
def change(H,X):return -1j*(H@X-X@H)
def L(H,X):return change(H,change(H,X))*.5
def gate(X,H,t=1.,u=0.):
    e,V=np.linalg.eigh(H)
    dif=e[:,None]-e[None,:]
    return V@((adj(V)@X@V)*np.exp(-.5*t*dif**2-1j*t*u*dif))@adj(V)
def trace(X):return np.trace(X).real
def sq(X):return np.vdot(X,X).real
def val(X,a):return X@np.linalg.inv(X+a*np.eye(len(X)))
def rate(X,H,b):
    R=np.linalg.inv(X+b*np.eye(len(X)))
    return b*R@L(H,X)@R
def structural():
    worst=0
    largest=0
    fd=0
    for d in (2,3,4,5,7,9):
        for _ in range(24):
            H=herm(d)
            rank=rng.integers(1,d)
            r=10.**rng.uniform(-4,-.1)
            x=np.r_[rng.uniform(1,4,rank),r*rng.uniform(0,1,d-rank)]
            x/=x.sum()
            P=min(x[:rank])
            Q=P*r
            a=sqrt(P*Q)
            U=np.linalg.qr(random_matrix(d))[0]
            X=U@np.diag(x)@adj(U)
            F=val(X,a)
            R=np.linalg.inv(X+a*np.eye(d))
            C=change(H,X)
            rem=rate(X,H,a)-L(H,F)
            assert np.linalg.eigvalsh(rem).min()>-1.e-8
            gap=rem-a*R@C@R@C@R
            worst=max(worst,sqrt(sq(gap))/max(1.,sqrt(sq(rem))))
            power=sq(change(H,F))
            rhs=r*(8*trace(rate(X,H,P))+16*trace(rate(X,H,Q)))
            assert power<=rhs+1.e-7
            largest=max(largest,power/rhs)
            # Centered derivative check with a step chosen for spectral conditioning.
            dt=1.e-4*a
            slope=(val(X+dt*L(H,X),a)-val(X-dt*L(H,X),a))/(2*dt)
            fd=max(fd,sqrt(sq(slope-rate(X,H,a)))/max(1.,sqrt(sq(rate(X,H,a)))))
    assert worst<2.e-9 and fd<1.e-6
    print('144 spectra: resolvent identity, positive remainder, trace rates, spectral comparison passed.')
    print('Identity defect < 2e-9, derivative defect < 1e-6, largest sampled ratio %.7f'%largest)
def trials():
    for d in [2,3,4,5,6,8]:
        closest=1.
        for _ in range(40):
            v=random_matrix(d)[:,0]
            X=Y=np.outer(v,v.conj())/np.vdot(v,v)
            S=0.
            for j in range(12):
                h=herm(d)*10**rng.uniform(-2.,.3)
                u=rng.normal()*4
                X=gate(X,h)
                Y=gate(Y,h,u=u)
                S+=u*u/4
            D=np.abs(np.linalg.eigvalsh(X-Y)).sum()/2
            err=(1-D)/2
            closest=min(closest,err)
            assert err>=(1/(1024*d*(1+S)+d))**(d//2)/32
            if d==2:assert D*D<=S/(1+S)+1.e-10
            assert trace(X@Y)<=4*err+1.e-10
        print('dimension %d, 40 sequences, lowest sampled error %.7f'%(d,closest))
def shared():
    d=3
    H=[herm(3)*.45,herm(3)*.4]
    X=np.diag([1.,0.,0.])
    m=[1.,-.3]
    sig=[.8,.65]
    corr=[.7,-.5]
    nodes,w=hermegauss(20)
    w/=w.sum()
    def compare(sign):
        aux=np.zeros((d,d),complex)
        for i,x in enumerate(nodes):
            Y=X
            for j in range(2):Y=gate(Y,H[j]*sig[j],u=(sign*m[j]+corr[j]*x)/sig[j])
            aux+=w[i]*Y
        # Direct two-dimensional integral with the full correlated covariance.
        C=np.linalg.cholesky(np.diag(np.square(sig))+np.outer(corr,corr))
        alt=np.zeros_like(aux)
        for i,j in product(range(len(w)),repeat=2):
            x=C@np.array([nodes[i],nodes[j]])+sign*np.array(m)
            Y=X
            for h,a in zip(H,x):
                lam,V=np.linalg.eigh(h)
                U=V@np.diag(np.exp(-1j*lam*a))@adj(V)
                Y=U@Y@adj(U)
            alt+=w[i]*w[j]*Y
        assert np.max(np.abs(alt-aux))<1.e-10
    compare(-1)
    compare(1)
    print('Correlated Gaussian split versus direct average for both signs passed.')
if __name__=='__main__':
    structural()
    trials()
    shared()
