"""A finite Ramsey meter for all 17 counts. Rational error certificate, then
80 decimal digit phase calculations and an independent Fourier calculation."""
from fractions import Fraction as F
from math import comb
import mpmath as mp
import numpy as np
mp.mp.dps=80
N=17
P0=2**40
eps=F(1,2**20)
J=lambda k:F(60*64**k,(6*k+1)*comb(6*k,3*k))
assert J(2)==F(60*4096,12012)
# Machin arctangent series rational enclosures for pi
def atan(x):
    s=sum((-1)**j*F(1,x**(2*j+1)*(2*j+1)) for j in range(20))
    return s,s+F(1,41*x**41)
piup=16*atan(5)[1]-4*atan(239)[0]
assert piup<F(22,7) and F(1415,1000)**2>2
L=16*piup*F(1415,1000)/(N*P0*eps*J(2))
delta=eps+8*L
assert delta<F(3,10**6)
# dot f and ddot f with dot=d/d log a and 4<=a<=64, width 30
# |d_z f|<=12, |d_z^2 f|<=120
v=F(64,30)*12
a=v+F(64,30)**2*120
assert 4-delta*(4+5*v+a)>0 and 8-delta*(8+2*v+a)>0
assert delta*(1+v)<1
residual=F(15,8)*delta**2/(1-delta)**4
phase_bound=2*piup*64/N*residual
assert phase_bound**2<F(1,10**18)
print("Integral of squared pulse",J(2))
print("Meter coefficient < %.11g   peak fractional shift < %.11g"%(float(L),float(delta)))
print("Uniform certified phase error < %.10g  failure < %.10g"%(float(phase_bound)*1.000001,float(phase_bound**2)*1.000001))
def mpf(q):return mp.mpf(q.numerator)/q.denominator
em=mpf(eps)
lam=16*mp.pi*mp.sqrt(2)/(N*P0*em*mpf(J(2)))
def even(x):
    return 2*P0*mp.sqrt(2)*sum(mp.binomial(mp.mpf('.5'),2*j)*x**(2*j)*mpf(J(2*j)) for j in range(1,7))
# Check full phase versus independent direct integration, including baseline subtraction.
for m,l in [(-8,-8),(5,-6),(7,2),(4,0),(0,5)]:
    u=m*em/8+l*lam
    f=lambda z:64*z**3*(1-z)**3*u
    direct=2*P0*mp.sqrt(2)*30*mp.quad(lambda z:mp.sqrt(1+f(z))+mp.sqrt(1-f(z))-2,[0,1])
    assert abs(direct-even(u))<mp.mpf('1e-55')
def evaluate(error=0):
    gap=mp.mpf(0);worst=mp.mpf(0)
    phases=[]
    for j in range(-8,9):
        residuals=[]
        for l in range(-8,9):
            x=j*em*(1+error)/8;y=l*lam
            true=even(x+y)-even(x)-even(y)
            r=true+2*mp.pi*j*l/N
            gap=max(gap,abs(r));residuals.append(r)
        worst=max(worst,1-abs(sum(mp.exp(-1j*r) for r in residuals)/N)**2)
        phases.append([float(-r+2*mp.pi*j*l/N) for l,r in zip(range(-8,9),residuals)])
    a=np.arange(-8,9)
    Fmat=np.exp(2j*np.pi*np.outer(a,a)/N)/np.sqrt(N)
    state=np.exp(1j*np.array(phases))/np.sqrt(N)
    probs=abs(state@Fmat.conj().T)**2
    assert np.allclose(probs.sum(axis=1),1)
    assert abs(float(worst)-(1-min(probs.diagonal())))<1e-13
    if not error:assert gap<mpf(phase_bound) and worst<mpf(phase_bound**2)
    print("Pointer scale drift %9.3g    max phase %.9g   worst count error %.9g"%(float(error),float(gap),float(worst)))
    # Rows remove both true local phases, including any pointer scale drift.
    return state
def bell(error):
    states=evaluate(error)
    k=np.arange(-8,9)
    vec=np.exp(2j*np.pi*np.outer([0,1],k)/N)/np.sqrt(N)
    e0,e1=vec
    z=np.outer(e0,e0.conj())-np.outer(e1,e1.conj())
    x=np.outer(e0,e1.conj())+np.outer(e1,e0.conj())
    psi=states[8:10].reshape(34)/np.sqrt(2)
    corr=lambda a,b: np.vdot(psi,np.kron(a,b)@psi).real
    c0=corr(np.diag([1,-1]),z)
    c1=corr(np.array([[0,1],[1,0]]),x)
    print("Coherent pair, after local phase correction: %.8f  fully dephased: %.8f"%(c0+c1,c0))
    if not error:assert abs(c0+c1-2)<1e-12
    assert c0<=1+1.e-12
for e in ('0','0.0001','0.001','0.01','0.05'):
    bell(mp.mpf(e))
