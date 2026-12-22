"""The uniform write, plus a smooth closed pulse in the modular coordinate."""
from math import pi,cos,sinh,cosh,tanh,sqrt,exp,log,expm1
from scipy.integrate import quad
from scipy.special import ndtr

def integrate(f,a,b):
    return quad(f,a,b,epsabs=2.e-11,epsrel=2.e-11,limit=200)[0]
def F(k):return pi*k/sinh(pi*k) if k else 1.
def uniform(lam):return integrate(lambda k:F(k)**2*tanh(pi*k/lam)/k,0,23)/pi
def row(x):
    # y=x(1-t), twice the lower triangle. Integrate the term -log(t) exactly.
    return 2*x*(1+integrate(lambda t:log(2*(1-x)+(2*x-1)*t),0,1))
M=uniform(1)
E=4*uniform(2)
space=4*integrate(row,0,1)/pi
assert abs(M-pi/8)<2.e-10 and abs(E-space)<2.e-10 and abs(E-pi/2+2/pi)<2.e-10
print('Uniform write. One linear quadrature %.10f. All interval effects %.10f. Kernel %.10f.'%(2*M,E,space))
print('gain  lower error  upper error  Gaussian error')
for t in [1.,2.,3.,4.,5.,8.]:
    X=t*t*E
    low=exp(-X)/4*sqrt(2*pi/(pi*pi+8*X))
    upper=exp(-X)/2
    gauss=ndtr(-2*t*sqrt(M))
    assert low<=min(upper,gauss)
    print('%g %.7g %.7g %.7g'%(t,low,upper,gauss))
# Closed modular F with |Fhat|^2=k^2 exp(-k^2), extends smoothly by zero.
def B(k):return 4/pi*k*exp(-k*k)
def cumul(s):
    def integrand(k):
        n=1/expm1(2*pi*k)
        return B(k)*((1+n)*expm1(-2*pi*k*s)+n*expm1(2*pi*k*s))
    return integrate(integrand,0,10)
E=integrate(lambda k:B(k)*tanh(pi*k/2),0,10)
V=integrate(lambda k:B(k)*(2*pi*k)**2/sinh(pi*k),0,10)
K=integrate(lambda k:B(k)*2*pi*k,0,10)
assert abs(E+cumul(.5))<1.e-10 and abs(cumul(1))<1.e-10
for s in (.01,.2,.44): assert abs(cumul(s)-cumul(1-s))<1.e-10
assert abs((cumul(.5001)+cumul(.4999)+2*E)/1.e-8-V)<1.e-6
assert V<8*E and E<K/4 and abs(K-2*sqrt(pi))<1.e-10
def tilted(s):
    return exp(integrate(lambda k:B(k)*(cos(2*pi*k*s)-1)/sinh(pi*k),0,10))
exact=exp(-E)/4*2*integrate(lambda t:tilted(t)/cosh(pi*t),0,11)
simple=exp(-E)/4*sqrt(2*pi/(pi*pi+8*E))
assert simple<exact<exp(-E)/2
print('Closed write. K %.8f E %.8f V %.8f simple lower %.8f spectral lower %.8f'%(K,E,V,simple,exact))
for x,y in [(.1,.9),(.2,.25),(.5,.8)]:
    z=lambda x:log(x/(1-x))
    g=lambda x:2*x/(1+x)
    assert abs(z(x)-z(y)-z(g(x))+z(g(y)))<1.e-12
    assert abs(log((x+y-2*x*y)/abs(x-y))+log(tanh(abs(z(x)-z(y))/2)))<1.e-12
print('Fractional linear invariance passed.')
