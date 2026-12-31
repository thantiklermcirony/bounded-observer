"""Two-copy rival. Check complete projected instruments, decoder, lack of section."""
import numpy as np
from itertools import product


def adj(A):
    return A.conj().T


def ray(x):
    return np.outer(x,x.conj())/np.vdot(x,x)


def density(n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    a=x@adj(x)
    return a/a.trace()


rng=np.random.default_rng(509)
for m in range(2,6):
    d=m*m
    I=np.eye(d)
    S=I.reshape(m,m,m,m).swapaxes(0,1).reshape(d,d)
    def decode(W):
        T=W.reshape(m,m,m,m)
        return (np.trace(T,axis1=0,axis2=2)+np.trace(T,axis1=1,axis2=3))/2

    def branches(X,Y,s):
        U=(I+s*S)/2
        return U@np.kron(decode(X),decode(Y))@U

    def target(x,y,s):
        return (x*y.trace()+y*x.trace()+s*(x@y+y@x))/4

    for _ in range(25):
        X=density(d)
        Y=density(d)
        assert np.allclose(decode(X).trace(),1)
        for s in (1,-1):
            assert np.allclose(decode(branches(X,Y,s)),target(decode(X),decode(Y),s))

    rows=np.eye(m)
    z=rows[0]
    x=rows[1]
    R=[ray(z),ray(x)]
    T=[ray(z+x),ray(z-x)]
    def twin(xs):
        return sum(np.kron(p,p) for p in xs)/2
    assert np.allclose(decode(twin(R)),decode(twin(T)))
    assert np.allclose((twin(R)[1,1],twin(T)[1,1]),(0,.25))
    assert np.allclose(twin(T)@S,twin(T))
    # Repeated use with disjoint subtrees. Verify each individual history.
    labels=[density(m),density(m)]
    states=[(np.kron(r,r),r) for r in labels]
    histories=0
    for level in range(3):
        next_states=[]
        for (X,t),(Y,u),s in product(states,[(np.kron(a,a),a) for a in labels],[1,-1]):
            W,v=branches(X,Y,s),target(t,u,s)
            assert np.allclose(decode(W),v) and np.allclose(W.trace(),v.trace())
            next_states.append((W,v))
            histories+=1
        states=next_states
    # Commuting faithful code for these two labels, small independent white error.
    eps=1.e-8
    tau=np.linalg.solve((1-eps)*np.eye(2)+eps/(d+2)*np.ones((2,2)),
        np.stack([(r-eps/(d+2)*m*np.eye(m)).reshape(-1) for r in labels]))
    tau=tau.reshape(2,m,m)
    assert np.linalg.eigvalsh(tau).min()>0
    for i,r in enumerate(labels):
        w=np.ones(d+2)*eps/(d+2)
        w[d+i]+=1-eps
        assert min(w)>0 and abs(w.sum()-1)<1e-14
        assert np.allclose(decode(np.diag(w[:d]))+w[d]*tau[0]+w[d+1]*tau[1],r)
    print(f"m={m} physical levels={d}, {histories} branch tests, no affine section and commuting encoding checked")
