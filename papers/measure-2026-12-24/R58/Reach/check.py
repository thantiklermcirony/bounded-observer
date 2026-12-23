"""Independent numerical diagnostics for the periodic aperture theorem."""
from math import pi, sin, cos, log, fsum, sqrt, erf, exp
from statistics import NormalDist
assert __debug__
k=2*pi
for j in range(201):
    x=j/201
    assert abs(sin(k*x)**2+cos(k*x)**2-1)<1e-14
    assert abs((1/k*k)**2-1)<1e-14
print("201 equal initial squared gradients with zero initial flux")
# Independent analytic a(t) from the Bessel Wronskian, then compare the
# integrated constraint to the transformed energy identity by quadrature.
from mpmath import mp
mp.dps=35
k0=2*mp.pi
j1,y1=mp.besselj(1,k0),mp.bessely(1,k0)
def wave(t):
    j=mp.besselj
    y=mp.bessely
    return (mp.pi/2*(j1*y(0,k0*t)-y1*j(0,k0*t)),
            k0*mp.pi/2*(y1*j(1,k0*t)-j1*y(1,k0*t)))
a,v=wave(1)
assert abs(k0*a-1)+abs(v)<mp.mpf('1e-30')
def energy(t):
    a,v=wave(t)
    return t*(v*v+(k0*a)**2)/2
def F(t):
    a,v=wave(t)
    return (t*t*(v*v+(k0*a)**2)+t*a*v)/2
assert abs(mp.diff(F,1)-mp.mpf('0.5'))<mp.mpf('1e-26')
for t in (1.25,2,3,10,100,1000):
    assert abs(mp.diff(F,t)-energy(t))<mp.mpf('1e-23')
    print('area t = %7.2f   J0 = %.8f   J1 = %.8f'%(t,float(F(t)-F(1)),(t*t-1)/4))
slope=float(mp.pi*k0/4*(j1*j1+y1*y1))
assert abs(float((F(1000)-F(1))/1000)-slope)<.002
print("J0 limiting slope %.9f"%slope)
# Top hat, an L2 test for the field. Its Fourier attenuation is sinc(pi*n*w).
# The constant term of the logarithm need not vanish.
residual=[]
for N in (32,128,512,2048,8192):
    w=1/N
    D2=fsum(1/n for n in range(1,N+1))/pi
    for x in (0,.25,.31,1-1/(2*N)):
        assert abs(fsum((2*cos(n*k*x)**2+2*sin(n*k*x)**2)/(k*n) for n in range(1,N+1))-D2)<1e-12
    variance=fsum((sin(pi*n*w)/(pi*n*w))**2/n for n in range(1,16*N+1))/(2*pi)
    # Integral tail bound uses sum_{n>m} n^-3 <= 1/(2m^2)
    tail=1/(4*pi**3*16**2)
    residual.append(variance-log(N)/(2*pi))
    print("N = %5d  D^2 = %.8f  smeared variance minus log term = %.8f (+ < %.7f)"%(N,D2,residual[-1],tail))
assert max(residual)-min(residual)<.001
assert abs((residual[-1]-residual[-2])/log(4))<.00001
for c in (0,1,10,10000):
    p=NormalDist().cdf(.25/sqrt(.01+c/(2*pi)))
    assert .5<p<1 and (c or .99378<p<.9938)
    print("c = %5d   example success %.7f"%(c,p))
print('Fixed eta > 0 and c infinite give limiting success 0.5.')
