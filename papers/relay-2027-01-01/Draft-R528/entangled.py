"""Check the asymmetric programme bound and blind-reader interval."""
import numpy as np
from scipy.optimize import minimize_scalar
from numpy.linalg import eigh, norm, svd
rng = np.random.default_rng(110328)
r = np.sqrt(3.)
def random_array(*shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)
def adj(x):
    return x.conj().T
def sign(x):
    d,u = eigh(x)
    return (u*np.where(d>=0,1.,-1.))@adj(u)
def tnorm(x):
    return svd(x,compute_uv=False).sum()
def HS(x):
    return norm(x)**2
def cap(d):
    return d+.25*(3*r+d+2.*np.sqrt(2.+2.*np.sqrt(1.-d*d/4.)))
def realized(c):
    return 2*np.sqrt(1-c*c)+.25*(3*r+2*np.sqrt(1-c*c)+2*np.sqrt(2+2*c))
def check(m,n,mu,blind):
    a = 1-mu
    V = random_array(m,n)
    V *= np.sqrt(a)/norm(V)
    W = V.copy() if blind else random_array(m,n)
    W *= np.sqrt(mu)/norm(W)
    X = np.kron(np.eye(2),W)
    M = []
    for i in range(3):
        x = random_array(2*m,2*m)
        M.append(sign(x+adj(x)))
    C = [sign(adj(X)@(M[(i-1)%3]-M[(i+1)%3])@X) for i in range(3)]
    L = [C[(i+1)%3]-C[(i-1)%3] for i in range(3)]
    Z = [x[:m,:m] for x in M]
    means = np.array([np.diag(adj(V)@z@V).real for z in Z])
    Y0 = 2*np.ptp(means,axis=0).sum()/a
    Y1 = .5*sum(np.vdot(M[i]@X,X@L[i]).real for i in range(3))/mu
    d0, d1 = a*(4-Y0), mu*(3*r-Y1)
    assert d0 >= -1e-11 and d1 >= -1e-11
    E = [r*Z[i]@W-W@L[i][:n,:n] for i in range(3)]
    R = W@sum(C)[:n,:n]
    assert sum(map(HS,E))+HS(R) <= 4*r*d1+1.e-10
    N = [ (Z[i]-Z[(i+1)%3])@W+r*W@C[(i+2)%3][:n,:n] for i in range(3) ]
    assert sum(map(HS,N)) <= 4*r*d1+1.e-10
    for i in range(3):
        assert norm(N[i]-(E[i]-E[(i+1)%3]+R)/r)<1.e-10
    assert tnorm(adj(W)@V)<=np.sqrt(84*mu*d0)+np.sqrt(56*r*a*d1)+1.e-10
    if blind:
        p = mu/(2-mu)
        u = 2*(2-p)/(p+np.sqrt(p*p+8*(2-p)**2))
        G = 4*np.sqrt(1-u*u)*((2-p)*u+p)
        assert a*Y0+mu*Y1<=.5*mu*3*r+(1-.5*mu)*G+1.e-10
if __name__ == '__main__':
    for i in range(240):
        check(2+i%4,2+i%5,[.2,.5,.8][i%3],i%2==0)
    print('Passed 240 rectangular Bell-laboratory checks including 120 blind cases.')
    for func,hi in [(cap,2.),(realized,.5)]:
        sol = minimize_scalar(lambda x:-func(x),bounds=(0.,hi),method='bounded',options={'xatol':1.e-12})
        assert sol.success
        print(f'{func.__name__} {-sol.fun:.9f}')
    z = np.diag([1.,-1.])
    x = np.array([[0.,1.],[1.,0.]])
    c = .13177447
    M = [c*x+np.sqrt(1-c*c)*z,c*x-np.sqrt(1-c*c)*z,-x]
    P = [.5*x+np.sqrt(.75)*z,.5*x-np.sqrt(.75)*z,-x]
    B = [np.kron(np.diag([1.,0.]),m)+np.kron(np.diag([0.,1.]),p) for m,p in zip(M,P)]
    Y0 = np.trace((M[0]-M[1])@z)
    Y1 = .25*sum(tnorm(B[i]-B[(i+1)%3]) for i in range(3))
    assert abs(.5*(Y0+Y1)-realized(c)) < 1.e-12
    assert .5*(Y0+Y1)>4.52949
    print('Explicit blind matrices agree with the achieved score.')

