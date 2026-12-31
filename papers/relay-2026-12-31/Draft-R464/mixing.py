"""R464. Exact acoustic agreement and incompatible microscopic axes."""
import numpy as np
from finite import S, PARITY, examples
from erasure import centered,close,rank,columns

I=np.eye(2)
X=I[::-1].copy()
Z=np.diag([1.,-1.])
h,b=1/200,1/100
H,K=h*Z,h*X
U=np.vstack((S,[2,0,0]))
base=examples()["scalar"]
seven=base+PARITY[:,None,None]*H
eight=np.concatenate([seven,[b*I+K]])
eight[np.where((S==[1,0,0]).all(axis=1))[0][0]]-=4*(b*I+K)
rng=np.random.default_rng(4645)

def combine(a,A):
    return np.einsum('s,sij->ij',a,A)

def M(A,k):
    return combine(4*np.sin(U[:len(A)]@k/2)**2,A)

def Q(A,k):
    return combine((U[:len(A)]@k)**2,A)

def bracket(A,B):
    return A@B-B@A

def op(A):
    return np.linalg.norm(A,2)

def spectral(M,f):
    val,O=np.linalg.eigh(M)
    return (O*f(np.maximum(val,0)))@O.T

def response(A):
    return spectral(A,lambda x:np.cos(np.sqrt(x)))

def separated(A):
    _,O=np.linalg.eigh(centered(A[-1]))
    for W in A:
        R=np.linalg.qr(rng.normal(size=(2,2)))[0]
        B=R@spectral(W,np.sqrt)
        close(B.T@B,W)
        Y=B@O
        lengths=np.linalg.norm(Y,axis=0)
        Os=Y/lengths
        close(Os.T@Os,I)
        close(Os.T@B@O,np.diag(lengths))

def run():
    for A in (seven,eight):
        B=U[:len(A)]
        n=rank([(s[:,None]*s).ravel() for s in B])
        assert n==6
        assert np.linalg.eigvalsh(A).min()>0
        bound=4*np.linalg.eigvalsh(A)[:,-1].sum()
        assert bound<np.pi**2
        print("steps",len(A),"rank",n,"min stiffness %.7f"%np.linalg.eigvalsh(A).min(),
              "frequency ceiling %.7f"%np.sqrt(bound))
    separated(seven)
    k=np.pi*np.ones(3)
    l=np.pi*np.array([1.,0.,0.])
    a,c=M(eight,k),M(eight,l)
    close(centered(a),16*(H-K))
    close(centered(c),-16*K)
    close(bracket(a,c),-256*bracket(H,K))
    close(op(bracket(a,c)),.0128)
    print("symbol commutator %.9f"%op(bracket(a,c)))
    f,g=response(a),response(c)
    assert op(bracket(f,g))>1.e-4
    print("response commutator %.9f"%op(bracket(f,g)))
    J=np.array([[1.,.75],[.25,1.4]])
    inv=np.linalg.inv(J.T@J)
    aa,cc=J.T@a@J,J.T@c@J
    close(aa@inv@cc-cc@inv@aa,J.T@bracket(a,c)@J)
    for _ in range(500):
        p,q=rng.uniform(-np.pi,np.pi,(2,3))
        close(Q(base,p),Q(eight,p))
        close(M(eight,p)-M(seven,p),-16*np.sin(p[0]/2)**4*eight[-1])
        close(bracket(M(seven,p),M(seven,q)),0.)
        R=rng.normal(size=seven.shape)
        A=seven+.0001*(R+R.transpose(0,2,1))
        alpha=36*max(map(op,columns(A)))
        a,c=M(A,p),M(A,q)
        th=2*alpha*(op(a)+op(c)+alpha)
        assert op(bracket(a,c))<=th+1.e-10
        assert op(bracket(response(a),response(c)))<=np.sqrt(2)*th/4+1.e-10
    print("500 acoustic identities, quartic corrections, seven-step commutators and error bounds")

if __name__=="__main__":
    run()
