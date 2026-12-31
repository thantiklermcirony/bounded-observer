"""Fixed-sample design. Prospective only. No observed trials."""
from math import log2, sqrt
from scipy.stats import binom
from scipy.optimize import minimize_scalar
from examples import one, B, J, r

def ceiling(p,eta):
    m=1-p+p*eta
    return m*one(p*eta/m)[1]+p*(1-eta)*B

def full(p):
    return 4*(1-p)+p*B

def test(p,eta,n,eps=0):
    h0=.5+ceiling(p,eta)/12+eps
    h1=.5+full(p)/12-eps
    k=int(binom.ppf(.99,n,h0))+1
    assert binom.sf(k-1,n,h0)<=.01 and binom.sf(k-2,n,h0)>.01
    print(f'{p:.4f} {eta:.1f} {eps:.4f} {n:6d} {k:6d} {h0:.10f} {h1:.10f} '
          f'{binom.sf(k-1,n,h0):.9f} {binom.sf(k-1,n,h1):.9f}')

def entropy(p):
    return 0. if p==0 else -p*log2(p)-(1-p)*log2(1-p)
if __name__=='__main__':
    print('Null and power at fixed designs, size <= .01 per design')
    print('prior eta eps rounds wins ceiling target size power')
    test(.5,1,20295)
    test(.5,.5,55000)
    test(.5,.5,125000,.001)
    for eta in [1,.5]:
        f=lambda p:(ceiling(p,eta)-full(p))/12
        opt=minimize_scalar(f,method='bounded',bounds=(0,1))
        print(f'eta {eta:.1f} maximum probability gap near prior {opt.x:.6f} is {-opt.fun:.8f}')
    test(.6,.5,50000)
    g=2-r
    c=sqrt((g/4+2*r)/g**2)
    print('Mean deficit, error cap, minimum log2 dimensions each, minimum total correlation in bits')
    print('Three readers, 16 bits, same mean deficit separately for each reader')
    for d in [0,1e-8,1e-6,1e-5,1e-4,1e-3,.01]:
        e=min(.5,c*sqrt(d))
        h=entropy(e)
        print(f'{d:.2e} {e:.9f} {16*(1-h):.7f} {max(0.,32-48*h):.7f}')
    print('Fair source, memory-only finite errors. True score, trace bound, square-root bound, best')
    for y in [4.53,4.55,4.58,4.59,4.595,4.598,J]:
        trace=.5*(1-max(0,(y-ceiling(.5,.5))/(B/4)))
        finite=c*sqrt(J-y)
        print(f'{y:.10f} {trace:.8f} {finite:.8f} {min(trace,finite):.8f}')
    print('Exact archive dimensions and relative entropy in bits at k=3, n=16')
    assert (2**16)**3==2**48 and log2(2**48/2**16)==32
    print('65536 per reader. 32 bits of total correlation. No heat assigned.')
