"""Channel identities and constructive coding checks, including nonunital maps."""
from itertools import product
import numpy as np
from triple import family,dag,scalar
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(20561)
def z(m,n):return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def iso(m,n):return np.linalg.qr(z(m,n))[0]
def norm2(a):return np.vdot(a,a).real
def comm(h):return np.sqrt(norm2(h[:,None]@h-h@h[:,None]))
def off(h):
    v=h.copy()
    r=np.arange(h.shape[-1])
    v[:,r,r]=0
    return norm2(v)
def split(h):
    m=h.shape[-1]
    if m==1:return np.eye(1)
    k=comm(h)
    d,v=np.linalg.eigh(h)
    i,j=np.unravel_index(np.diff(d,axis=1).argmax(),(len(h),m-1))
    u=v[i]
    if np.sqrt(k)>=d[i,j+1]-d[i,j]:return u
    g=dag(u)@h@u
    j+=1
    assert norm2(g[:,:j,j:])*2<=k+1e-11
    b=np.zeros((m,m),complex)
    for idx in (slice(0,j),slice(j,None)):
        a=g[:,idx,idx]
        assert comm(a)<=3*k+1e-10
        b[idx,idx]=split(a)
    return u@b

def check(a):
    r,q,_=a.shape
    I=np.eye(q)
    T=(a@dag(a)).sum(0)
    assert norm2((dag(a)@a).sum(0)-I)<1e-22
    v=a.reshape(r,-1)
    b=(v.T@v.conj()).reshape(q,q,q,q).transpose(0,3,2,1).reshape(q*q,q*q)
    raw=norm2(T)-np.trace(b@b@b).real
    p=a[:,None,None]@dag(a)[None,:,None]@a
    delta=.5*norm2(p-p.swapaxes(0,2))
    assert abs(raw-delta)<1e-10
    f=(dag(a)[:,None]@a).reshape(-1,q,q)
    h=np.concatenate([(f+dag(f))/2,(f-dag(f))/(2j)])
    k=comm(f)
    assert k<=2*np.sqrt(2*np.linalg.norm(T,2)*delta)+1e-10
    assert abs(k-comm(h))+abs(off(f)-off(h))<1e-10
    x=h.reshape(len(h),-1)
    u,_,_=np.linalg.svd(np.c_[x.real,x.imag],full_matrices=False)
    h=(u[:,:q*q].T@x).reshape(-1,q,q)
    assert abs(k-comm(h))+abs(off(f)-off(h))<1e-10
    v=split(h)
    E=off(dag(v)@f@v)
    C=0
    for m in range(2,q+1):C=max(q*q*m*(m-1)**2,1+6*C)
    assert E<=C*k+1e-10
    y=a@v
    rho=np.einsum('ija,ika->ajk',y,y.conj())
    assert abs(E+norm2(rho)-norm2(T))<1e-10
    l,m=np.linalg.eigh(rho)
    V=m[:,:,-1].T*np.sqrt(l[:,-1])
    g,_,t=np.linalg.svd(V)
    W=g@t
    assert norm2(V-W)<=2*E+1e-10
    for B in (W,iso(q,q)):
        qe=q-norm2(np.diagonal(dag(B)@y,axis1=-2,axis2=-1))
        if B is W:assert qe<=3*E+1e-10
        assert delta<=6*qe+2*norm2(T-I)+1e-10
        assert norm2(T-I)<=2*q*qe+1e-10
    return delta

def run():
    n=0
    for q in (2,3,4,5):
        for _ in range(12):
            l,r=iso(q,q),iso(q,q)
            phases=np.exp(2j*np.pi*rng.random((3,q)))
            diag=np.stack([l@np.diag(t)@r for t in phases])/np.sqrt(3)
            assert check(diag)<1e-20
            check(iso(3*q,q).reshape(3,q,q))
            check(np.stack([iso(q,q) for i in range(3)])/np.sqrt(3))
            a=diag.copy()
            a[0]=iso(q,q)@a[0]
            check(a)
            n+=4
    print(n,'channels checked. Includes 48 perfect alphabets and 48 generic trace-preserving isometries.')
    print('p, classical flip defect/error, isotropic defect/error^2')
    for p in (.1,.01,.001,.0001):
        A=np.stack([np.sqrt(p if i!=j else 1-p)*np.outer(np.eye(2)[i],np.eye(2)[j]) for i,j in product(range(2),repeat=2)])
        a=check(A)
        b=2.5*p
        t=check(family(1-.75*b)/np.sqrt(5))
        assert abs(a-6*p*(1-p))<1e-11 and abs(t-6*scalar(b)/125)<1e-11
        print(p,'%.8f %.8f'%(a/p,t/p**2))
if __name__=='__main__':run()
