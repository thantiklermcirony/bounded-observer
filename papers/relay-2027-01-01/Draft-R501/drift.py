"""Test forecast stability away from perfect signs' pair relations."""
import numpy as np
from scipy.linalg import expm
from device import build, observe, tau, check

rng = np.random.default_rng(50101)
def random_h(d):
    a = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return (a+a.conj().T)/np.sqrt(2*d)

def norm2(x):
    return np.sqrt(tau(x.conj().T@x).real)

def verify(A,U):
    result, later = observe(A,U)
    a,b,c = result.g
    h = abs(result.h)
    if h < 1e-10:
        return False
    G = np.array([[1,a,b],[a,1,a],[b,a,1]])
    t = (a-b)/(1-a)
    T = np.array([[0,0,1],[1,0,-t],[0,1,t]])
    check(T.T@G@T,G,"shift isometry")
    B,C,D = later
    E = D-A-t*(C-B)
    e = norm2(E)
    check(e*e,2*(1-c-t*(a-b)),"forecast error from ordinary pairs")
    check(tau(E@B@C).imag,0,"orientation cancellation")
    check(tau(E@B),0,"plane B")
    check(tau(E@C),0,"plane C")
    sigma = [0,*np.sqrt(np.maximum(0,result.variance))]
    v = [-1,t,-t,1]
    def bound(w):
        return sum(abs(v[i]*w[j]+v[j]*w[i])*sigma[j-i]
                   for i in range(4) for j in range(i+1,4))
    p = np.sqrt(max(0,1-h*h))*bound(v)
    q = sum(bound(w) for w in np.eye(4)[:3])
    assert h*e*e<=p+q*e+1e-10
    assert 2*h*e<=q+np.sqrt(q*q+4*h*p)+1e-9
    factor = np.sqrt(np.linalg.inv(G)[2,2])
    V = np.eye(3)
    obs = A
    for n in range(24):
        pred = sum(w*M for w,M in zip(V[:,0],[A,B,C]))
        assert norm2(obs-pred)<=max(n-2,0)*e*factor+2e-9
        V = V@T
        obs = U@obs@U.conj().T
    return True

count = 0
for d in (2,3,4,5,6,8,9,12):
    for _ in range(40):
        A = np.diag([1]*(d//2)+[-1]*(d-d//2))
        U = expm(1j*random_h(d))
        count += verify(A,U)
print(count,"generic unitaries with nonzero orientation passed.")
count = 0
for a,b in [(0,0),(.3,-.1),(-.3,.5),(.8,.7)]:
    for x in (-1,-.4,.98,1):
        A,U,_ = build(a,b,1,[x])
        for eps in (1e-4,.005,.01,.2):
            for _ in range(4):
                count += verify(A,expm(1j*eps*random_h(len(A)))@U)
print(count,"perturbations passed. Each case tested 24 forecast times.")
