"""Independent finite-mode quadrature and analytic tail budgets."""
import numpy as np
from scipy.special import jv,yv,roots_legendre
from flint import arb as A,ctx
ctx.prec=192
P=A.pi()
I=2**24
g=A(1)/8
K=A(165)/4
Vbound=K**2*5/(8*P*I)
Ebound=g*g*K**2*P/(12*I)
assert g*g*Vbound < A('3.2e-7')
print("Arb 192. Variance upper",Vbound.str(11),"bit error upper",(g*g*Vbound).str(11))
print("Conditional displacement energy upper in the initial oscillator norm",Ebound.str(10))
N=256
print("Tail above mode",N,"variance upper",(K**2/(4*P*I*N*N)).str(10))
n=np.arange(1.,N+1)
pi=np.pi
def coeff(n):
    J=lambda k:np.sinc(k/2)/2
    return 2*pi/5*(-1.)**n*(10*J(n)+sum(c/2*(J(n+k)+J(n-k)) for k,c in [(2,15),(4,6),(6,1)]))
F=coeff(n)
alpha=np.sqrt(2*pi*I*n)*F*(1+0.5j/n)
d=-1j*n-.5
a=(-n*yv(1,n)-d*yv(0,n))*pi/2
b=(n*jv(1,n)+d*jv(0,n))*pi/2
assert np.max(abs(a*jv(0,n)+b*yv(0,n)-1))<2e-12
assert np.max(abs(-n*(a*jv(1,n)+b*yv(1,n))-d))<1e-10
assert np.max(abs(2*(alpha*d).real/np.sqrt(2*pi*I*n)))<1e-12
def integrate(Ng):
    x,q=roots_legendre(Ng)
    v=(x+1)/2
    t=np.r_[np.exp(v/4),np.exp((1+v)/4)]
    w=np.r_[1.5*q*3*v*(1-v),-.5*q*3*v*(1-v)]
    assert abs(w.sum()-1)<2e-13 and abs(w@np.log(t))<2e-13
    m=n[:,None]*t[None,:]
    W=a[:,None]*jv(0,m)+b[:,None]*yv(0,m)
    return -(W@w)/np.sqrt(2*pi*I*n)
z=integrate(160)
assert np.max(abs(z-integrate(224)))<1e-15
assert np.all(abs(z)*np.sqrt(2*pi*I*n)*n<41.25)
gamma=.125
var=abs(z)**2
for k in [4,8,16,64,256]:
    V=var[:k].sum()
    E=(var[:k]@n[:k])*gamma**2
    mu=2*(z[:k]@alpha[:k]).real
    Y=np.sin(2*gamma*mu)*np.exp(-2*gamma**2*V)
    print("Modes %3d   mean % .10f   variance %.7g   wrong %.6g   cost %.6g"%(k,mu,V,(1-Y)/2,E))
assert abs(mu-2*pi)<2e-11 and (1-Y)/2<4e-7
assert V<2.5e-5 and E<5e-7
Ns=np.sum(abs(alpha)**2)
assert mu**2 <= 4*V*Ns
print("Launch number %.7g   mean squared / (4 variance number) %.7f"%(Ns,mu**2/(4*V*Ns)))
m=n*2
raw=abs(a*jv(0,m)+b*yv(0,m)-1)**2/n
assert np.all(raw[n>8]*n[n>8]>.04)
print("Rectangular switch. 2 pi I times variance at 16, 64, 256 modes",*(round(float(sum(raw[:k])),6) for k in [16,64,256]))
