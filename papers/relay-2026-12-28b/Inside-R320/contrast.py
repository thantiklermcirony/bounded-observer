"""R320 static test at fixed contrast, including rank loss under reciprocal control."""
from math import comb,pi
import numpy as np
from pattern import matrix,parity
assert __debug__


def diff(d,r):
    w2=[comb(2*j,j)*comb(2*d-2*j,d-j)/4**d for j in range(d+1)]
    assert abs(sum(w2)-1)<1.e-13
    x=np.diff(np.r_[r,r[:d]],n=d)
    denom=sum(w*np.roll(r,-j) for j,w in enumerate(w2))
    return 2*comb(2*d,d)/16**d*np.mean(x**2/denom)


def limit(d,A):
    t=2*pi*np.arange(4096)/4096
    q=A/(1+np.sqrt(1-A**2))
    deriv=sum(2*np.real((1j*m)**d*np.exp(1j*m*t))*q**m for m in range(1,90))
    deriv*=(1+q*q)/(1-q*q)
    return 2*comb(2*d,d)/16**d*np.mean((1-A*np.cos(t))*deriv**2)


A=.6
print('N=1-0.6 cos kx. Compliance loss in channel 1 divided by k^(2d)')
print('d  L=16          L=32          L=64          L=128         limit')
checks=0
for d in range(1,7):
    rates=[]
    for L in (16,32,64,128):
        k=2*pi/L
        t=k*np.arange(L)
        for r,expected in [(1/(1-A*np.cos(t)),d),(1+A*np.cos(t),min(d,2)),
                  (1+.2*np.cos(t)+.25*np.sin(2*t),min(d,4)),
                  (1+.5*(-1.)**np.arange(L),1)]:
            M=matrix(*parity(d),r)[0]
            assert abs(diff(d,r)-M[0,0])<2e-12
            assert np.linalg.norm(matrix(*parity(d,True),r)[0])<2e-12
            # Rank through the omitted column, avoiding squaring the condition number.
            x,U=parity(d)
            w=np.linalg.qr(U,mode='complete')[0][:,-1]
            B=r[(np.arange(L)[:,None]+np.arange(d+1))%L]@(w[:,None]*U)
            assert np.linalg.matrix_rank(B,tol=1.e-12)==expected
            checks+=1
        rates.append(diff(d,1/(1-A*np.cos(t)))/k**(2*d))
    v=limit(d,A)
    print(d,' '.join('%.7e'%x for x in rates+[v]))
    assert abs(rates[-1]/v-1)<.06
print(checks,'finite-contrast rank and direct inverse checks passed.')
