"""R279. Synthetic inputs to the weighted sign test. No measured data."""
from math import sqrt,log
from gaps import exact
import numpy as np

def interval(n,hits,trials,alpha):
    assert 0<=hits<=trials and trials>0 and 0<alpha<1
    A,w,S=exact(n)
    C=max(2/A[(n-1)//2],S)
    low=2*(hits/trials-sqrt(log(1/alpha)/(2*trials)))-1
    return low,1-S*low,max(0,1-C*(1-S*low)) if S*low<=1 else None

def run():
    A,w,S=exact(8)
    print('8 levels, draw gaps 7,6,5,4 with probabilities',np.round(w*2/S,9))
    print(f'S {S:.9f}  C {max(2/A[3],S):.9f}  optimal hit rate {(1+1/S)/2:.9f}')
    for hits in [500000,660000,668000,670000]:
        v,d,f=interval(8,hits,1000000,.05)
        print(f'Illustration, {hits} hits in 1000000, visibility lower {v:.8f},',
              'inconsistent with assumptions' if f is None else f'overlap lower {f:.8f}')
    assert interval(8,668000,1000000,.05)[2]>.95
    assert interval(8,670000,1000000,.05)[2] is None
if __name__=='__main__':run()
