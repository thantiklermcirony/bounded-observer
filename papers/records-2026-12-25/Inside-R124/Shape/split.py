"""Grouping, recoverable encodings, and finite reversible averaging."""
from fractions import Fraction as F
import numpy as np

def pair(p):return 2*(1-sum(x*x for x in p))
def norm(a):return [F(x,sum(a)) for x in a]
cases=0
for i in range(1,18):
    p=norm([i,18-i,2*i%7])
    for k in range(1,32):
        for q in [norm([1]*k),norm(range(1,k+1))]:
            assert pair([a*b for a in p for b in q])-pair(q)==pair(p)*sum(b*b for b in q)
            cases+=1
print(cases,"exact rational refinements")
assert [pair(norm([1]*k)) for k in (2,4)]==[1,F(3,2)]
print("Four equal records, price 3/2. Internal 1, outer 1/2.")

def entropy(x):
    p=np.linalg.eigvalsh(x)
    assert p.min()>-1e-10 and abs(sum(p)-1)<1e-10
    p=p[p>1e-14]
    return -p@np.log2(p)

def mean(p,x):return np.einsum('i,ijk->jk',p,x)
def price(p,x,f=entropy):
    return f(mean(p,x))-p@np.array(list(map(f,x)))
def loss(x):return -2*np.trace(x@x).real
rng=np.random.default_rng(124)
def state(d,k):
    a=rng.normal(size=(d,k))+1j*rng.normal(size=(d,k))
    s=a@a.conj().T
    return s/np.trace(s)
def close(a,b):np.testing.assert_allclose(a,b,atol=1e-11,rtol=0)
N=0
for d in range(2,7):
    tau=np.eye(d)/d
    W=np.array([np.roll(np.diag(np.exp(2j*np.pi*k*np.arange(d)/d)),j,axis=0)
                for j in range(d) for k in range(d)])
    u=np.full(d*d,1/(d*d))
    def A(x):
        orbit=W@x@W.conj().transpose(0,2,1)
        close(mean(u,orbit),tau)
        return price(u,orbit)
    for _ in range(12):
        p=rng.dirichlet(np.ones(5))
        x=np.array([state(d,k) for k in range(1,6)])
        close(A(x[0]),np.log2(d))
        close(p@np.array(list(map(A,x)))-A(mean(p,x)),price(p,x))
        s=state(3,2)
        y=np.array([np.kron(a,s) for a in x])
        close(np.trace(y.reshape(5,d,3,d,3),axis1=2,axis2=4),x)
        close(price(p,y),price(p,x))
        close(price(p,y,loss),price(p,x,loss)*np.trace(s@s).real)
        N+=1
print(N,"quantum tests of finite averaging, partial trace, entropy and squared loss")
for a,b in [(0,.6),(.8,.6),(.4,.8)]:
    x=np.array([[[1,a+1j*y],[a-1j*y,1]] for y in [b,-b]])/2
    p=np.array([.5,.5])
    close(price(p,x,loss),b*b)
    print("x %.1f y %.1f  square %.6f   chi %.6f   success %.6f"%(a,b,b*b,price(p,x),(1+b)/2))
