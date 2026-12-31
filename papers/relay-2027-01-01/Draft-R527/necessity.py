"""Independent classical side information, finite randomized controls."""
import numpy as np
from scipy.stats import binom
from math import sqrt,log,log2
from inverse import shape,six

def h(v):
    return 0. if v==0 or v==1 else -v*log2(v)-(1-v)*log2(1-v)
def line(v):return 4+(3*sqrt(3)-4)*v
def main():
    for v in np.linspace(0,1,1001):
        r=shape(v)
        d2=2*(1+2*r-2*r*r)*(1-r*r)**1.5/(1-r+r*r)
        assert 2-1e-12<=d2<=4+1e-12
        assert v*(1-v)-1e-12<=line(v)-six(v)<=2*v*(1-v)+1e-12
    rng=np.random.default_rng(52704)
    for _ in range(2000):
        joint=rng.dirichlet(np.full(14,.53)).reshape(2,7)
        p=joint.sum(0); mu=joint[1].sum()
        q=joint[1]/p
        I=h(mu)-p@np.array([h(z) for z in q])
        Y=p@np.array([six(z) for z in q])
        var=p@(q-mu)**2
        pe=p@np.minimum(q,1-q)
        delta=line(mu)-Y
        assert pe<=2*delta+1e-10 and I>=h(mu)-h(min(.5,2*delta))-1e-10
        assert var-1e-10<=Y-six(mu)<=2*var+1e-10
        assert I>=(Y-six(mu))/log(2)-1e-10
    print('1001 curvature and deficit checks. 2000 randomized joint laws passed.')
    print('Fair source. Symmetric label error, full score, exact bits, required bits')
    for err in (0.,.01,.05,.1,.2,.3,.5):
        y=(six(err)+six(1-err))/2
        cap=min(.5,2*(line(.5)-y))
        cert=max(0.,(y-six(.5))/log(2),1-h(cap))
        print(f'{err:.2f} {y:.8f} {1-h(err):.8f} {cert:.8f}')
    # Single independent test with fixed response laws. A cap on I applies
    # to each trial (or an iid common joint law), not a pooled hidden class.
    n=20000
    null=.5+(six(.5)+.25*log(2))/12
    success=.5+line(.5)/12
    threshold=int(binom.ppf(.99,n,null))+1
    print(f'At most 0.25 bits per independent preparation, nominal fair source')
    print(f'Upper win chance {null:.9f}. Reject from {threshold} wins in {n}.')
    print(f'False rejection at most {binom.sf(threshold-1,n,null):.9f}')
    print(f'Ideal full-label power {binom.sf(threshold-1,n,success):.9f}')
    print('Prospective design only, no new trials.')
if __name__=='__main__':main()
