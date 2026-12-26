"""Ideal spectral-support calculations. No measured energies used."""
from itertools import combinations
import numpy as np
from scipy.optimize import minimize_scalar
J=np.diag([1.,-1.,-1.,-1.])
def sq(x):return x@J@x
def D(x,m=1.):return m*np.sqrt(sq(x))
def minimum(x,m):
    t=x[0]
    s=np.linalg.norm(x[1:])
    return minimize_scalar(lambda k:t*np.hypot(m,k)-s*k,bracket=(0.,2.),tol=1.e-12).fun
rng=np.random.default_rng(208)
for m in (1.,1.5,1.75):
    for _ in range(100):
        u=rng.normal(size=3)
        v=np.r_[np.linalg.norm(u)+rng.uniform(.1,2.),u]
        assert abs(minimum(v,m)-D(v,m))<1.e-11
        M=rng.uniform(2*m,20.)
        K=np.sqrt(M**2/4-m*m)*u/np.linalg.norm(u)
        z,w=np.r_[M/2,K],np.r_[M/2,-K]
        assert np.allclose([sq(z),sq(w),sq(z+w)],[m*m,m*m,M*M],rtol=1e-12)
print('300 numerical minima and 300 opposite pairs passed.')
V=np.array([[1.,0,0,0],[1.,.6,0,0],[1.,0,.6,0],[1.,0,0,.6]])
def F(v):return D(v)**2
def gram(f):
    G=np.diag([f(v) for v in V])
    for i,j in combinations(range(4),2):
        G[i,j]=G[j,i]=(f(V[i]+V[j])-G[i,i]-G[j,j])/2
    return G
def signature(G):
    a=np.linalg.eigvalsh(G)
    return int(sum(a>1.e-9)),int(sum(a < -1.e-9))
assert np.allclose(gram(F),V@J@V.T)
assert signature(gram(F))==(1,3)
print('Ten thresholds on an oblique basis. Positive / negative directions',signature(gram(F)))
def seven(f,eps):
    # All arguments future timelike for both comparison laws.
    u=np.array([1.,.45,0,0])
    v=np.array([1.,-.45,0,0])
    w=np.array([1.,0,.34,0])
    d=np.sqrt([f(j) for j in [u+v+w,u+v,v+w,w+u,u,v,w]])
    return np.array([1,-1,-1,-1,1,1,1])@(d*d),np.sum(eps*(2*d+eps))
def linear(x):return x[0]**2
def split(x):return min(sq(x),(1.15**2)*(x[0]**2-2.1*x[1:]@x[1:]))
for name,f in [('shared',F),('one linear reading',linear),('two different speeds',split)]:
    R,c=seven(f,.001)
    print('%-23s R=% .7f    allowance %.7f    signature %s'%(name,R,c,signature(gram(f))))
    if f is split:assert abs(R)>c
    else:assert abs(R)<1.e-12
assert signature(gram(linear))==(1,0)
for v in list(V)+[u+w for u,w in combinations(V,2)]:
    assert min(minimum(v,m) for m in (1.,1.5))==min(minimum(v,m) for m in (1.,1.75))
print('Distinct second masses agree at all ten edges.')
