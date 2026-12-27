from tomography import certificate, design, state, extra, table
import numpy as np
from itertools import product
def cc(a,b):return np.array([[a,b],[b,-a]],complex)/5
def blocks(L,a,b,j):
    f,k=j
    z=(1,(3+4j)/5,(4-3j)/5,(-3+4j)/5,(3-4j)/5,(-4-3j)/5,1j,(5+12j)/13)[k]
    C=cc(3,4)
    r=8
    t=(r*r-f*f)/(r*r+f*f)
    p=2*r*f/(r*r+f*f)
    return [-t*np.diag([1,0])@C,p*np.diag([z,z.conjugate()])@C[::-1,:],t*np.diag([0,1])@C]
def tag(L,c,d):
    U=blocks(L,3,4,c)
    V=blocks(L,4,3,d)
    E=np.zeros((2,4,4),complex)
    psi=np.eye(4,dtype=complex)[:,:,None,None]
    for t in range(1,3):
        P=np.zeros((4,4,2*t+1,2*t+1),complex)
        for i,j in product(range(3),repeat=2):
            P[:,:,2-i:2*t+1-i,2-j:2*t+1-j]+=np.einsum('ij,jabc->iabc',np.kron(U[i],V[j]),psi)
        psi=P
        if t>=L:
            for g in range(2):
                l=np.arange(2*(t-L)+g+1)
                k=2*L+l-g
                a=psi[:,:,k,l]
                E[g]+=np.einsum('ijk,ilk->jl',a.conj(),a)
                psi[:,:,k,l]=0.
    assert np.linalg.norm(E.sum(axis=0)+np.einsum('ijxy,ilxy->jl',psi.conj(),psi)-np.eye(4))<1e-11
    return E
def vector(x):
    T=np.triu_indices(4,1)
    return np.r_[np.diag(x).real,x[T].real,x[T].imag]

def test():
    # Independent vectorized evolution with i^(2t+x+y) removed.
    D,B,H,_,_=certificate()
    A=np.array(D[:,1:],float)
    b=np.array(D[:,0],float)
    inverse=np.array(B,float)
    x=np.array(state(),float)
    raw=np.array([e for i,j in design for e in tag(1,(3,i),(4,j))])
    data=np.array([vector(e) for e in raw])
    assert np.max(abs(data[:,3]-b))<1e-13
    coeff=np.c_[data[:,:3]-data[:,3:4],2*data[:,4:]]
    assert np.max(abs(coeff-A))<1e-13
    print('All 16 probability rows match a separate position-array propagation.')
    rng=np.random.default_rng(269)
    C=np.asarray(table([extra]),float)
    held=np.asarray(tag(1,(3,extra[0]),(4,extra[1])))
    worst=0.
    for j in range(500):
        d=1+j%4
        S=rng.normal(size=(4,d))+1j*rng.normal(size=(4,d))
        rho=S@S.conj().T
        rho/=np.trace(rho)
        result=np.einsum('kij,ji->k',raw,rho).real
        guess=inverse@(result-b)
        expected=np.einsum('kij,ji->k',held,rho).real
        err=max(np.max(abs(guess-np.delete(vector(rho),3))),np.max(abs(C[:,0]+C[:,1:]@guess-expected)))
        worst=max(worst,err)
    assert worst<2e-12
    print('All 500 synthetic density matrices, ranks 1 through 4, and held out responses within 2e-12.')
    s=np.linalg.svd(A,compute_uv=False)
    print('Extreme singular values %.8f %.8f in the specified real coordinates.'%(s[0],s[-1]))
    print('Independent samples per setting. Median and 95th percentile of largest coordinate error.')
    y=(A@x+b).reshape(-1,2)
    for n in [1000,10000,100000,1000000]:
        counts=np.stack([rng.multinomial(n,[*u,1-u.sum()],size=4000)[:,:2] for u in y],axis=1)
        guess=(counts.reshape(-1,16)/n-b)@inverse.T
        print('%7d'%n,*(f'{v:.5f}' for v in np.quantile(abs(guess-x).max(axis=1),[.5,.95])))
    print('Linear inversion can yield unphysical matrices. No positivity fit or detector errors included.')
if __name__=='__main__':test()
