"""Pressure moments in two geometries. No real gas data."""
from math import exp,cos,pi,gamma,log,sqrt,factorial
from scipy.special import kv
from scipy.integrate import quad
from fractions import Fraction as F

def lorentz(beta):
    return .5*beta*beta*kv(2,beta)
def product(beta):
    # Integrate over log of X1*X2. Each Xi is exponential of mean 1.
    a=(beta/4)**4
    def func(z):
        y=exp(z)
        t=2*sqrt(a/y)
        return (2*y*kv(0,2*sqrt(y)))*(t*kv(1,t))
    return quad(func,-62.,20.,epsabs=1e-65,epsrel=1e-11,limit=220)[0]

def moment(i,k):
    if i==0:return 2**k*gamma(2+k/2)*gamma(1+k/2)
    return 4**k*gamma(1+k/4)**4

ks=(2,10,18)
h=.2
theta=.8
def bound(i,k):
    s=k+4
    # Infinite trapezoid relative error plus both omitted tails
    quaderr=2*cos(theta)**(-s)/ (exp(2*pi*theta/h)-1)
    left=h*(1/16)**k/(exp(k*h)-1)
    def upper_gamma(s,z):
        return factorial(s-1)*exp(-z)*sum(z**j/factorial(j) for j in range(s))
    right=sum(upper_gamma(k+j,60)/factorial(j) for j in range(4))
    return quaderr+k*(left+right)/moment(i,k)

def sample(i,b):
    fn=(lorentz,product)[i]
    betas=[b*exp(h*j) for j in range(39)]
    vals=[fn(z) for z in betas]
    assert all(0<v<=1 for v in vals)
    sums=[]
    for k in ks:
        m=k*h*sum(z**k*v for z,v in zip(betas,vals))
        assert abs(m/moment(i,k)-1)<bound(i,k)+1e-10
        sums.append(m)
    return sums[0]*sums[-1]/sums[1]**2

def main():
    assert exp(38*h)/32>60
    rr=(F(1764,5),F(21,5)**4)
    for i,name in enumerate(('Lorentz','Product')):
        exact=float(rr[i])
        assert abs(moment(i,2)*moment(i,18)/moment(i,10)**2-exact)<1e-9
        assert max(bound(i,k) for k in ks)<.0006
        print(name,'exact %.6f  relative error ceilings'%exact,
              ' '.join('%.4g'%bound(i,k) for k in ks))
        for b in (1/32,1/24,1/16):
            print('  first beta %.6f   39-node prediction %.6f'%(b,sample(i,b)))
        a=F(11,1000)
        width=((1+a)/(1-a))**2
        print('  1 percent readings, ratio bracket %.5f to %.5f'%
              (rr[i]/width,rr[i]*width))
    assert rr[1]*width<rr[0]/width
    print('Intervals disjoint at 1 percent per pressure and stated scale range.')
if __name__=='__main__':main()
