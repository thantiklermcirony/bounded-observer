"""Finite-band clock. Check the algebra and bound also for the repaired Hamiltonian."""
from math import sqrt, sin, exp, asin, pi
from cmath import exp as phase
from fractions import Fraction as Q

def energy(p,c):
    if c is None:return p*p/2
    x=p
    for _ in range(10):
        x-=(x+3*c*x*x+4*x**3-p)/(1+6*c*x+12*x*x)
    assert abs(x+3*c*x*x+4*x**3-p)<1e-13
    return x*p-x*x/2-c*x**3-x**4
N=20000
nu=2
width=48
eps=.01
gam=.018
v2=1/gam
Z=sum(exp(-j*j/(2*v2)) for j in range(-width,width+1))
def amp(j):
    return exp(-j*j/(4*v2))/sqrt(Z) if abs(j)<=width else 0
def levels(n,c):
    return (N/nu)**2*energy(n*nu/N,c)
xmax=Q(16,13)*Q(nu*(width+2),N)
zeta=Q(16,13)*(3*xmax+12*xmax**2)
assert zeta<Q(24,1000)
print('Dimensionless accumulated recoil phase, target circular variance <= 0.01')
print('Maximum allowed continuous interval in quadratic model %.9f'% (2*asin(eps/(1-eps))))
for c in (None,5/16,1/2):
    w=[(amp(j)*amp(j+1),levels(j+1,c)-levels(j,c)) for j in range(-width,width)]
    disc=0 if c is None else float(zeta)
    for n in range(-width,width+1):
        sec=levels(n+2,c)-2*levels(n+1,c)+levels(n,c)
        assert abs(sec-1)<disc+1e-9
    def vis(t):
        return sum(a*phase(1j*t*d) for a,d in w)
    vmax=max(1-abs(vis(gam*(i/500-.5)))**2 for i in range(501))
    assert vmax<eps
    for t in [.005,.03,.5,1.7,pi]:
        ss=abs(vis(-t/2))*abs(vis(t/2))
        assert 2*sin(t/2)*ss<=2*(1-ss)+disc*t+1e-11
    var=sum(j*j*amp(j)**2 for j in range(-width,width+1))
    assert (1-abs(vis(0))**2)*4*var>=abs(vis(0))**2-1e-11
    assert 2*sin(.024/2)*(1-eps)>2*eps+disc*.024
    print('c=%s   501 samples through phase .018, max variance %.8f. Phase .024 ruled out.'%(c,vmax))
print('The chirped example uses 97 occupied momenta; the operator acts on a full rotor.')
for N in [Q(100),Q(1000),Q(20000)]:
    fac=Q(3,2)
    def rate(E):
        def e(k):return nu*k+Q((nu*k)**2,2*E)
        return (e(1)-2*e(0)+e(-1))/(nu*nu)
    assert rate(N)/rate(fac*N)==fac
print('Dust recoil ratios match squared jump ratios exactly for three cell sizes.')
