"""Exact ladder tests plus independent floating Fourier and finite-shell diagnostics."""
from fractions import Fraction as Q
from math import pi,sin,cos,sqrt,fsum
from cmath import exp
if not __debug__:raise RuntimeError("Use assertions")

def margin(b,d):
    return 2*(b/(sqrt(1+b*b)+b)-d)/(1+2*b*b)
# The exact sign test needs no approximate square root.
n=0
for k in range(1,50):
    d=Q(k,100)
    for i in range(1,201):
        b=Q(i,100)
        left=(b*b+d)**2
        right=b*b*(1+b*b)
        assert (right>=left)==(b*b*(1-2*d)>=d*d)
        if left!=right:
            assert (margin(float(b),float(d))>0)==(right>left)
        n+=1
print("Alternating charge, exact blur comparisons",n)
print("Odd sites, perturbation parameter 1/10")
for b in (.05,.1,.12,.25,1,2):
    # Direct integral of the squared derivative, evaluated separately.
    N=16384
    def integrand(t):
        return cos(t)**2*sin(t)**2/(b*b+cos(t)**2)
    calc=(.8-2*fsum(integrand(2*pi*k/N) for k in range(N))/N)/(1+2*b*b)
    assert abs(calc-margin(b,.1))<5e-14
    print("blur",b,"change",f"{calc:.7f}")
assert 2*16*Q(1,36)==Q(8,9)
assert (Q(1,2)-Q(8,9))/Q(9,16)==-Q(56,81)
# Finite matched target and supply. Mode phases are on the 8-cycle.
charge=[0,1,16,16,16,16,16,1]
other=[16-x for x in charge]
def inv(a):
    return [sum(v*exp(2j*pi*j*k/8) for k,v in enumerate(a))/8 for j in range(8)]
def E(a,f):
    return fsum(abs(x)**2*y for x,y in zip(a,f))
worst=-999
for i in range(513):
    t=2*pi*i/513
    c=[cos(t+2*pi*k/8) for k in range(8)]
    w=inv([sqrt(x*x+1/16) for x in c])
    v=inv(c)
    assert abs(sum(abs(x)**2 for x in w)-9/16)<1e-13
    assert min(abs(w[k])**2 for k in (2,6))>=1/36-1e-14
    assert abs(E(v,charge)-.5)<1e-13
    change=(E(v,charge)-E(w,charge))*16/9
    back=(E(v,other)+1-E(w,other))*16/9
    assert abs(change+back)<2e-13
    worst=max(worst,change)
assert worst<=-56/81
print("8-site matched shell, 513 offsets. Largest sampled target change",f"{worst:.7f}")
# Characteristic function and autocorrelation
def phi(x):
    if x==0:return 1.
    return 1-(2/pi)*(sin(x)-x*cos(x))/(1-cos(x))
def from_weights(x):
    return 16/pi**2*fsum((sin(n*x)/sin(x/2))**2/(4*n*n-1)**2 for n in range(1,5000))
for k in range(1,41):
    x=k*pi/40
    assert abs(phi(x)-from_weights(x))<5e-10
    assert 0<=phi(x)+1e-13 and phi(x)>=1-2*x/pi-1e-13
sample=[phi((j+.5)*pi/16384) for j in range(16384)]
for n in (1,4,16,64,256):
    ret=fsum(x**(2*n) for x in sample)/len(sample)
    assert ret>=1/(2*(2*n+1))
    print("time",2*n,"return",f"{ret:.8f}","proof floor",Q(1,2*(2*n+1)))
print("Integrals, Fourier truncations and the finite transform are floating diagnostics.")
