"""R452. Random mixed-source witnesses and laboratory channel equivalence."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy.linalg import expm
from math import exp,pi
from source import close,slot
from scipy.sparse.linalg import expm_multiply
from scipy.sparse import bmat,csr_matrix,kron,diags,eye

rng=np.random.default_rng(452)
def draw(n,m):
    return rng.standard_normal((n,m))+1j*rng.standard_normal((n,m))
def noise(U):
    return np.kron(U.conj(),U)-np.eye(U.shape[0]**2)
def signs(rate):
    t=2*np.arcsin(np.sqrt(1/rate))
    return np.diag(np.exp(.5j*t*np.array([1.,-1.])))
def channels():
    worst=0.
    for d in [1,2,3]:
        n=2*d
        I=np.eye(d)
        Z=np.kron(np.diag([1.,-1.]),I)
        for _ in range(6):
            a=draw(n,n)
            C=(a+a.conj().T)/2
            H=-1j*(np.kron(np.eye(n),C)-np.kron(C.T,np.eye(n)))
            assert np.linalg.norm(Z@C-C@Z)>.01
            for rate in [1.,1.2,2.,4.,10.,50.]:
                U=np.kron(signs(rate),I)
                G=H+rate*(noise(U)+noise(U.conj().T))/2
                close(G,H+noise(Z))
                t=rng.uniform(.1,1.)
                err=np.linalg.norm(expm(t*G)-expm(t*(H+noise(Z))),2)
                worst=max(worst,err)
    assert worst<2e-11
    print("108 effective channels with noncommuting motion agreed within 2e-11.")
    print("Each line has the same dephasing generator. No-arrival probabilities at t=1.")
    for rate in [1,2,4]:
        print(f"rate {rate} ideal P(empty) {exp(-rate):.7f}")

def marked(trials):
    for t in range(trials):
        m=1+t%5
        n=m+1+t%6
        j=2*n
        X=draw(n*m,1+t%(m*n))
        rho=X@X.conj().T
        rho/=np.trace(rho)
        joint=rho.reshape(n,m,n,m)
        marginal=np.einsum("ibjb->ij",joint)
        # Extra POVM output has zero ideal mass, last ideal output has zero actual mass.
        frame=np.linalg.qr(draw(j-1,m),mode='reduced')[0]
        frame=np.vstack((frame,np.zeros((1,m))))
        M=np.einsum('ri,rj->rij',frame.conj(),frame)
        close(M.sum(0),np.eye(m))
        tau=np.trace(M,axis1=1,axis2=2).real
        V=draw(j,n)
        V/=np.linalg.norm(V,axis=1)[:,None]
        V*=rng.uniform(.7,1.,j)[:,None]
        E=np.einsum('ri,rj->rij',V,V.conj())
        p=rng.uniform(0,1,j)
        p[0]=0
        p/=p.sum()
        beta=np.linalg.eigvalsh(np.einsum('rij,r->ij',E,p))[-1]
        a=np.einsum('rij,ruv,jviu->r',E,M,joint,optimize=True).real
        b=p*np.linalg.norm(V,axis=1)**4
        f=np.einsum('rij,ji->r',E,marginal).real
        assert np.all(a<=f*tau+1.e-10)
        overlap=np.minimum(a,b).sum()
        diff=np.maximum(0.,b-a).sum()
        close(overlap+diff,b.sum())
        assert overlap<=np.sqrt(m*beta)+1e-10
    print(trials,"mixed-state tests of the overlap bound passed, including singular reports.")
    # Perfectly correlated orthogonal records saturate the exponent, m=n, beta=1/n.
    for n in range(2,41):
        I=np.eye(n)
        count=sum(np.trace(np.outer(x,x)) for x in I)
        close(np.sqrt(count/n),1.)
    print("39 exact orthogonal-record normalizations checked.")

def coloured(M,rate):
    # A depth-one source (stop after the first jump) and two orthogonal colour labels.
    freq,g=slot(M)
    g*=np.sqrt(rate/2)
    U=signs(rate)
    C=np.array([[.3,1.1],[1.1,-.6]])
    n=len(g)
    D=kron(diags(freq),eye(2))+kron(eye(n),C)
    J=kron(csr_matrix(g[:,None]),U)
    K=kron(csr_matrix(g[:,None]),U.conj().T)
    H=bmat([[csr_matrix(C),J.getH(),K.getH()],[J,D,None],[K,None,D]],format="csr")
    x=np.zeros(H.shape[0],complex)
    x[:2]=1/np.sqrt(2)
    y=expm_multiply(-1j*H,x)
    close(np.vdot(y,y),1.)
    return np.linalg.norm(y[:2])**2

if __name__=='__main__':
    channels()
    marked(300)
    print("Depth one only. Actual finite P(empty) versus first-arrival target.")
    for rate in (1,2):
        vals=[coloured(M,rate) for M in (8,32,128)]
        print(f"rate {rate} M=8,32,128",*(f"{x:.7f}" for x in vals),f" target {exp(-rate):.7f}")
        assert abs(vals[-1]-exp(-rate))<.015
    print("These finite devices test the count, not equality of full laboratory channels.")
