"""R80 follow-up. Restore a finite reverse rate at the storage position."""
from math import sqrt,exp,log1p
import numpy as np
from scipy.linalg import solve_continuous_lyapunov,expm
if not __debug__:
    raise RuntimeError('Enable assertions')

def close(a,b):
    np.testing.assert_allclose(a,b,atol=3e-10,rtol=3e-10)

def cycle(R,k):
    n=9
    g=np.sqrt(np.arange(1,n)*np.arange(n-1,0,-1))
    A=-1j*(np.diag(g,1)+np.diag(g,-1))
    A[-1,-1]=-k/2
    P=np.zeros((n,n))
    P[-1,-1]=1
    start=solve_continuous_lyapunov(A,-P[::-1,::-1])
    back=solve_continuous_lyapunov(A,-P)
    close(back,np.eye(n)/k)
    close(np.trace(start),n/k+134*k/735)
    # Linear equation for active density and stored probability, no coherences at the sink.
    h=k/R
    L=np.block([[np.kron(A,np.eye(n))+np.kron(np.eye(n),A.conj()),h*P.reshape(-1,1)],
                [k*P.reshape(1,-1),np.array([[-h]])]])
    ss=np.r_[np.eye(n).ravel(),R]/(n+R)
    close(L@ss,0)
    assert np.linalg.matrix_rank(L)==n*n
    close(ss[-1],(1/h)/(1/h+np.trace(back)))
    if R==9 and k==1:
        rho=np.r_[P[::-1,::-1].ravel(),0]
        close(expm(20000*L)@rho,ss)
    return np.trace(start).real,ss[-1],exp(-100*h)

for R in (1,9,891,9000,90000):
    for k in (.4,1.,7.,20.):
        cycle(R,k)
print('20 bidirectional examples. First arrival, return time, unique steady occupation and cycles passed.')
print('One direct long-time propagation passed. Time in inverse hop units.')
for R in (891,9000,90000):
    k=min(sqrt(9*735/134),-R*log1p(-.01)/100)
    arrival,p,survive=cycle(R,k)
    assert survive>=.99-1.e-14
    grid=np.linspace(.001,-R*log1p(-.01)/100,20001)
    closed=9/k+134*k/735
    close(closed,arrival)
    assert (9/grid+134*grid/735).min()>=closed-1.e-13
    print('Ratio %5d. Rate %.8f. Mean first wait %.8f. Ready %.8f. Uninterrupted 100 %.8f.'%(R,k,arrival,p,survive))
k=sqrt(9*735/134)
print('At unconstrained fastest rate and ratio 891, uninterrupted 100 %.8f.'%cycle(891,k)[2])
