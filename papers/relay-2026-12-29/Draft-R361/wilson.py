"""Corner-normalized spin model on joins of two cycles. NumPy only."""
from itertools import product
from math import pi, sqrt
import numpy as np

I=np.eye(2,dtype=complex)
X,Y,Z=I[::-1],np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])
sig=np.array([X,Y,Z])
rng=np.random.default_rng(361)


def network(a,b):
    n=a+b
    q=np.zeros((n,n))
    for i,j in product(range(a),range(b)):
        tet=[i,(i+1)%a,a+j,a+(j+1)%b]
        for u,v in product(tet,repeat=2):
            if u!=v:
                q[u,v]+=1
    d=(q>0).sum(1)
    c=2*d-4
    assert np.all(q.sum(1)==3*c)
    P=q/(3*c[:,None])
    A=np.sqrt(P*P.T)
    eta=np.diag(A@A)
    assert max(eta)<=.25+1.e-12
    T=np.zeros((4*n,4*n),complex)
    K=np.zeros_like(T)
    for i,j in zip(*np.nonzero(np.triu(A,1))):
        u=rng.normal(size=3)
        U=np.tensordot(u/np.linalg.norm(u),sig,axes=1)
        v=rng.normal(size=4)
        V=(v[0]*I+1j*np.tensordot(v[1:],sig,axes=1))/np.linalg.norm(v)
        for table,part in [(T,-np.kron(Z,V)),(K,-1j*np.kron(X,U@V))]:
            table[4*i:4*i+4,4*j:4*j+4]=A[i,j]*part
    return d,eta,T+T.conj().T+np.kron(np.eye(n),np.kron(Z,I)), K+K.conj().T


def read(A):
    return np.diag(A).real.reshape(-1,4).mean(1)


def experiment(a,b):
    d,eta,T,K=network(a,b)
    maxrel=0.
    certificates=0
    for w in (.5,.7,1.,1.4):
        H=w*T+K
        h=2*w+1
        E,V=np.linalg.eigh(H)
        assert max(abs(E))<=h+1.e-10
        m=read((V*abs(E))@V.conj().T)
        m2=read(H@H)
        assert np.allclose(m2,w*w+(1+w*w)*eta,rtol=0,atol=1.e-11)
        assert min(m)>=w-1.e-10 and max(m*m-m2)<1.e-10
        assert max(m)<=w*sqrt(1+(1+w**-2)/4)+1.e-10
        if d.std()==0:
            continue
        scale=(d-d.mean())/d.var()
        slope=abs((scale*m).mean())
        maxrel=max(maxrel,slope/m.mean())
        assert slope/m.mean()<=m.std()/m.mean()/d.std()+1.e-10
        u=sqrt(1+(1+w**-2)*max(eta))
        lim=(u-1)/(2*sqrt(u)*d.std())
        assert slope/m.mean()<=lim+1.e-10
        if lim<1/(d.mean()-2):
            assert (scale*(-m)).mean()+m.mean()/(d.mean()-2)>0
            certificates+=1
        # Chebyshev recurrence. Walk polynomial tested separately from diagonalization.
        J=2*(H@H)/(h*h)-np.eye(len(H))
        last,cur=np.eye(len(H)),J
        approx=np.full(len(d),2*h/pi)
        for r in range(1,33):
            approx+=4*h/pi*(-1)**(r+1)/(4*r*r-1)*read(cur)
            err=2*h/pi/(2*r+1)
            assert max(abs(approx-m))<err+1.e-9
            assert abs((scale*(approx-m)).mean())<=err/d.std()+1.e-9
            last,cur=cur,2*J@cur-last
    print(f"cycles {a} + {b}, max two-step return {max(eta):.6f}, sufficient signs {certificates}, max relative slope {maxrel:.6f}")


if __name__=='__main__':
    for a,b in [(3,4),(4,7),(5,9),(4,13),(6,16),(9,17)]:
        experiment(a,b)
    print("24 spin operators, 768 polynomial bounds. Random edge frames, no fitted physical parameters.")
