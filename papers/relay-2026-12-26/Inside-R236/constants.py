"""Rational constant audit. Uses pi < 22/7, log 2 < 7/10, sqrt(2) < 1.415."""
from fractions import Fraction as F
from math import pi,sin,cos,log,sqrt
from cmath import exp

if not __debug__:
    raise RuntimeError("Enable assertions")


def constants():
    p=F(22,7)
    x=F(1,16) # upper bound for 1/sqrt(N)
    u=x*x
    b=1+u
    A=F(708,1000)
    assert A*A>F(1,2)
    # The expression for shear growth after multiplying by (1-0.13/N)
    assert F(51,100)**2*u+F(26,100)*u<2-F(102,100)-F(13,100)
    assert b/2<F(51,100) and b/8<F(13,100)
    # Mean shift plus Gaussian standard deviation in L^j divided by sqrt(j/N).
    assert 2*A*x/2+(1+2*u)*A<1
    assert 2*(2*A+2*x)<F(32,10)
    assert 4*3*(A+3*x)**3<9
    assert A+5*x<F(103,100)
    # E cosh(2 sqrt(2) X / (N sqrt(t)))^4 <= E cosh(8 sqrt(2) X / N).
    z=12*u*(1+2*u)*A+(12*u)**2*(1+2*u)**2*u/4
    assert 0<z<1 and 1/(1-z)<16
    assert F(4,45)*F(103,100)**6*2<1
    assert (F(42,10)+2*x**3)/(1-u)<5
    assert (F(42,10)+2*x**3+F(4,5)*16*p)/(1-u)<46
    assert (F(3,4)*F(7,10)+F(1,4)+F(1,32))/12<F(1,10)
    assert 4*p*(F(1,2)+F(1,4))<F(95,10)
    assert 46+F(96,10)*x<47 and 5+F(1,10)*x<6
    # Dilation concentration. Includes the initial packet derivative cost.
    assert b*p/2+u/2<2
    assert F(64,10)/(1-u)+4*x<8
    # Internal clock and initial full energy including that clock.
    assert F(7,10)/(4*(1-u))*(2+u/2)<F(36,100)
    assert p/2+F(36,100)<2
    init=F(1,4)+u/2+u/(2*(1-2*u**3))+16*p*u**3/4
    e0=F(1,2)+(2*u+u*u)/8
    assert b/4+(e0+init)/(1-u)<2
    print("All uniform rational estimates hold for N >= 256")
    print("N  action units   port error   rest distance   dilation tail at 0.1")
    for i in (12,14,16,18,20,22,24):
        n=2**i
        s=2**(i//2)
        wrong=F(53,2*s)**2
        rest=F(53,2*s)
        tail=F(8*10+47,s)**2
        print(n,n*n,*(format(float(q),'.8f') for q in (wrong,rest,min(1,tail))))
        if i==20:
            fail=(320*p/n)**2
            late=(rest+p/38)**2
            accept=(1-fail)/20
            cond=late+fail/accept
            assert wrong<F(67,100000) and rest<F(26,1000) and tail<F(16,1000)
            assert late<F(12,1000) and accept>F(4999,100000) and cond<F(12,1000)
            print("Uncertain-time test at 2^20: acceptance > 0.04999, conditional error < 0.012")


def clock_tests():
    cases=0
    for n in (256,512,1024,2048):
        for b in [1-1/n,1.,1+1/n]:
            for t in [1.,1.25,1.50,1.9,1.95,2.]:
                phase=log(t)/(4*b)
                # Remove common angle independent of j before computing phase.
                v=[cos(pi*j/(2*n))/sqrt(n)*exp(-1j*phase*(j+j*j/(2*n*n)))
                   for j in range(-n,n+1)]
                assert abs(sum(abs(y)**2 for y in v)-1)<1e-12
                err=sum(abs(a-bb*exp(1j*log(t)/4))**2 for a,bb in zip(v[:-1],v[1:]))
                assert err<4/n**2
                cases+=1
    print(cases,"clock packet shift limits passed")
if __name__=="__main__":
    constants()
    clock_tests()
