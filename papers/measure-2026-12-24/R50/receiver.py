"""Independent algebra for R50. Exact inequalities first, then numerical diagnostics."""
from fractions import Fraction as F
from math import comb, factorial, exp, log, sqrt, pi
if not __debug__:
    raise RuntimeError("Enable assertions")


def integral(k,d=0):
    return sum(F((-1)**j*comb(k,j),3+2*j+d) for j in range(k+1))


def moments(r,p):
    c=2*p**2/(r**3*integral(3)**2)
    a=c*integral(6)
    b=36*c*integral(4,2)/r**2
    c2=c*(324*integral(2)-1512*integral(2,2)+1764*integral(2,4))/r**4
    return a,b,c2


def after(r,p):
    a,b,c=moments(r,p)
    L=6/r
    nu=1/(2*r)
    I=F(8,25)*r
    free=a*b
    feedback=8*nu*a
    blank=(a+2*b/L**2+c/L**4)/(4*nu*I**2)
    return free*r**8,feedback*r**4,blank*r**4


def cos_bound(x,n):
    return sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(n+1))


def exact():
    p=F(31415927,10000000) # standard upper enclosure
    r=F(1,2)
    assert integral(3)==F(16,315) and integral(3,2)==F(3,11)*integral(3)
    a,b,c=moments(r,p)
    assert a<1392 and b<75136 and c<6511786
    A,B,C=after(r,p)
    for x in (F(1,3),F(1,20),F(1,10000)):
        assert after(x,p)==(A,B,C)
    assert B+C<F('54.90')**2 and A<(F('54.90')**2-B-C)**2
    assert (330-10)**2>F('5.7')**2*F('3062.5')
    assert (950-F('5.423'))>17*F('54.90')
    assert F(1200,1)/F('1.26')>950
    assert F(32*4800**2,10**24)<F(1,10**15)
    assert F(7937,10000)**3<F(1,2) and F(100,126)<F(7937,10000)-F(1,10**14)
    assert sum(F(34)**i/factorial(i) for i in range(102))>10**14
    assert 2*F(1,10**56)<F(1,10**39) and F(17**2,2)>4*34
    assert cos_bound(F('.301'),3)>F('.95') and cos_bound(F('2.299'),6)<-F('.66')
    assert F(8192**2,3)<4996**2 and 8192**2>3*4000**2
    assert F(3*32*4*5000,10**24)<F(2,10**18)
    assert F(32*5000**2,4)+F(1920000,6)<10**10
    assert F(166,126)-1-F(1,1000)>F(3,10)
    assert F(98*3*2048*4,100*10*7)>330
    assert 1+sum(24*j*j+2 for j in range(1,13))+26*12**3==60553
    print("Rational estimates, scalar and Maxwell margins passed.")


def display():
    A,B,C=after(.5,pi)
    print("R^4 times variance allowance, vacuum, feedback, blank: %.7f %.7f %.7f"%(sqrt(A),B,C))
    print("Scaled standard deviation %.7f"%sqrt(sqrt(A)+B+C))
    print("Maxwell conditional error bound %.5g"%(3e-38+2*exp(-17**2/2)))
    target=.9991
    need=-log(4*target*(1-target))/2
    print("Scalar early access. Radius, lower bound and sufficient energy in fundamental units")
    for r in (.5,.25,.1,.05,.025):
        radius=1.6*r/(2*pi)
        c=pi**3*radius**4/4
        error=51*radius**4/(8*(1-2*radius)**4)
        assert radius<.25 and error<.4
        lo=need*(1-error)/(4*c)
        hi=(2048/r**2)**2/2
        assert 0<lo<hi
        print("%.3f %.10g %.10g"%(r,lo,hi))


exact()
display()
