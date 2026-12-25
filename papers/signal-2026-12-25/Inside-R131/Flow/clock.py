"""Finite clock to dial sweep. Exact budgets, then small Fourier tests."""
from fractions import Fraction as Q
from cmath import exp
from math import sin, pi, comb

if not __debug__: raise RuntimeError('Enable assertions')
p=Q(5,10**11)
M=2**74
R=2**16
tau=Q(1,R)
sigma=Q(1,10**14)
N=10**23+2*10**19
u=Q(22,7)
assert u*R<2**80 and 1+u<6*Q(7,8)
# Twisted discrete difference of order 12 and the wrapped chord estimate.
a=36*u*R/M
bad=(a/sigma)**24
outside=p/Q(64**24)
residual2=a*a+(1+u)**2*R**2*outside
assert residual2<Q(16,10**32)
print('Clock label bits',74,'states',M,'maximum time',(M-1)//R,'plus fraction')
print('Per-shot frequency miss upper',f'{float(bad):.8g}',
      'outside band',f'{float(outside):.8g}')
print('Union bound over',N,'trials',f'{float(N*(bad+outside)):.8g}')
print('RMS additive constraint error below 4e-16')
assert N*(bad+outside)<Q(1,10**9)
assert Q('.0088')+N*(bad+outside)<Q('.009')
assert (M-1)*tau<2**58
assert 1024*p<Q(6,10**8)

# Fractions for the discrete finite support normalization.
for n in (32,64,128):
    assert n>24
    mass=n*Q(comb(24,12),2**24)
    window=[sin(pi*j/n)**12/float(mass)**.5 for j in range(n)]
    assert abs(sum(x*x for x in window)-1)<1e-13
    for index in range(-23,24):
        s=index/9
        grid=[2*pi*k/n for k in range(-n//2,n//2)]
        weights=[abs(sum(v*exp(-1j*j*(s+w)) for j,v in enumerate(window)))**2/n for w in grid]
        assert abs(sum(weights)-1)<1e-12
        # Check low orders robust to rounding in floating point.
        for degree in (1,2,3):
            moment=sum(p*abs(1-exp(1j*(s+w)))**(2*degree) for p,w in zip(weights,grid))
            assert moment <= (12*pi/n)**(2*degree)+1e-12
        if abs(s)<=1:
            assert sum(p*(w+s)**2 for p,w in zip(weights,grid))<(36*pi/n)**2
print('141 finite clock grids, normalization and chord moments passed')
