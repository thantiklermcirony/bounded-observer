"""Matrix checks for the verifier's error floor. Uses only synthetic inputs."""
from math import sqrt
import numpy as np
rng=np.random.default_rng(53013)
tol=2.e-8
def adj(a):return a.conj().swapaxes(-2,-1)
def check(n,d,pure):
    H=np.array([[(-1)**((u&v).bit_count()) for u in range(n)] for v in range(n)],float)
    X=rng.normal(size=(n,d,1 if pure else d))
    rho=X@adj(X)
    rho/=np.trace(rho,axis1=1,axis2=2)[:,None,None]
    R=np.einsum('vu,uij->vij',H,rho)/n
    avg=rho.mean(0)
    inv=np.linalg.inv(avg)
    # Imaginary antisymmetric deviations are invisible to all real symmetric states.
    A=rng.normal(size=(n,d,d))*1j
    A=A+adj(A)
    A-=A.mean(0)
    A*=.95/max(1.,np.max(abs(np.linalg.eigvalsh(A))))
    F=(np.eye(d)[None]+A)/n
    assert np.allclose(F.sum(axis=0),np.eye(d))
    prob=np.einsum('uij,vji->uv',rho,F)
    assert np.max(abs(prob-1/n))<tol
    lam,Q=np.linalg.eigh(F)
    assert lam.min()>0
    root=(Q*np.sqrt(lam)[:,None,:])@adj(Q)
    # Best sign given a fixed coarse effect.
    vals,V=np.linalg.eigh(root@R@root)
    B=root@((V*np.sign(vals)[:,None,:])@adj(V))@root
    assert min(np.linalg.eigvalsh(F+s*B).min() for s in (1,-1))>-tol
    mat=np.einsum('uij,vji->uv',rho,B).real
    rank=np.linalg.matrix_rank(mat,tol=1.e-10)
    c=(mat*H).mean(0)
    b=c.sum()
    q=Q[:,:,-1]
    W=np.einsum('ui,vij,uj->uv',q.conj(),F,q).real
    assert np.max(abs(W.sum(1)-1))<tol and W.min()>-tol
    f=lam[:,-1]
    E=f.sum()
    h=np.linalg.matrix_rank(W,tol=1.e-10)
    assert abs(np.trace(W)-E)<tol and E<=h+tol and rank+h<=d*d+1
    z=np.trace(inv@R@R,axis1=1,axis2=2).real
    assert np.all(n*c*c<=f*z+tol) and z.sum()<=d+tol
    assert n*b*b<=min(rank,E*d,d*(d*d+1)/(d+1))+tol
    mass=np.trace(F,axis1=1,axis2=2).real
    sig=np.abs(vals).sum(1)
    assert np.all(abs(c)<=sig+tol)
    assert np.all(2*n*sig[1:]**2<=mass[1:]*z[1:]+tol)
    assert 2*max(0,n*abs(b)-1)**2<=(d-1)*(n*d-1)+tol
def rectangle(k):
    l=1<<k
    r=2*l
    n=l*r
    def H(m):return np.array([[(-1)**((x&y).bit_count()) for y in range(m)] for x in range(m)])
    i,j=np.divmod(np.arange(n),r)
    Y=np.concatenate((H(l)[i]/sqrt(2*l),H(r)[j]/sqrt(2*r)),axis=1)
    assert np.linalg.matrix_rank(Y)==l+r-1
    R=np.eye(l+r)
    L,B=R[i]/sqrt(2*r),R[l+j]/sqrt(2*l)
    assert np.allclose((L+B).T@(L+B)+(L-B).T@(L-B),R)
    A=np.kron(H(l),H(r))
    for sign in (1,-1):
        assert np.max(abs((Y@(L+sign*B).T)**2-(1+sign*A)/(2*n)))<tol
    print('Odd length',2*k+1,'occupied dimension',l+r-1)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for n in (4,8,16):
        for d in range(2,5):
            for j in range(40):check(n,d,j%2==0)
    print('360 matrix examples. Conditional mask law, trace, ranks and energy verified.')
    for k in range(5):rectangle(k)
    for m in (2,4,8,16,256):
        e=(1-(1+sqrt((m-1)*(m**3-1)/2))/m**2)/2
        print(f'{m*m} words, {m} dimensions, minimum error bound {e:.10f}')
    assert e>14713/100000
