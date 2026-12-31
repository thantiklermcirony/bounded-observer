"""Explicit matrices for the coherent-programme counterexample."""
import numpy as np

Z = np.diag([1., -1.])
X = np.array([[0., 1.], [1., 0.]])
N = [Z, -.5*Z+np.sqrt(3)/2*X, -.5*Z-np.sqrt(3)/2*X]
q, t, r = np.eye(3)
def proj(v):
    return np.outer(v, v)
def sign(A):
    eig, U = np.linalg.eigh(A)
    return (U*np.where(eig < -1e-10, -1., 1.)) @ U.T
def calc(mu, x):
    a = 1-mu
    assert x < min(1., mu/a)
    vs = [np.sqrt(1-x)*q+s*np.sqrt(x)*t for s in (1, -1)]
    A = .5*a*(proj(vs[0])+proj(vs[1]))
    B = a*x*proj(t)+(mu-a*x)*proj(r)
    e = .5*(1-np.abs(np.linalg.eigvalsh(A-B)).sum())
    assert abs(e-a*x)<1e-12
    M = [np.kron(Z, np.eye(3))]
    for v,n in zip(vs,N[1:]):
        P = proj(np.kron([1.,0.],v))
        Q = np.eye(6)-P
        M.append(sign(Q @ np.kron(n,proj(t)+proj(r)) @ Q-P))
    for m in M:
        assert np.max(np.abs(m@m-np.eye(6))) < 1e-11
    for v,i in zip(vs,[1,2]):
        y = np.kron([1.,0.],v)
        assert abs(2*y@(M[0]-M[i])@y-4)<1e-11
    def bell(w):
        return .5*np.sqrt(3)*sum(np.trace(m@np.kron(n,proj(w))) for m,n in zip(M,N))
    assert abs(bell(r)-3*np.sqrt(3))<1e-11
    delta = a*x*(3*np.sqrt(3)-bell(t))
    b = .5*(x/2+np.sqrt(4*(1-x)+x*x/4))
    assert abs(delta-2*np.sqrt(3)*a*x*(1-b))<1e-11
    return e,delta
if __name__ == '__main__':
    print('mu      x       error         deficit   error/sqrt(deficit)  limit')
    for mu in (.2,.5,.8):
        for x in (.1,.01,.001,.0001):
            e,d = calc(mu,x)
            print(f'{mu:.1f}  {x:.4f}  {e:.6f}   {d:.7e}      {e/np.sqrt(d):.7f}     {np.sqrt(2*(1-mu)/np.sqrt(3)):.7f}')
