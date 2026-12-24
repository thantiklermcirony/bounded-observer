"""Rational and symbolic checks for the three gated measurements."""
from fractions import Fraction as F
from math import comb
import sympy as sy
A,l,R,b,h,A2,kap,beta,a,c=sy.symbols('A l R b h A2 kap beta a c',positive=True)
# T derivatives A'=R, l'=l*b, R'=A2, b'=k*A0+beta/A-R*b/A+A2/(2*A).
def dt(f):
    return sy.factor(sy.diff(f,A)*R+sy.diff(f,l)*l*b+sy.diff(f,R)*A2+
                     sy.diff(f,b)*(kap*h+beta/A-R*b/A+A2/(2*A)))
def ds(f):
    return sy.factor(dt(f)*A**sy.Rational(3,2)/(l*c))
f=a*l/sy.sqrt(A)
V=A*b-R/2
assert sy.simplify(ds(f)-a*V/c)==0
assert sy.simplify(dt(V)-kap*A*h-beta)==0
W=A**sy.Rational(5,2)/(a*l)
assert sy.simplify(ds(ds(f))-kap*W*(a/c)**2*(h+beta/(kap*A)))==0
print('Proper clock uses no measured derivatives. Rate and weighted identities passed.')
q=sy.symbols('q',real=True)
kernel=(4*q*(1-q))**6
weight=sy.integrate(kernel,(q,0,1))
assert weight==sy.Rational(1024,3003)
assert all(sy.diff(kernel,q,k).subs(q,j)==0 for k in range(6) for j in [0,1])
# d=1/1000. Total absolute integral of k'' is four times the peak of k'.
assert sy.simplify(sy.diff(kernel,q,2)-(-48)*(4*q*(1-q))**4*(1-11*(2*q-1)**2))==0
peak2=F(96000)**2/11*F(10,11)**10
assert 17000**2<peak2<18100**2
lo,hi=F('.96'),F('1.04')
Lmin,Lmax=F('.99'),F(3)
Amin,Amax=F('4.75'),F(5)
Rmax=F('1.08')
# Bounds on dq/dA and the support of k in each of three disjoint windows.
assert F(10)**2<Amin**3 and F('11.2')**2>Amax**3
slow=lo*Lmin/Rmax/F('11.2')
fast=hi*Lmax/10
assert fast*F('.0005')<F('.00025')
assert slow*F('.0185')>F('.00125')
assert F('.8')<(lo/hi)**2 and (hi/lo)**2<F('1.2')
mass=F(1024,3003)*F('.001')
Dmin=mass*Amin**2*2/(hi*Lmax)
Dmax=mass*Amax**2*F('2.24')/(lo*Lmin)
assert Dmin>F('.004') and Dmax<F('.021')
assert 0<F('.4')<lo*Lmin/F('2.24') and hi*Lmax/F('2.17')<F('1.5')
print('Ramps and support pass. Kernel mass',mass,'D in [%.8f, %.8f]'%(float(Dmin),float(Dmax)))
# Bounds for clock masses and stresses at fixed microscopic state.
# All rates = w times one of 1, k'' F, k W, k W/A.
# w=c h_gate A^(-3/2), |h_gate'| <= 3750, |A w_A| < 3000.
assert hi/F(10)*(5*3750+F(3,2))<3000
assert 6*5*4**2+6*8==528
assert 528*10**6*F('1.5')<10**9
assert F('1.5')*528*10**6*(3000+3)<3*10**12
assert 12*3*10**12<10**15
assert F('4.01')*F('.8')*F('.26')<F('.84')
print('Auxiliary contributions to energy and directional pressures below 1/1000 of rest term')
# Error bounds when all nine finished register values have errors <= eta.
I,J,K=F("4.75"),F("4.93"),F("4.96")
gap=1/J-1/K
span=1/I-1/J
eta=F('5e-9')
d=F('.004')
Y=F('.25')
X=F('.22')
slope=F('.001')
assert F('1.2')*(F('.2')+F(1,1024)*X*F(2,3))<Y
assert F('1.2')*F(1,1024)*F(2,3)<slope
dx=(1+X)*eta/(d-eta)
dy=(F(2,3)+Y)*eta/(d-eta)
rho=(span+2*dx)/(gap-2*dx)
assert gap-2*dx>F('.0012') and rho<7
res=dy+slope*dx
bound=3750*16*res
assert bound<F('.07')
print('Gain, unknown affine term and signed error. Ratio < %.6g. Phase radius %.9g'%(float(rho),float(bound)))
# Separate stress test: gain error follows the second derivative of the early window.
assert F('1.5')*18100*F('1e-13')<eta and F('.021')*F('1e-13')/(1-F('1e-13'))<eta
z=F('1e-8')
lift=F('.4')*17000*z*F(2,3)
# N/kappa - b D - m M increases past zero at z.
assert lift > F('.021')*(F('1.2')*F('.0011')+(Y+slope*X)*z/(1-z))
print('A 1e-8 sign-pattern stretch perturbation can null the decision. The timing coordinate stays nominal.')
# Robust 128-spin decision at phase errors <= 0.1 incl transfer errors.
assert F('1.2')-F('.1')>F(22,21) and F('4.95')+F('.1')<F('3.14')*5/3
n=128
tail=sum(comb(n,j)*F(1,4)**j*F(3,4)**(n-j) for j in range(8))
false=comb(n,8)*F(1,400)**8
assert max(false,tail)<F('6e-9')
print('128-spin decision conditional failure plus %.11g minus %.11g'%(float(false),float(tail)))
print("PASS")
