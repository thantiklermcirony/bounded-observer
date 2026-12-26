"""Finite-size witnesses, random displacement channels and interference signs."""
from fractions import Fraction as F
from math import exp, factorial
import numpy as np

T=32
# Model Hi. e^(-1/3) > 7/10 by alternating lower sum.
assert sum((-F(1,3))**j/factorial(j) for j in range(4))>F(7,10)
assert F(1,3) > F(3,10)
assert F(9,4)+3*F(1,32)**2 < F(151,100)**2
assert F(50,151)>F(33,100)
high=F(7,10)*F(33,100)*F(5,6)**3*F(23,24)**16
low=F(8,T)**4
assert high>F(1,16) and low==F(1,256)
threshold=F(17,512)
error=F(11,2)*4*F(T,2*2**18)
minmargin=F(229,8192)
assert F(1,16)-threshold-error==threshold-low-error==minmargin
N=32768
u=N*minmargin**2/8
bound=1/sum(u**j/factorial(j) for j in range(17))
assert bound<F(41,1000)
print('Continuum bounds %.9f %.9f. Decision threshold %.9f'%(high,low,threshold))
print('Worst grid bias %.9f. Margin >= %.9f.'%(error,minmargin))
print('One-sided exponential tail %.9f (proved < 0.041)'%exp(-float(u)))
print('Trials',N,'coordinate bits',4*4*18,'plus one sign per trial')
# Finite matrices check the unconditional statistic including zero on failure.
rng=np.random.default_rng(204)
for test in range(512):
    n=5
    H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    A=(H+H.conj().T)
    A=A/np.linalg.norm(A,2)
    p=rng.normal(size=(n,4))
    p[0,:]=0
    x=rng.uniform(-60,60,4)
    phase=np.exp(1j*(p@x))
    B=phase[:,None]*A*phase.conj()[None,:]
    z=np.exp(1j*1.5*x[0])
    target=(z.conjugate()*(A@B)[0,0]).real
    score=0
    for s in (-1,1):
        K=(np.eye(n)+s*z*A)/2
        prob=np.linalg.norm(K[:,0])**2
        pos=(K.conj().T@((np.eye(n)+B)/2)@K)[0,0].real
        assert -1e-11<=pos<=prob+1e-11<=1+2e-11
        score+=s*(2*pos-prob)
    assert abs(target-score)<1.e-11
    # Grid characteristic function for four midpoint draws vs continuum.
    w=rng.uniform(-8.,8.)
    size=2**18
    a=w*T/2
    cont=np.sinc(a/np.pi)**4
    disc=(np.sinc(a/np.pi)/np.sinc(a/(np.pi*size)))**4
    assert abs(disc-cont)<4*abs(w)*T/(2*size)+1e-11
print('512 filter and grid consistency checks. All models synthetic.')
