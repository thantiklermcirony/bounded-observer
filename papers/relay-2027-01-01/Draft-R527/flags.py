"""Two calibrated binary optima, domain tests and exact selector entropy cost."""
from math import log2, sqrt, fsum, hypot
from scipy.optimize import brentq
from inverse import frame, predicted, shape
P=2*sqrt(2)
T=3*sqrt(3)
def top(x):
    assert 2-1e-11<=x<=P+1e-11
    return frame(max(2,min(x,P)))[1]
def slope(x):
    r=shape(sqrt(max(0,min(1,x*x/4-1))))
    return (1+r)*sqrt(1+2*r*(1-r))
def chord(x):
    return 4+(x-2)*(T-4)/(P-2)
def entropy(p):
    return -fsum(q*log2(q) for q in (p,1-p) if q>0)
def branch(x,q):
    return max(((1-q)*top((x-q*t)/(1-q))+q*top(t),t) for t in [2.,P])
def cost(x,y):
    """x,y are exact binary optima. Returns entropy, minority, endpoint."""
    lower=max(4.,x*sqrt(27/8))
    if not 2<=x<=P or y<lower-1e-11 or y>chord(x)+1e-11:
        raise ValueError('incompatible with model of flagged sectors')
    if y<=top(x):return 0.,0.,2.
    cap=min(x-2,P-x)/(P-2)
    q=cap if abs(y-chord(x))<1e-11 else brentq(lambda q:branch(x,q)[0]-y,0,cap)
    return entropy(q),q,branch(x,q)[1]

def run():
    import numpy as np
    from scipy.optimize import minimize_scalar
    rng=np.random.default_rng(52731)
    opt=brentq(lambda x:slope(x)-(T-4)/(P-2),2,P)
    print('Maximum gap between common tag and single source')
    print(f'x={opt:.9f} weight={(opt-2)/(P-2):.9f} gap={chord(opt)-top(opt):.9f}')
    print('Bell fraction, hidden 4, hidden 6, visible 4, visible 6, single-source 6 ceiling, bits')
    for p in [.1,.25,.5,.75,.9]:
        x=2+(P-2)*p
        y=chord(x)
        h,q,t=cost(x,y)
        assert abs(h-entropy(p))<1e-9
        print(' '.join(f'{z:.8f}' for z in [p,predicted(4,1,p),predicted(6,1,p),x,y,top(x),h]))
    x=(2+P)/2
    print('Same four-score, varying six-score. Six-score, minimal minority probability, minimal bits')
    for p in (.1,.25,.5,.75,1.):
        y=(1-p)*top(x)+p*chord(x)
        h,q,t=cost(x,y)
        print(f'{y:.8f} {q:.8f} {h:.8f}')
    # Compare explicit optimal two-sector constructions against arbitrary mixtures.
    for k in (2,3,5,9):
        for _ in range(500):
            prob=rng.dirichlet([.65]*k)
            sectors=2+(P-2)*rng.uniform(0,1,k)
            x=prob@sectors
            y=prob@[top(u) for u in sectors]
            bound,q,t=cost(x,y)
            assert bound<=-prob@np.log2(prob)+1e-8
            assert max(prob)<=1-q+1e-9
            assert abs(y-((1-q)*top((x-q*t)/(1-q))+q*top(t)))<1e-9
    print('2000 random mixtures and attaining two-sector witnesses passed')
    # Recover the sharp upper envelope and verify endpoint changes.
    for x in np.linspace(2.005,P-.005,51):
        assert top(x)<chord(x)
        cap=min(x-2,P-x)/(P-2)
        for p in np.linspace(.01,.99,20):
            y=top(x)+p*(chord(x)-top(x))
            h,q,t=cost(x,y)
            assert q<cap
            assert abs(branch(x,q)[0]-y)<1e-9
            for small in [q/5,.8*q]:
                # A dominant sector of larger mass is impossible.
                assert branch(x,small)[0]<y
    print('1020 entropy inversions verified')
if __name__=='__main__':run()
