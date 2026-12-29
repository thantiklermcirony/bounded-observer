"""Single persistent carrier. No device input. Synthetic and rational checks."""
from fractions import Fraction as F
import numpy as np


def bounds():
    a=F(1,25)
    w=F(1,2)
    y=F(1013,1000)
    n=16384
    g=1+a+a*a/2+F(1,2600)
    G=(1+g)/2+a*a/(1-w)
    null=2**16 * G**(n//2) / y**n
    assert null < F(37,100000)
    p=F(85355339,100000000)
    assert (2*p-1)**2 < F(1,2)
    miss=(y*(1+p/(1+a)+(1-p)/(1-a))/2)**n
    assert miss < F(16,100000)
    print("Audit weight 1/2, tilt 1/25, threshold (1013/1000)^16384")
    print("32 bits overall budget. False flag upper %.10f, miss upper %.10f."%(null,miss))
    for ok,fail,bad,expected in [(6992,1200,0,True),(4096,4096,0,False),
                                  (6992,1200,50,False)]:
        score=F(26,25)**ok * F(24,25)**fail * F(1,2)**bad
        assert (score>=y**n)==expected
    return float(G)


def unitary(rng,d):
    return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]


def probe(rng,d,diagonal):
    V=unitary(rng,d)
    vals=rng.random(d)
    R=np.eye(d) if diagonal else unitary(rng,d)
    return [V @ np.diag(np.sqrt(t)) @ R.conj().T for t in (vals,1-vals)]


def pair(U,V):
    a=.04
    d=len(U[0][0])
    T=np.zeros((d*d,d*d),complex)
    for i in range(2):
        for r,K in enumerate(U[i]):
            for j in range(2):
                for s,L in enumerate(V[j]):
                    B=L@K
                    T+=(1+a*(-1)**(i*j+r+s))*np.kron(B.conj(),B)/8
            for s,L in enumerate(U[i]):
                B=L@K
                T+=(1. if s==r else .5)*np.kron(B.conj(),B)/4
    return T


def check(G):
    rng=np.random.default_rng(392)
    for d in (2,3,4,6):
        for _ in range(40):
            A=[probe(rng,d,True) for _ in range(2)]
            B=[probe(rng,d,False) for _ in range(2)]
            T=pair(A,B)
            assert np.linalg.norm(T,ord=2)**2 <= G+1e-11
    print("160 synthetic commuting pairs with unsharp effects passed the gain check.")
    Z=np.diag([1.,-1.])
    X=np.array([[0.,1.],[1.,0.]])
    I=np.eye(2)
    def sharp(s):
        return [(I+s)/2,(I-s)/2]
    T=pair([sharp(Z),sharp(X)],[sharp((Z+X)/np.sqrt(2)),sharp((Z-X)/np.sqrt(2))])
    v=I.ravel()/2
    factor=1+.02/np.sqrt(2)
    assert np.max(abs(T@v-factor*v))<1e-12 and factor**2>G
    print("Ideal noncommuting reader. Gain %.9f exceeds the joint bound %.9f."%
          (factor,np.sqrt(G)))


if __name__=='__main__':
    check(bounds())
