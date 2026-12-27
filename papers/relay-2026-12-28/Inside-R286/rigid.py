"""Forward data versus a perfect return. Test rotations invisible on the blank."""
import numpy as np
from echo import gate,profile,lam,close,e

def contraction(U):
    m=len(U)
    R=np.einsum("bxj,cix->bcji",U[:,:,:,1],U[:,1,:,:]).reshape(m*m,m*m)
    return R

def test(s,rng):
    m=s+1
    U=gate(s)
    t=1/(2*np.sqrt(lam(s)))
    h=profile(s)
    x=np.fliplr(np.diag(h)).ravel()
    phi=rng.uniform(-np.pi,np.pi,m)
    V=U.astype(complex)
    for k in range(m):
        for a,u in enumerate(e):
            if 0<=k+u<m:
                V[:,:,k,a]*=np.exp(-1j*(phi[s-k]-phi[s-k-u]))
    v=np.fliplr(np.diag(h*np.exp(1j*phi))).ravel()
    close(V[:,:,:,1],U[:,:,:,1])
    R=contraction(V)
    close(R@v,v)
    assert np.linalg.norm(R@x)<1-1e-7
    assert np.linalg.svd(R,compute_uv=False)[1]<1-1e-7
    # Arbitrary completions, all invisible on a blank input.
    for _ in range(8):
        Q=np.eye(4*m,dtype=complex)
        z=np.array([k+u for k in range(m) for u in e])
        for j in set(z):
            I=np.flatnonzero((z==j)&(np.arange(4*m)%4!=1))
            Q[np.ix_(I,I)]=np.linalg.qr(rng.normal(size=(len(I),len(I)))+
                                       1j*rng.normal(size=(len(I),len(I))))[0]
        V=(U.reshape(4*m,4*m)@Q).reshape(m,4,m,4)
        close(V[:,:,:,1],U[:,:,:,1])
        R=contraction(V)
        assert np.linalg.norm(R,2)<1-1e-9
        I=np.eye(m*m)
        slack=(1-t*t)*(I-R.conj().T@R)-t*t*(R-I).conj().T@(R-I)
        assert np.linalg.eigvalsh(slack)[0]>-1.e-10
    return 8

if __name__=='__main__':
    rng=np.random.default_rng(286)
    print("Complex response changes with identical blank inputs.")
    print("Matched phases, full-charge basis and return uniqueness, widths 1 to 10.")
    print("Random completions, one-step operator bound passed",sum(test(s,rng) for s in range(1,11)))
