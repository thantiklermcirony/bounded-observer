"""R544. Untagged mixed-source calculations and preparation frame bound."""
import numpy as np
from itertools import product
from functools import reduce
from math import sqrt,ceil,log,log1p
q=27
w=np.exp(2j*np.pi/3)
def dagger(x):
    return x.conj().T
def adj(x):
    return x.conj().swapaxes(-1,-2)
def rms(x):
    return np.linalg.norm(x)/np.sqrt(x.size/x.shape[-2])
def haar(n,rng):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    u,r=np.linalg.qr(z)
    return u*(np.diag(r)/np.abs(np.diag(r)))
def unit(h,t):
    e,u=np.linalg.eigh(h)
    return (u*np.exp(-1j*t*e))@dagger(u)
def local(m,i):
    return reduce(np.kron,[m if i==j else np.eye(3) for j in range(3)])
Z=np.diag(w**np.arange(3))
X=np.roll(np.eye(3),1,axis=0)
R=np.array([local(t,i) for i in range(3) for t in [Z,X]])
def mixed_bound(p):
    delt=16*p*(1-p)
    b=sqrt(2*min(1,delt)/(1+sqrt(max(0,1-delt))))
    return b,2*sqrt(p)+2*b
def effect(G,P):
    # Rows of each abstract column identify the preparation to compare.
    out=np.argmax(abs(R),axis=1)
    lam=R[np.arange(6)[:,None],out,np.arange(q)]
    diff=G[:,None]@P[None,:]-lam[:,:,None,None]*P[out]
    return (adj(diff)@diff).mean(axis=(0,1))/4
def decompose(rho,M):
    n=len(rho)
    p=np.trace(M@rho).real
    a,u=np.linalg.eigh(rho)
    keep=a>1e-12
    b=u[:,keep]*np.sqrt(a[keep])
    m=keep.sum()
    _,v=np.linalg.eigh(dagger(b)@(M-p*np.eye(n))@b)
    c=b@v@np.fft.fft(np.eye(m),norm="ortho")
    np.testing.assert_allclose(c@dagger(c),rho,atol=1e-11)
    vec=c/np.linalg.norm(c,axis=0)
    np.testing.assert_allclose(np.diag(dagger(vec)@M@vec),p,atol=2e-11)
    return p,vec
def calibration(G,P,rho):
    p,vec=decompose(rho,effect(G,P))
    beta,r=mixed_bound(p)
    best=None
    assert len(rho)>=q*(1-16*p*(1-p))-1e-8
    for psi in vec.T:
        b=(P@psi).T
        assert abs(rms(G@b-b@R)**2/4-p)<2e-10
        u,s,v=np.linalg.svd(b,full_matrices=False)
        a=(dagger(v)*s)@v/np.sqrt(q)
        avg=np.mean(np.trace(a@adj(R)@a@R,axis1=-2,axis2=-1)).real
        assert (1-2*p)**2<=avg+2e-10
        assert avg<=1-(1-s.sum()**2/q**2)/4+2e-10
        if len(rho)>=q:
            h=u@v
            err=rms(G@h-h@R)
            assert rms(b-h)<=beta+1e-9 and err<=r+1e-9
            if best is None or best[0]>err: best=(err,h)
    return p,beta,r,best
def device(rng,eta):
    unitary=haar(q,rng)
    h=haar(q,rng)
    G=unitary@R@dagger(unitary)
    g=np.array([haar(q,rng) for i in range(6)])
    G=G@np.array([unit(y+dagger(y),eta) for y in g])
    P=unitary@np.array([np.roll(np.eye(q),j,axis=0) for j in range(q)])@dagger(h)
    # The same nontrivial source is used by every preparation device.
    mix=eta**2/8
    rho=h@np.diag([1-mix]+[mix/26]*26)@dagger(h)
    return G,P,rho,unitary
def check():
    rng=np.random.default_rng(5447)
    allwords=np.array(list(product(range(3),repeat=6)))
    phases=(allwords[:,0::2]@allwords[:,1::2].T-allwords[:,1::2]@allwords[:,0::2].T)%3
    coeff=(1-(w**phases).real)
    assert np.isclose(np.min(coeff[1:,np.count_nonzero(allwords,axis=1)==1].mean(axis=1)),.25)
    np.testing.assert_allclose(coeff[1:].mean(axis=1),1.,atol=1e-10)
    print('Gap checks across 728 nonconstant modes: 0.25 and 1')
    for eta in (0.,.002,.01,.025,.05,.1):
        G,P,rho,_=device(rng,eta)
        p,beta,r,best=calibration(G,P,rho)
        print('Preparation noise %.3f failure %.8f action rms %.7f bound %.7f'%
              (eta,max(0,p),best[0],r))
    for d in [1,4,9,19,25,26,27,31]:
        G=np.array([haar(d,rng) for i in range(6)])
        P=np.array([haar(d,rng) for i in range(q)])
        h=haar(d,rng)
        rho=(h*(np.arange(1,d+1)*2/(d*(d+1))))@dagger(h)
        calibration(G,P,rho)
    print('Eight unstructured mixed devices checked including 1, 26, 27 and 31 levels')
    for gap,m in [(1/4,1290),(1,320)]:
        floor=(1-sqrt(1-gap/q))/2
        assert ceil(log(.05)/log1p(-floor))==m
        assert (1-floor)**m<.05<(1-floor)**(m-1)
        print('Ideal floor %.10f trials %d risk %.8f'%(floor,m,(1-floor)**m))
    # Failure of an illicit implementation using the label as a hidden input.
    fake=0.
    for j,x in product(range(6),range(q)):
        a=R[j,np.argmax(abs(R[j,:,x])),x]
        scalar=a/abs(a)
        fake+=abs(scalar-a)**2/4
    assert fake<1e-20
    print('Allowing the action to look up x permits a one-level scalar spoof')
if __name__=='__main__':
    check()
