"""One-intervention finite experiment. Theory checks only. No experimental data."""
from math import comb, exp, log, pi, cosh, prod, cos, sin
import numpy as np
from scipy.linalg import expm, qr
from scipy.special import expit, xlogy
from scipy.integrate import quad

def kl(p,q):
    return xlogy(p,p/q)+xlogy(1-p,(1-p)/(1-q))

def direct():
    # Include a nonstationary pure source and compare every amplitude
    # from the control paths against the product formula.
    rng=np.random.default_rng(39393)
    def raw(n): return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    for n in [3,5,6]:
        H=raw(n)
        H=(H+H.conj().T)/2
        E,V=np.linalg.eigh(H)
        d=2
        A=qr(raw(n*d))[0][:,:n]
        z=rng.normal(size=n)+1j*rng.normal(size=n)
        z=z/np.linalg.norm(z)
        a=np.kron(V.conj().T,np.eye(d))@A@V
        x=E[None,:]-np.repeat(E,d)[:,None]
        p=np.exp(-E)/sum(np.exp(-E))
        weight=p[None,:]*abs(a)**2
        assert abs(weight.sum()-1)<1e-12
        assert np.sum(weight*np.exp(x))<=d+1e-12
        t=rng.uniform(0,4,6)
        target=2.7
        path=0
        for mask in range(1<<len(t)):
            b=sum(s for j,s in enumerate(t) if mask>>j&1)
            back=np.kron(expm(-1j*(sum(t)-b)*H),np.eye(d))
            path=path+np.exp(1j*target*b)*back@A@expm(-1j*b*H)/2**len(t)
        transformed=np.kron(V.conj().T,np.eye(d))@path@V
        product=a*np.exp(-1j*sum(t)*np.repeat(E,d))[:,None]
        for s in t: product*=(1+np.exp(-1j*(x-target)*s))/2
        assert np.linalg.norm(transformed-product)<1e-11
        actual=np.linalg.norm(path@z)**2
        ref=np.sum(abs(transformed)**2*p[None,:])
        assert kl(actual,ref)<=np.real(z.conj()@H@z)+log(sum(np.exp(-E)))+1e-12
    print("Three coherent 64-path comparisons passed, including nonstationary inputs.")

def sample():
    target=12
    w=48
    steps=[2*pi*2**j/128 for j in range(9)]*2
    def f(x):
        return prod(cos((x-target)*s/2)**2 for s in steps)
    def fc(x):
        return (.5+.5*np.sinc(4*(x-target)/pi))**18
    for x in np.linspace(-48,48,2049):
        if abs(x-target)>=1:
            assert max(f(x),fc(x))<=1/4096+1e-12
    for y in [.1,1,4,20]:
        avg=quad(lambda t: cos(y*t/2)**2/4,0,4)[0]
        assert abs(avg**18-fc(target+y))<1e-11
    assert abs(f(-116)-1)<1e-12
    assert abs(1-f(12))<1e-12
    # Build the map on all word labels. The last nine images can be arbitrary.
    groups=[[a for a in range(256) if a.bit_count()==k] for k in range(9)]
    images={}
    for k in range(7):
        for j,a in enumerate(groups[k]):
            r,q=divmod(j,len(groups[k+2]))
            images[a]=(groups[k+2][q],r)
    used=set(images.values())
    assert len(used)==len(images)==247
    spare=iter((b,r) for b in range(256) for r in range(32) if (b,r) not in used)
    for a in groups[7]+groups[8]: images[a]=next(spare)
    assert len(set(images.values()))==256 and max(r for b,r in images.values())<=31
    x=[6*(b.bit_count()-a.bit_count()) for a,(b,r) in images.items()]
    assert x.count(target)==247
    assert sum(f(v) for v in x)/256>=247/256-1e-12
    bound=32*exp(-11)+1/4096
    h=5/8192
    leakage=(.6+.02+6*h)**18
    target_loss=18*(6*h)**2
    assert leakage<1/4096 and target_loss<.000242
    print("12-bit timing: leakage <= %.10f   target loss <= %.10f"%(leakage,target_loss))
    assert (.625)**18<1/4096
    assert bound<.000779 and kl(.774,bound)>5
    n=256
    threshold=226
    def prob(k,p): return comb(n,k)*p**k*(1-p)**(n-k)
    false=sum(prob(k,.784) for k in range(threshold,n+1))
    miss=sum(prob(k,247/256-.01) for k in range(threshold))
    print("finite design: all 256 word images distinct, 247 have the target drop")
    print("total dimensionless time %.9f  timing allowance per interval %.10g"%(sum(steps),.005/(18*w)))
    print("Q <= %.10f   KL(.774,Q_bound)=%.9f   independent C=%.9f"%(bound,kl(.774,bound),8*log(cosh(3))))
    print("256 trials  threshold 226  false <= %.9g  miss <= %.9g"%(false,miss))
    print("Gibbs alias at A=29  width 464   1-p <= %.9g"%(8*exp(-58)))
    assert false<.000030 and miss<.00000075

if __name__=="__main__":
    direct()
    sample()
