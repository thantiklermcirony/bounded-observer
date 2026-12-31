"""R506. Synthetic checks of the memory bounds. Run with assertions enabled."""
from itertools import product
import numpy as np

rng = np.random.default_rng(5606)

def check(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-11, atol=1e-11)

def dist(x, y):
    return np.abs(np.linalg.eigvalsh(x-y)).sum()/2

def state(d):
    v = rng.normal(size=d)
    return np.outer(v,v)/(v@v)

def law(d):
    yield from ((np.outer(v,v), 2/(d*(d+2))) for v in np.eye(d))
    for s in product((-1,1), repeat=d):
        yield np.outer(s,s)/d, d/((d+2)*2**d)

def worst(d,b):
    x = np.clip(b*(d-1)/(2*d), max(0,b-d+1), min(1,b))
    return x,(1+d*x/b)*(b-x)/(d-1+b)

def correct(A, B, rho, I):
    d = len(I)
    D = B(I)
    b = np.trace(D)
    x = np.trace(B(rho))
    C = A(rho)+(D-B(rho))/(d-1)
    Y = ((d-1)*C+d*x*D/b)/(d-1+b)
    check(Y.trace(),1)
    assert np.linalg.eigvalsh(Y).min() > -1e-11
    return C,Y

for d in range(2,7):
    I = np.eye(d)
    moment = sum(w*np.kron(P,P) for P,w in law(d))
    swap = np.eye(d*d).reshape((d,)*4).transpose(1,0,2,3).reshape(d*d,d*d)
    omega = np.outer(I,I)/d
    check(moment,(np.eye(d*d)+swap+d*omega)/(d*(d+2)))
    for b in (.001,.1,.8,1.,d/2,d-.01,float(d)):
        x,bound = worst(d,b)
        e = np.full(d,(b-x)/(d-1))
        e[0] = x
        assert e.min() >= -1e-12 and e.max() <= 1+1e-12
        rho = np.diag(I[0])
        _,T = correct(lambda p: np.diag((1-e)*p.diagonal()),
                      lambda p: np.diag(e*p.diagonal()),rho,I)
        check(dist(rho,T),bound)
        assert bound <= min(1,(d+1)**2*b/(4*d*(d-1+b)))+1e-12
print("Five fourth-moment identities and 35 attaining examples passed.")

def H(X):
    v = X.diagonal()
    return (np.diag(2*v+np.roll(v,1))-X)/2

def T0(X):
    return 1.5*np.diag(X.diagonal())-.5*X

I = np.eye(3)
V = np.array([[1.,-.5,-.5],[0,np.sqrt(3)/2,-np.sqrt(3)/2]])
K = [np.kron(np.diag(v),I) for v in V]
omega = np.outer(I,I)/3
def active(Y):
    return np.einsum("ikjk->ij",Y.reshape(3,3,3,3))

for alpha in (.001,.1,.5,1.):
    def F(Y):
        return (1-alpha)*sum(k@Y@k.T for k in K)+alpha*np.kron(H(active(Y)),I/3)
    def A(X):
        return (1-alpha)*T0(X)+alpha*H(X)/3
    def B(X):
        return 2*alpha*H(X)/3
    J = 3*F(omega)
    assert np.linalg.eigvalsh(J).min() >= -1e-12
    success = sum(w*np.trace(np.kron(I,P)@F(np.kron(I/3,P))) for P,w in law(3))
    check(1-success,2*alpha/3)
    for P,w in law(3):
        out = active(F(np.kron(P,I/3)))
        check(out,A(P)+B(P))
        check(np.trace(P@out),1-alpha/2 if w > .1 else 0)
    for _ in range(32):
        Y = F(state(9))
        check(Y.trace(),1)
        assert np.linalg.eigvalsh(Y).min() >= -1e-12
        rho = state(3)
        C,T = correct(A,B,rho,I)
        check(C,np.einsum("ikjl,kl->ij",J.reshape((3,)*4),rho))
        assert dist(A(rho)+B(rho),T) <= worst(3,2*alpha)[1]+1e-12
print("Four noisy memory laws, 128 entangled-input and 128 Choi checks passed.")

for _ in range(128):
    L = np.linalg.qr(rng.normal(size=(12,3)))[0].reshape(4,3,3)
    def apply(P):
        return sum(k@P@k.T for k in L)
    f,g = [np.mean([np.sum(L[:,(i+s)%3,i]**2) for i in range(3)]) for s in (1,-1)]
    ret = np.mean([np.trace(P@apply(P)) for P,w in law(3) if w < .1])
    expected = np.sum(np.trace(L,axis1=1,axis2=2)**2)
    expected += sum(np.sum((L[:,i,j]+L[:,j,i])**2) for i in range(3) for j in range(i))
    check(ret,expected/9)
    assert ret+1e-12 >= (np.sqrt(f)-np.sqrt(g))**2/3
    alpha = rng.random()
    error = max(dist(apply(P),(1-alpha)*T0(P)+alpha*H(P)) for P,w in law(3))
    assert error >= alpha/(10+4*np.sqrt(3))-1e-12
print("128 channel comparisons on the seven witness rays passed.")
