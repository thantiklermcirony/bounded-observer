"""Small synthetic checks for Products.md, using Python 3 and NumPy."""
import numpy as np
from itertools import permutations, product

rng = np.random.default_rng(503)
ad = lambda X:X.conj().T

def density(n,complex_data=True):
    a = rng.normal(size=(n,n))
    if complex_data:
        a=a+1j*rng.normal(size=a.shape)
    x=a@ad(a)
    return x/np.trace(x)

def check(x,y):
    np.testing.assert_allclose(x,y,rtol=0,atol=1e-10)

def flip(n):
    return np.eye(n*n).reshape(n,n,n,n).swapaxes(0,1).reshape(n*n,n*n)

def skew(n):
    u=rng.normal(size=(n,n))
    u=u-u.T
    u=u/np.linalg.norm(u,2)
    d,v=np.linalg.eigh(-u@u)
    p=v[:,d>1-1e-10]
    return u,p@p.T

def witness(n,m):
    u,p=skew(n)
    v,q=skew(m)
    a,b=np.kron(u,v),np.kron(p,q)
    r=[b@(np.eye(n*m)+z*a)/np.trace(b) for z in [1,-1]]
    for t,z in zip(r,[1,-1]):
        check(np.trace(t),1)
        assert np.linalg.eigvalsh(t).min()>-1e-10
        check(np.trace(t@a),z)
    for _ in range(20):
        x,y=density(n,False),density(m,False)
        check(np.trace((r[0]-r[1])@np.kron(x,y)),0)

def swap(n):
    f=flip(n)
    rho=density(n)
    inp=np.kron(rho,rho)
    s=np.trace(f@inp)
    check(s,np.trace(rho@rho))
    for _ in range(20):
        v=density(n)
        w=np.linalg.eigh(v)[1][:,:1]
        x=np.eye(n)-2*w@ad(w)
        q=np.trace(np.kron(x,x)@f@inp)
        check(s-q,.5*np.linalg.norm(rho@x-x@rho)**2)
    avg=np.zeros(f.shape)
    count=0
    for perm in permutations(range(n)):
        for signs in product([1,-1],repeat=n):
            U=np.kron(np.eye(n)[list(perm)]*np.array(signs),np.eye(n))
            avg+=U.T@f@U
            count+=1
    check(avg/count,np.eye(n*n)/n)

if __name__=='__main__':
    for n in [2,3,4,5]:
        swap(n)
        for m in [2,3,4,5]:
            witness(n,m)
    print("16 independent real pairs yielded opposite unit means.")
    print("320 local-product coincidences, 80 swap gaps and four twirls passed.")
