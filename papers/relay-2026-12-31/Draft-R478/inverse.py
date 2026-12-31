"""Which combinations of hidden times vanish? A calibrated character test.
Only the weight design and Monte Carlo demonstration use NumPy arithmetic.
The filter response, separation and risk checks use integer intervals.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb
from clock import I,U,as_i,modes,times
import numpy as np

CO=modes()
TARGET=(-1,0,1,0,0)
Z=CO[TARGET][1]
WIDTH=128
SCALE=1<<36


def design():
    z=np.array([complex(x.middle(),y.middle()) for a,(x,y) in CO.values()])
    a=np.array([v.middle() for v,z in CO.values()])
    ideal=np.array([int(k==TARGET) for k in CO],float)
    B=z[:,None]**np.arange(WIDTH)
    f=np.linalg.lstsq(B,ideal/a,rcond=None)[0]
    # Signed pair of integers, common denominator SCALE
    return [(int(round(x.real*SCALE)),int(round(x.imag*SCALE))) for x in f]


def check(taps):
    norm=sum(x*x+y*y for x,y in taps)
    assert 100*norm < 113*SCALE**2
    residual=0
    for k,(a,z) in CO.items():
        # Horner evaluation of the actual filter polynomial at each mode
        x=y=as_i(0)
        for p,q in reversed(taps):
            x,y=times(z,(x,y))
            x,y=x+p,y+q
        x,y=a*x/SCALE-int(k==TARGET),a*y/SCALE
        residual+=x.size().hi+y.size().hi
    assert residual*10**8<U
    x,y=as_i(1),as_i(0)
    for _ in range(32):
        x,y=times((x,y),Z)
        assert (2-2*x).lo*10000>121*U
    print("128 complex weights, squared norm < 1.13, response error < 10^-8")
    print("All 32 nonzero absolute rates have chord distance > 0.11")


def confidence():
    # Candidate third row T*p + U*q, with p,q between 1 and 3.
    # Total of 7 factors available; 14 replicas per delay.
    delta=Q(1,10**8)
    bias=(1+delta)**7-1
    assert bias<Q(1,10**6)
    assert ((1+delta)**2+Q(113,1400))**7<2
    assert Q(2,256)*Q(100,11)+bias<Q(8,100)
    err=Q(2,256)/Q(42,100)**2
    assert err<Q(1,20)
    bad=sum(comb(13,j)*Q(1,20)**j for j in range(7,14))
    assert 9*bad<Q(1,50000)
    print("Per-block wrong decision < 1/20. Nine decisions, total failure < 1/50000.")
    print("Upper budget for 3 banks, using only coefficients actually needed:",
          7*WIDTH*14*256*13)


def demo(taps):
    # Synthetic signs drawn directly from the conditional physical law.
    # Decoder sees sums per delay and block labels only.
    rng=np.random.default_rng(478)
    weights=np.array([complex(p,q)/SCALE for p,q in taps])
    candidates=list(product(range(1,4),repeat=2))
    a=np.array([v.middle() for v,z in CO.values()])
    z=np.array([complex(x.middle(),y.middle()) for _,(x,y) in CO.values()])
    grid=(z[:,None]**np.arange(1700)) * a[:,None]
    prob=(1+grid.sum(axis=0).real)/2
    assert 0<prob.min() and prob.max()<1
    votes=np.zeros(9,dtype=int)
    answers=[]
    for _ in range(13):
        T,V=rng.integers(0,256,size=(2,256))
        def bank(time,r):
            p=prob[time[:,None]+np.arange(WIDTH)]
            draws=rng.binomial(14,p,size=(r,256,WIDTH))
            return ((2*draws-14)@weights)/14
        left=bank(T,3).cumprod(axis=0)
        right=bank(V,3).cumprod(axis=0)
        third=bank(2*T+3*V,1)[0].conj()
        values=np.array([(left[p-1]*right[q-1]*third).real.mean()
                         for p,q in candidates])
        votes+=values>.5
        answers.append(values)
    print("Synthetic trial: coefficient pair, positive blocks out of 13")
    for k,count in zip(candidates,votes):
        print(k,count)
    assert [k for k,v in zip(candidates,votes) if v>=7]==[(2,3)]


if __name__=='__main__':
    taps=design()
    check(taps)
    confidence()
    demo(taps)
