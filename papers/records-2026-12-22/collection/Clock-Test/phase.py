"""Use only endpoint equilibrium weights and finite clock readings on distinct paths."""
from coupled import *
import math
from numpy.polynomial.legendre import leggauss

def equilibrium(n):
    bs=[]
    for x in (0.,log(2)):
        spec=levels(n,coupling(x,0))
        f=np.log([partition(spec,T,q) for q in range(5)])
        # Charge readings recovered entirely from adjacent one-step sharing odds.
        rhos=np.r_[2*(f[1]-f[0]),np.diff(f,2)]
        bs.append(-np.array([.5*rhos[0]+sum(rhos[1:q])+.5*rhos[q] for q in (1,2,3)]))
        assert max(abs(bs[-1]+(f[2:]-f[:-2])/2))<1.e-11
    return bs[1]-bs[0]

def ratio(y):return (y[2]-y[1])/(y[1]-y[0])
def ticks(n,q,s,side,h):
    w=.27/s
    model=History(n,q,side,log(s),w)
    t=h*np.arange(1,9)
    obs=model.follow(t,tol=5.e-12)
    # d(0)=d'(0)=0. Extrapolate d(t)/t^2 using subsets of the position data.
    def extrap(d):
        ix=np.arange(1,len(d)+1)
        wt=np.array([(-1)**(j-1)*math.comb(len(d),j) for j in ix])
        return 2*w*w*(wt@d)
    a=obs[:,1]/t**2
    return np.array([extrap(a[:6]),extrap(a[1::2]),2*w*w*a[0]])
def test(n,ng,side):
    x,w=leggauss(ng)
    total=0.
    for u,weight in zip(x,w):
        s=1.5+.5*u
        acc=np.array([ticks(n,q,s,side,.0012) for q in range(5)])
        total+=T*K*(2*s)*(.5*weight)*(acc[2:]-acc[:-2])
    return total.T

def fmt(row):return ' '.join(f'{x:.8f}' for x in (*row,ratio(row)))
def main():
    print('cut Y1 Y2 Y3 shape from endpoints')
    for n in (4,6,7,8,9,10,12):
        print(n,fmt(equilibrium(n)),flush=True)
    print('cut quadrature side estimate Y1 Y2 Y3 shape')
    for n,g,side in [(5,4,'left'),(5,8,'right'),(8,7,'left'),(8,7,'right')]:
        ref=equilibrium(n)
        for name,est in zip(('six_ticks','four_ticks','one_tick'),test(n,g,side)):
            print(n,g,side,name,fmt(est),flush=True)
            if name=='six_ticks':
                assert np.max(abs(est-ref))<2.e-6
                assert abs(ratio(est)-ratio(ref))<.0001
if __name__=='__main__':main()
