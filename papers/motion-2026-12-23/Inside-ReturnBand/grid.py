"""Verify the live example against the scalar laws and a full cosine reconstruction."""
from math import pi,sqrt
import numpy as np
from multiplicity import matrix_case,amplitude

def rate(n,r):
    s=np.sin(pi*r)**2;c=1-s
    return ((c+s/4096)*(c+s*((n*(sqrt(2)-1))%1)**2/4096))**10

def reconstruct(grid,s):
    K=len(grid)-1
    samples=np.concatenate((grid,grid[-2:0:-1]))
    coeff=np.fft.rfft(samples)/(2*K)
    assert np.max(np.abs(coeff.imag))<1e-14
    assert np.linalg.norm(np.fft.fft(samples)/(2*K))<=np.max(np.abs(grid))+1e-14
    y=coeff.real.copy();y[1:K]*=2
    return np.cos(2*pi*np.outer(s,np.arange(K+1)))@y

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    K=642
    grid=np.arange(K+1)/(2*K)
    diff=lambda t:rate(7,32*t)-rate(1,32*t)
    assert np.max(np.abs(diff(np.arange(33)/32)))<1e-14
    x=np.arange(2001)/2001
    actual=diff(x)
    assert np.max(np.abs(actual-reconstruct(diff(grid),x)))<1e-12
    assert np.max(np.abs(actual))<sqrt(2*K)*np.max(np.abs(diff(grid)))
    for n in [1,7]:
        A,p,a,L=matrix_case((n-1,1),[0.,sqrt(2)-1],1)
        assert L==32
        for r in [0,.07,.13,.32,.72,1]:
            B=amplitude(A,r).reshape(len(A[0]),-1)
            assert np.linalg.norm(B.conj().T@B-rate(n,r)*np.eye(len(B)))<1e-12
    print('Spacing 32, two turns. All 33 scheduled checks agree.')
    print('At 7 percent of the first interval, %.4f%% versus %.4f%%, difference %.3f per million.'%
          (rate(1,.07)*100,rate(7,.07)*100,diff(.07/32)*1e6))
    print('643 calibrated grid samples reconstruct the load difference at 2001 other grid times to 1e-12.')
