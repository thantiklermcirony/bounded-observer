"""Synthetic probes of clocks. No empirical data."""
from math import exp, pi, sin, sqrt
import numpy as np
from scipy.integrate import quad

def f(l,phi):
    return (l*phi.real-phi.imag)/sqrt(1+l*l)

def e(l):
    return 1/(1-1j*l)

def criterion(phi):
    return (f(pi,phi(pi))**2+quad(lambda l:f(l,phi(l))**2,0,pi)[0]/pi)/2

def gram(phi):
    def v(l):
        z=phi(l)
        return np.array([l*z.real,z.imag])/sqrt(1+l*l)
    return np.array([[quad(lambda l:v(l)[i]*v(l)[j],0,pi)[0]/pi
                      for j in range(2)] for i in range(2)])

for name,cf in [('Exp(1)',e),('Exp(3)',lambda l:e(l/3)),
                ('unit wait',lambda l:np.exp(1j*l)),('Erlang(2,2)',lambda l:e(l/2)**2),
                ('zero',lambda l:1+0j)]:
    H=gram(cf)
    a=H[0,1]/H[0,0]
    det=np.linalg.det(H)
    if name in ['unit wait','Erlang(2,2)']:
        assert det>0.0001
    else:
        assert abs(det)<1e-13
        assert abs(a-{'Exp(1)':1,'Exp(3)':1/3,'zero':0}[name])<1e-12
    print('%-12s K(1)=%.8f  fitted mean=%.8f  det=%.8f'%(name,criterion(cf),a,abs(det)))
assert criterion(e)<1e-25 and pi**2/(2*(1+pi**2))>.45
print('200 pairs. Each stated one-sided error bound = %.9f'%exp(-200*.225**2/2))

# Four frequencies, nine exact nodes, weights via the finite Fourier inverse.
angles=2*pi*np.arange(9)/9
times=angles/3
p=(1+2*sum((e(3*k)*np.exp(-1j*k*angles)).real for k in range(1,5)))/9
assert min(p)>0 and abs(sum(p)-1)<1e-14
def discrete(l):
    return p@np.exp(1j*l*times)
assert max(abs(discrete(l)-e(l)) for l in [3,6,9,12])<1e-14
assert abs(discrete(1)-e(1))>.1
print('Discrete alias at 3,6,9,12. Smallest weight %.8f, discrepancy at 1 %.8f'%(
    min(p),abs(discrete(1)-e(1))))

# Sine transform of the delay. Work with the unnormalized positive density.
def density(t):
    return sin(t)**4/t**3 if t else 0.
def sine(l):
    # Truncation before 256*pi has absolute tail <= 1/(2*(256*pi)^2).
    return sum(quad(lambda t: density(t)*sin(l*t),k*pi,(k+1)*pi,
                    epsabs=1e-13)[0] for k in range(256))
lo=sine(1)
hi=max(abs(sine(l)) for l in (4.5,5,6,7))
assert lo>.1 and hi < 1/(2*(256*pi)**2)
print('Extra delay, unnormalized sine at 1 = %.7f. Above 4 tested within tail < 8e-7'%lo)
