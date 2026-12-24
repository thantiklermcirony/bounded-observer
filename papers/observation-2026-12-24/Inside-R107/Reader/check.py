"""Exact resource tables, independent phase check and a grid on the decision gap."""
from fractions import Fraction as F
import math
import numpy as np
one=F(1)
pi=F(22,7)
A=10**60
kap=F(1,10**5)
r=10**43
N=2**24
K=10**28
w=F(1,10**4)
delta=w/2
Gmax=10**16
S=10**13
peak=4/(3*w)
assert pi/(8*kap)*(N-1)*peak<=Gmax
assert (1+F(3,100))**2>1 and 37*F(54,100)**6<1 and 13<F(24,10)**3
# Decision band
assert F(6,10)*F(66,10)<4
Fq=(F(1003,997))**3
assert Fq<F(1019,1000) and F(106,100)/Fq>F(1041,1000)
print('Q read ceiling on E %.9f, floor on B %.9f'%(Fq,F(106,100)/Fq))
# Smearing integrals by exact polynomial moments
def integrate_even(c):return sum(a*F(2,2*i+1) for i,a in enumerate(c))
assert F(15,16)*integrate_even([1,-2,1])==1
assert F(15,16)**2*integrate_even([1,-4,6,-4,1])==F(5,7)
assert F(15,4)**2*integrate_even([0,1,-2,1])==F(15,7)
assert 3*F(15,7)*F(5,7)**2<9
for j,budget in enumerate((10**12,10**17,10**22)):
    assert peak*max(pi,pi*(N-1))*(2*pi/w)**j<budget
assert (2*pi/delta)<2*10**5
D1=2*10**5+4*10**17
D2=(2*10**5)**2+4*(2*10**17*D1+10**22)
band=F((2+4*10**12)*D2,K**2)
photon=4*(F(8*A*Gmax,r**2)+F(4*A*Gmax**2,r**3))
assert band+photon<F(1,10**6)
assert (pi/(N+1))**2*(1+F(4,N+1))<F(12,N*N)
read=F(3*12,16*N*N)*(16*10**4)**2
assert read<F(21,10**5)
assert read+band+photon<F(1,1000)
for name,b in [('Clock vector error',band),('Field vector error',photon),('Three-bin error',read),('Total probability loss',read+band+photon)]:print(name,'<= %.10g (rounded)'%b)
# Energy and expansion
Mmax=8*Gmax*kap
Umax=F(4*A*Gmax**2,r**3)
assert Mmax<10**12 and Umax<1
assert F(2*10**12+11)<3*(S-1)
assert pi*K+S+pi*peak+Mmax+1<4*10**28
assert 6**6*4*10**28<2*10**33
src=6*kap**2*9+F(2*10**33*27,32**3*A**2)
assert src<F(6,10**9)
assert F(1,37)-src>F(1,40)
assert 40*src<F(1,10**6)
assert (min(F(2,4)+2*F(-1,16),one))==F(3,8)
logR=(F(16,10**6)/F(3,8)+F(2,10**6))/6
assert logR<F(1,10**5)
z=4*(w+delta)+F(2,10**5)
assert z/(1-z)<F(7,10**4)
assert F(7+9,10**4)<F(3,1000)
print('Extra energy scaled ceiling %.7g, log scale error %.7g'%(src,logR))
# Discrete pointer simulation at smaller widths checks the wrap and normalization.
for n in (32,129,1024):
    j=np.arange(n)
    v=np.sqrt(2/(n+1))*np.sin(np.pi*(j+1)/(n+1))
    for x in (.017,.025,.235,.5,.999):
        bins=abs(np.fft.ifft(v*np.exp(-2j*np.pi*j*x)))**2*n
        moment=np.dot(bins,4*np.sin(np.pi*(j/n-x))**2)
        assert abs(bins.sum()-1)<1e-12
        assert abs(moment-(2-2*np.cos(np.pi/(n+1))-2*v[0]*v[-1]*np.cos(2*np.pi*n*x)))<1e-12
        assert moment<12/n**2
# Quadratic-free comparison in register matches the geometric statistic.
best=100
for v in np.linspace(2,3,101):
    w=np.linspace(-3,3,601)
    z=np.sqrt(1+(w[:,None]+v*np.arange(-1,2))**2)
    q=((z[:,0]+z[:,2])/(2*z[:,1]))**2
    best=min(best,q.min())
    rr=(z/z[:,1:2])**2
    dd=4.12-rr[:,0]-rr[:,2]
    assert np.all(((dd<0)|(4*rr[:,0]*rr[:,2]>dd**2))==(q>1.03))
assert abs(best-(1+(math.sqrt(52)-6)/20))<1e-12
print('15 finite pointer simulations, 60701 turning triples. Minimum Q %.9f'%best)
print('PASS')
