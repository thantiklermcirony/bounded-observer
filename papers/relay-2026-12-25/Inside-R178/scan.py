"""R178. Compare a driven oscillator, Mellin moments, scattering and visibility."""
from math import pi,sin,cos,exp,sqrt,log,log1p,sinh,prod,fsum
from fractions import Fraction as F
from itertools import product
assert __debug__

# Fourier modulus for f(x)=sin(pi*x)^4 on [0,1].
def fourier(z):
    if abs(z)<1e-9:return 3/8
    if abs(z-2*pi)<1e-8:return .25
    if abs(z-4*pi)<1e-8:return 1/16
    return abs(48*pi**4*sin(z/2)/(z*(4*pi*pi-z*z)*(16*pi*pi-z*z)))

def simpson(g,a,b,n):
    assert n%2==0
    d=(b-a)/n
    return d/3*fsum(g(a+d*j)*(1 if j in (0,n) else 2 if j%2==0 else 4)
                    for j in range(n+1))

def first(b,h,k,T):
    m=1+b*h
    w=k/sqrt(m)
    return w**3*T*T*(b*fourier(2*w*T)/m)**2/4

def evolve(b,h,k,T,eps,N):
    # Multiply the actual piecewise-constant evolution matrices in initial units.
    m0=1+b*h
    a,d,c,e=1.,0.,0.,1.
    for i in range(N):
        m=m0+eps*b*sin(pi*(i+.5)/N)**4
        r=sqrt(m0/m)
        theta=k*T/(N*sqrt(m))
        z,y=cos(theta),sin(theta)
        a,d,c,e=z*a+r*y*c,z*d+r*y*e,z*c-y*a/r,z*e-y*d/r
    assert abs(a*e-d*c-1)<2e-10
    return k/sqrt(m0)*((a-e)**2+(d+c)**2)/4/eps**2

def err(b,h,k,T,eps):
    m=1+b*h
    omega=k/sqrt(m)
    delta=eps*b/m
    M=log1p(delta)/2
    R=sinh(M)-M+delta/2-M+M*min(2,3*delta*omega*T/8)
    return omega*(sinh(M)+delta/2)*R/eps**2

nrun=0
for b,k,T in product((.25,1.,3.,9.),(1.,2.),(.2,1.,3.,5.)):
    lin=first(b,1,k,T)
    for eps in (.03,.003,.0003):
        obs=evolve(b,1,k,T,eps,2048)
        assert abs(obs-lin)<=err(b,1,k,T,eps)+2e-7
        nrun+=1
print(nrun,"mode propagations compared to weak work and the amplitude bound.")
print("b=3 h=k=1 T=3. Coefficient and estimates at eps=.03,.003,.0003.")
print(" ".join("%.8f"%v for v in [first(3,1,1,3)]+[evolve(3,1,1,3,q,8192) for q in (.03,.003,.0003)]))

B=[1.,3.]
K=[1.,2.]
h=1.
T0,T1=.005,120.
def work(t):
    return sum(first(b,h,k,t) for b in B for k in K)
def moment(nu):
    return fsum(b*b*(1+h*b)**((nu-6)/2) for b in B)
def series(nu,S):
    return fsum(k**(2-nu) for k in S)

C={0:35*pi/128,6:40*pi**7}
for nu in (0,3,6):
    z=simpson(lambda x:x**nu*fourier(x)**2,0,800,40000)
    if nu==3:C[nu]=z
    assert abs(C[nu]-z)/z<1e-6
    low=9/64*.015**(nu+1)/(nu+1)
    high=(96*pi**4)**2*120**(nu-9)/(9-nu)
    # Independent coarse lower bound at nu=3.
    bound=(low+high)/(9/64 if nu==3 else C[nu])
    assert bound<.003
    scale=2**(nu+3)/(series(nu,K)*C[nu])
    calc=[scale*simpson(lambda t:t**(nu-2)*work(t),T0,T1,n) for n in (6000,12000,24000)]
    exact=moment(nu)
    assert abs(calc[-1]/exact-1)<bound+1e-7
    assert abs(calc[-1]/calc[-2]-1)<1e-6
    print("nu =",nu,"constant %.6f"%C[nu],"target %.9f"%exact,
          "finite scan"," ".join("%.9f"%t for t in calc),"relative tail upper %.9g"%bound)
H,J,D=[moment(n) for n in [6,3,0]]
speed3=[(1+b*h)**(-1.5) for b in B]
disc=H*D-J*J
assert abs(disc-(B[0]*B[1]*(speed3[0]-speed3[1]))**2)<1e-13
assert (H*.97)*(D*.97)>(J*1.03)**2
print("H, J, D: %.9f %.9f %.9f. Defect %.9f."%(H,J,D,disc))
print("Minimum spread in speed cubed %.9f. Actual %.9f."%(2*sqrt(disc)/H,max(speed3)-min(speed3)))
# Coefficient match to the scattering cut, trace and short echo.
assert H==10 and abs(D-17/64)<1e-15
print("Scattering sigma*pi/s^3",F(7*int(H),7680))
print("Flat trace small-sweep coefficient per integral of squared rate derivative %.9f."%(pi*J/32))
def diagonal(s):
    return sum(b**2/(1+b*s)**3 for b in B)
avg=simpson(lambda t:16/pi*sin(t)**2*cos(t)**2*diagonal(h*sin(t)**2),0,pi/2,500)
assert abs(avg-J)<1e-12
print("Echo-to-trace beta integral %.9f."%avg)
# Holds for an unknown common work gain and duration calibration.
for gain,tau in ((1.,1.),(.7,3.),(2.,.4)):
    d,j,z=[gain*tau**(v-1)*moment(v) for v in (0,3,6)]
    assert abs(j*j/(d*z)-J*J/(H*D))<1e-12
print("PASS. No observational data. Quadrature illustrates the exact sum rules.")
