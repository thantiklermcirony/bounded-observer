"""Sharp input boxes for the rational invariant. No numerical solver enclosure."""
from itertools import product
import numpy as np
from four import diamond,decode

def interval(x,delta,m=1):
    extrema=[]
    for signs in product((-1,1),repeat=4):
        R,A,B,C=x+np.asarray(signs)*delta
        denominator=2*A*B-R*C
        if denominator<=0:return None
        extrema.append(m*m*A*B/denominator)
    return min(extrema),max(extrema)
def main():
    print('Fixed absolute field error 1e-9 on each of four signals, m=1')
    print('width     true K       central K     interval at simulated readings  resolution for 5% of central reading')
    good=[]
    for L in [.12,.08,.06,.04,.03,.02,.015,.01,.008,.00625,.004]:
        x=diamond(144,L)[-1,-1,4:8]
        K=decode(x)[2]
        bounds=interval(x,1.e-9)
        bottom,top=0.,1.
        for _ in range(90):
            e=(bottom+top)/2
            candidate=interval(x,e)
            if candidate and candidate[0]>=.95*K and candidate[1]<=1.05*K:bottom=e
            else:top=e
        if bounds:
            assert bounds[0]<=K<=bounds[1]
            err=max(abs(q/(5/6)-1) for q in bounds)
            good.append((err,L))
        print('%8.5f   %.6f       %.6f      %24s    %.3g'%(L,5/6,K,
            ('[%.7f, %.7f]'%bounds) if bounds else 'unresolved',bottom))
    assert bounds is None and len(good)>=5
    print('Smallest worst relative difference vs true corner on this grid %.5f at width %.5f'%min(good))
    print('These intervals price readout error only. Finite duration also biases central K.')
    L=.008
    D=diamond(144,L)[-1,-1,4:8]
    m1=decode(D)[2]
    m2=decode(D*np.array([2.,3.,4.,6.]))[2]
    m3=decode(D*np.array([2.,3.,4.,7.]))[2]
    assert abs(m2-m1)<1.e-12 and abs(m3-m1)>.04
    print('Original %.6f, factorable gains %.6f, arbitrary gains %.6f'%(m1,m2,m3))
if __name__=='__main__':main()
