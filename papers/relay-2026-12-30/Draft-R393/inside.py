"""Autonomous discrimination bound. Thermal units with G=1."""
import numpy as np
from math import log, pi, exp, floor, log1p
from scipy.linalg import expm
from scipy.special import gammaln, logsumexp

def test_bound():
    rng=np.random.default_rng(9393)
    def herm(d):
        x=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        return x+x.conj().T
    d,D,r=16,2,1
    B=herm(D)
    K=herm(d*D)
    eta=.3
    K*=eta/np.linalg.norm(K,2)
    A=herm(d)
    A[:r,r:]=0
    A[r:,:r]=0
    A2=A.copy()
    A2[:r,:r]+=1e4
    state=np.kron(np.eye(d)/d,np.diag([1.,0.]))
    pin=K.copy()
    pin[:r*D,r*D:]=0
    pin[r*D:,:r*D]=0
    def dist(a,b):
        return .5*sum(abs(np.linalg.eigvalsh(a-b)))
    def run(A,K,t):
        U=expm(-1j*t*(np.kron(A,np.eye(D))+np.kron(np.eye(d),B)+K))
        return U@state@U.conj().T
    print("random matrix t   distance    upper")
    for t in [.05,.2,1.,3.,12.]:
        x,y=run(A,K,t),run(A2,K,t)
        x0,y0=run(A,pin,t),run(A2,pin,t)
        b=2*t*eta*r*D/d
        assert max(dist(x0,x),dist(y0,y))<=b+1e-8
        assert dist(x0,y0)<=r/d+1e-8
        bound=min(1,r/d+2*b)
        assert dist(x,y)<=bound+1e-8
        print(f"{t:.2f} {dist(x,y):.8f} {bound:.8f}")

def count():
    print("n  log10 small bound   pulse log(D)/n   ref miss   detuned upper   path miss cap")
    q0,q=.3,.5
    eta=.1
    # Count concentration width n^0.60 = o(n), exceeds ordinary sqrt(n) scale.
    for n in [1000,5000,20000,100000,500000]:
        k=np.arange(n+1)
        logc=gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
        logp=logc-n*log(2)
        a=round(n*q0)
        bad=abs(2*k-n)>a
        t=n
        b=logsumexp(logp[bad])+np.logaddexp(0,log(4*eta*t)+.02*n)
        low,hi=round(n/2-n**.60),round(n/2+n**.60)
        idx=k[low:hi+1]
        l=floor(q*n/2)
        assert hi+l<=n and max(abs(2*idx-n))<a
        detune=2*(idx+l)-n-a
        assert min(detune)>0
        logD=np.max(logc[idx]-logc[idx+l])
        logD+=log1p(exp(-logD))
        miss=exp(logsumexp(np.r_[logp[:low],logp[hi+1:]]))
        assert abs(miss+exp(logsumexp(logp[idx]))-1)<1e-7
        cap=4*eta**2/(min(detune)**2+4*eta**2)
        L=floor(4*eta*t/(3*pi))
        assert 3*pi*L/(4*t)<=eta
        print(n,f"{min(0,b)/log(10):.5f}",f"{logD/n:.7f}",f"{miss:.6g}",f"{cap:.7g}",f"{miss+exp(-min(650,L*log(2))):.6g}")
    I=lambda q: ((1+q)*log(1+q)+(1-q)*log(1-q))/2
    assert .02<I(q0)<I(q)
    print(f"limit exponents: hidden cut {I(q0):.8f}   pulse {I(q):.8f}")
if __name__=='__main__':
    test_bound()
    count()
