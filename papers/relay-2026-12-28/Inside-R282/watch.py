"""Sequential test of the extra outcome on the middle basis input.
Calibrated signs, honest labels, complete all-start counting. All data below
are synthetic. Optional stopping under the per-history Gaussian null.
"""
import numpy as np
from math import log,exp
from fractions import Fraction as Q
from rates import W,J,adj,check,ANCHOR
from itertools import product
# good AB, wrong AB, odd, everything else
score=np.array([2.,-1.,1.,0.])
factors=1+(score-1)/3
def loge(counts,eps=0.):
    return np.array(counts)@np.log(factors)-sum(counts)*np.log1p(eps)
def crossed(g,b,o,h,alpha=Q(1,20)):
    # (4/3)^g (1/3)^b 1^o (2/3)^h >= 1/alpha
    return 4**g*2**h*alpha.numerator>=3**(g+b+h)*alpha.denominator
def stopping(p,q,H,bet=1/3):
    # No sign mistakes, three point law good/rest/odd. Dynamic programming
    # on the active counts (good, rest), absorbing at first crossing.
    assert 0<=p and 0<=q and p+q<=1
    hits=[]
    Z=np.ones((1,1))
    g=np.arange(H+1)
    bound=g[:,None]*log(1+bet)+g[None,:]*log(1-bet)>=log(20)
    for n in range(1,H+1):
        y=np.zeros((n+1,n+1))
        y[1:,:-1]+=p*Z
        y[:-1,1:]+=q*Z
        y[:-1,:-1]+=(1-p-q)*Z
        hit=bound[:n+1,:n+1]
        y[hit]=0
        Z=y
        hits.append(1-Z.sum())
    return np.array(hits)
def main():
    rng=np.random.default_rng(28204)
    psi=np.array([0.,1.,1.,0.])/np.sqrt(2)
    for _ in range(1200):
        O=np.linalg.qr(rng.normal(size=(8,8)))[0]
        if np.linalg.det(O)<0:O[:,-1]*=-1.
        g=W@O@adj(W)@ANCHOR[:,1]
        check(g.T@J@g,0.)
        o=rng.uniform()
        v=g[2:6]*np.sqrt(1-o)
        r=np.vdot(v,v).real
        w=(r-abs(np.vdot(psi,v))**2)*2/3
        probs=np.array([r-w,w,o,1-o-r])
        assert probs@score<=1+1.e-11 and probs@factors<=1+1e-11
    for g,b,o,h in product(range(7),repeat=4):
        assert crossed(g,b,o,h)==(loge([g,b,o,h])>=log(20))
    # Least favourable Gaussian on the detected categories for an ideal source.
    null=np.array([.375,0.,.25,.375]);source=np.array([.5,0.,.25,.25])
    check(null@score,1.)
    check(null*factors,source)
    print('1200 random Gaussian and odd mixtures, 2401 exact small tables and the boundary law passed.')
    print('All examples synthetic. Likelihood-ratio growth %.9f nats per ideal start.'%(source@np.log(factors)))
    for counts in [(36,0,18,18),(36,1,18,17),(100,0,50,50),(80,0,40,80)]:
        print(counts,'e-value %.6f'%exp(loge(counts)), 'crossed now',crossed(*counts))
    print('Probability of at least one rejection by the given horizon, no sign errors')
    print('starts  ideal      95% kept   90% kept   80% kept   example Gaussian')
    paths=[]
    for p,q in [(v*.5,1-.75*v) for v in [1.,.95,.9,.8]]+[(.375,.375)]:
        P=stopping(p,q,400)
        assert min(np.diff(P))>=-1.e-12
        paths.append(P)
    for n in (40,72,100,150,200,300,400):
        print('%3d     '%n+'   '.join('%.6f'%P[n-1] for P in paths))
    assert max(paths[-1])<.05 and max(paths[-2])<.05
    threshold=-log(2/3)/(.5*log(4/3)-.75*log(2/3))
    print('Fixed bet positive mean log growth above %.10f'%threshold)
    for eta in [.81,.85,.90,.95,1.]:
        b=(5*eta-4)/(4-eta)
        growth=.5*eta*log(1+b)+(1-.75*eta)*log(1-b)
        assert growth>0
        Z=stopping(.5*eta,1-.75*eta,400,bet=b)
        print('Retention %.2f tuned bet %.6f, log growth %.8f, power by 400 %.7f'%(eta,b,growth,Z[-1]))
    # For eta at or below 0.8, the fixed factor with lambda=1/3 can have
    # negative typical log growth. This particular strategy targets eta=1.
    for P,q in [(paths[0],.9),(paths[0],.95),(paths[1],.9)]:
        n=np.flatnonzero(P>=q)
        print('First horizon at %.0f percent'%(q*100),int(n[0]+1) if len(n) else 'beyond 400')
if __name__=='__main__':main()
