"""Uniform estimates for a finite two-register field comparison (exact fractions)."""
from fractions import Fraction as Q
from math import factorial
if not __debug__:raise RuntimeError("Enable assertions")

def up(x,d=8):
    return str(-((-x*10**d)//1))+' / 10^'+str(d)
t=Q(3,20)
dphi=Q(3,200)
k2=144
K0=Q(1,50)
M1=Q(1,2)
rho=Q(1,25)
eta=12
Ga,Gb=32,8192
c=Q(1,4000)
bm=c/(3*4096)
gamma=3*bm*Gb
beta=bm*Ga/2
assert gamma==Q(1,2000)
assert 2*bm*(2*Gb+Ga*gamma/2)<Q('.001')
assert Gb>Ga*gamma/2
print('Mean added coefficient',gamma,'maximum added coefficient < 1/1000')
H,h=Q(607,1920),Q(1,12)
xi=Q(1,20000)
assert Q('.482')<H+2*h-xi<H+2*h+xi<Q('.484')
assert Q(229,5760)+(H+h)*xi*2/3<rho
P2lo=Q(247,9000)-4*(H+h)*xi/3-K0/3
assert P2lo>Q('.14')**2 and Q(247,9000)+4*(H+h)*xi/3<Q('.17')**2
# Bootstrap through t=.15. e^(.5 t) <= 1/(1-.5t).
assert 1/(1-t/2)<Q('1.09')
assert 1-t>Q('.849')
pmax=Q('.18')
pmin=Q('.115')
fmin=Q(8,25)
assert (1-pmax*t)/3>fmin
assert (eta+gamma)*pmax**2/(4*fmin)<Q('.31')
assert 1-t/2-24*t**2>0 and 1-t/4-8*t**2>Q('.78')
Wmax=k2*K0*t**2/3
assert Wmax==Q('.0216')
Dmax=(eta+gamma)*Wmax/4
qprime=3/dphi
extra=gamma*qprime*pmax**2*Wmax/8
assert Q('.17')+t*rho<pmax
assert (Q('.14')*(1-t/2)-t*(rho+extra))/(1+Dmax)>pmin
assert Q('.484')*dphi/pmin<Q('.065')
assert 1+Q('.482')*t>1/(1-Q('.067'))
print('Gate closes below s=0.065; density latch fully closed by t=0.15 at s>=0.067')
print('Through initial interval: 0.115 < P < 0.18, normalized mode x>=0.78t, W<=0.0216')
Smax=pmax**2*Wmax/4
Amax=(K0+Wmax+qprime*pmax*K0*t)/3
ra=Ga*Q('1.09')*(Amax+gamma*Smax)
rb=Gb*Q('1.09')*Smax
assert ra*t<Q('.30') and rb*t<Q('.30')
assert ra/2+2*rb<2048
print('Absolute phase maxima',up(ra*t),up(rb*t))
# Positive denominator, integral t^2 (1-t/U)^3 from 0 to U.
U=dphi/pmax
B=pmin**2*Q('.85')/4 * M1*Q('.85')*Q('.78')**2/3 * U**3/60
err=Q(1,10**10)
inverse=(err/Ga+eta*err/Gb)/(B-err/Gb)
print('B lower bound',B,'=',B*10**12//1,'or more / 10^12')
print('Absolute eta error <=',up(inverse))
assert inverse<Q('.003')
# Scalar principal quadratic form in an orthonormal frame, normalized by F for X.
M=Q('12.001')
alpha=M*pmax**2/(4*fmin)
betaZ=5*M*pmax**2*Wmax
gx=M*K0/4
coupling=beta*qprime*Q('.022')
assert K0*t**2<Q('.022')**2
# Row-sum criterion including ordinary metric perturbation.
assert alpha<Q('.31') and betaZ<Q('.043') and gx<Q('.061')
assert alpha*gx<Q('.14')**2 and alpha*betaZ<Q('.116')**2
assert coupling<Q('.00001') and beta<Q('.00001')
print('Extra ordinary scalar coupling norm < 1/100000; spatial blocks strictly positive')
print('PASS')