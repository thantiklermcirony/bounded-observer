"""R54. Exact arithmetic for the joint guarantee and numerical checks of
the ideal multi-reader law. Python, NumPy. No independence assumption.
"""
from fractions import Fraction as F
from math import comb, pi, exp, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
p=F(22,7)
r=F(1,50)
radial=F(1024,45045)
i0=sum(F((-1)**j*comb(12,j),2*j+3) for j in range(13))
c=[(-1)**j*comb(6,j)*2*j for j in range(7)]
i1=sum(F(c[j]*c[k],2*j+2*k+1) for j in range(1,7) for k in range(1,7))
i2=sum(F(c[j]*c[k]*(2*j+1)*(2*k+1),2*j+2*k-1)
       for j in range(1,7) for k in range(1,7))
norm=10**3/(12*radial**2)
v0,v1,v2=norm*i0,norm*i1/r**2,norm*i2/r**4
assert v1*v2<160000**4
assert v0<1500 and v1<82000000
assert 7**4*1000 < (18*(7+2))**3
W=F(59,4000)
B=160000*W/(8*6000)
phi=B**2/2+radial*(v0+v1/10)/(16*6000**2)
assert phi<F(2,1000)
print('Upper bounds on receiver displacement path and self-phase',float(B),float(phi))
D0=F('614.5675')
eps=F('0.00053')
assert p*F('0.201')/(2*D0)<eps
assert 6000*p/(2*D0)<16
assert 2*1099**2>9394*16**2+1
G=F(34301,6000**2)
bound=G/2+4*F(2,1000)**2+1000*eps**2/4+F(2,10**7)
assert 1-bound>F('0.99943')
print('M <= 1000 lower certificate',float(1-bound))
joint=G/2+2*F(2,1000)**2+1000*eps**2/4+F(2,10**7)
print('Joint moment lower certificate for 1 to 1000',float(1-joint))
assert 1-joint>F(999445,1000000)
print('Exact tuning any finite M lower certificate',float(1-bound+1000*eps**2/4))

def all_correct(M,g,ph,e):
    # Exact finite formula evaluated numerically in a binomial basis.
    s=M-2*np.arange(M+1)
    weights=np.array([comb(M,j)/2**M for j in range(M+1)])
    x=weights*np.exp(1j*(ph*s*s/M+e*s/2))
    return (x.conj()@(np.exp(-g*(s[:,None]-s)**2/(4*M))@x)).real

def marginal(M,g,ph,e):
    return (1+exp(-g/M)*np.cos(e)*np.cos(4*ph/M)**(M-1))/2

def pair(M,g,ph,e):
    return (1+exp(-4*g/M)*np.cos(2*e)*np.cos(8*ph/M)**(M-2))/2

def limit(g,ph,q):
    den=1+4*ph**2+g
    return exp(-q**2/(4*den))/sqrt(den)

# Full qubit enumeration checks tiny cases and both bit values.
for M in range(1,8):
    basis=np.arange(1<<M)
    signs=1-2*((basis[:,None]>>np.arange(M))&1)
    s=signs.sum(axis=1)
    for g,ph,e in ((.13,.2,.3),(.000953,.002,-.00053)):
        for t in (-1,1):
            vec=np.exp(1j*(ph*s*s/M+t*(e-pi/2)*s/2))*2**(-M/2)
            rho=np.outer(vec,vec.conj())*np.exp(-g*(s[:,None]-s)**2/(4*M))
            Y=np.array([[0,-1j],[1j,0]])
            proj=(np.eye(2)+t*Y)/2
            alltest=proj.copy()
            for _ in range(1,M):
                alltest=np.kron(alltest,proj)
            first=np.kron(np.eye(2**(M-1)),proj)
            assert abs(np.trace(rho@alltest)-all_correct(M,g,ph,e))<1e-13
            if M>=2:
                both=np.kron(np.eye(2**(M-2)),np.kron(Y,Y))
                assert abs(np.trace(rho@both)-pair(M,g,ph,e))<1e-13
            assert abs(np.trace(rho@first)-marginal(M,g,ph,e))<1e-13

print('All finite register checks passed.')
print('Ideal examples at upper parameter magnitudes (not interval claims)')
for q in (0.,.3,1.):
    print('q =',q,'limit',format(limit(float(G),.002,q),'.9f'))
    for M in (1,10,100,1000):
        v=all_correct(M,float(G),.002,q/sqrt(M))
        f=marginal(M,float(G),.002,q/sqrt(M))
        assert v+1e-12>=1-M*(1-f)
        assert v<=f+1e-12
        assert 1-v<=float(G)/2+2*.002**2*(1-1/M)+q*q/4+1e-12
        if M==1000:
            assert abs(v-limit(float(G),.002,q))<1e-3
        print(f'{M:4d}  all {v:.9f}  one {f:.9f}')

print('Sensitivity to fixed nonzero miscalibration 0.1 rad')
for M in (1,10,100,1000):
    z=all_correct(M,float(G),.002,.1)
    print(f'{M:4d}  all {z:.9f}  one {marginal(M,float(G),.002,.1):.9f}')
assert z<.09

print('Checking finer certificate and majority reserve')
# See the separate Wave/check.py --fine proof of the phase bound.
assert 1-G/2-2*F('.002')**2-10**9*F('1e-7')**2/4-F('2e-7')>F('.999512')
# Absolute e <= 0.1 and at least 1000 voters. Ties counted against.
for M in (1000,1000000,10**9):
    mean=F('0.995')*(1-(G+8*F('.002')**2)/M)
    variance=(1-mean**2+4*G+32*F('.002')**2)/M
    fail=variance/mean**2+F('2e-7')
    assert fail<F('0.000015')
    print(M, 'majority failure below',format(float(fail),'0.11f'))

x=F(1,20)
lo=1-x**2/2
hi=lo+x**4/24
reserve=G/2+2*F('.002')**2+F('2e-7')
print('All correct at 0.1 rad, rigorous interval',
      float(lo**2000-reserve),float(hi**2000+reserve))
assert lo**2000-reserve>F('.0814') and hi**2000+reserve<F('.0826')
y=F(1,10)
lo=(1+(1-y*y/2)*(1-(G+8*F('.002')**2)/1000))/2-F('2e-7')
hi=(2-y*y/2+y**4/24)/2+F('2e-7')
print('One correct at 0.1 rad, rigorous interval',float(lo),float(hi))
assert lo>F('.99749') and hi<F('.99751')
