"""Clock wave. Rational enclosures, then a separate radial evolution (stdlib)."""
from fractions import Fraction as F
from math import pi, sqrt, sin, factorial, comb, exp

def certify():
    lo, hi = F(314159,100000), F(314160,100000)
    def atan_bounds(n):
        terms = [F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(10)]
        return sum(terms),sum(terms[:-1])
    # Machin formula with alternating remainders.
    a,b = atan_bounds(5)
    c,d = atan_bounds(239)
    assert lo < 16*a-4*d < 16*b-4*c < hi
    assert lo**3 > F(11,2)**2 and hi**3 < F(557,100)**2
    w = 2*hi
    ell=F(1,10000)
    A=1/(1-ell**2)
    V=4*hi*F(3,50)**3/3
    W=F(43,10)*20**3
    assert V*W < 6**2 and w*(1+w) < 46
    energy= w*w*hi*W/(2*ell**2)
    assert energy < 215*10**12
    err=6*w*(1+w)*A*ell
    assert err < F(28,1000)
    v=1-(w/10)**2/2-err
    assert v > F(77,100)
    left= F(11,2)*v/F(26,25)
    right= F(557,100)*(1+err)/F(24,25)
    assert 4 < left < right < 6
    r1,r2=F(24,25),F(41,25)
    norm2=(1/r1**2+1/r2**2)/(4*lo*F(2,25))
    newton=1/(4*lo*r1)
    assert norm2 < F(3,2) and newton < F(1,12)
    assert norm2*newton/4 < F(9,50)**2
    # The required lower bounds use sin(x) >= x - x^3/6 at x=4/5.
    x=F(4,5)
    assert F(6,5) < lo/2 and x-x**3/6 > F(71,100)
    assert 1-2*F(1,100)*F(9,50)>F(249,250)
    assert F(71,100)*F(249,250) > F(7,10)
    n=256
    exponent=n*F(3,10)**2/2
    assert sum(exponent**j/factorial(j) for j in range(40))>100000
    print('Conditional model, no observations.')
    print('Energy ceiling %.6g. Tilted-source error ceiling %.8f.' % (energy,err))
    print('Certified open interval (4,6). Intermediate estimates %.7f  %.7f' %
          (left,right))
    print('Receiver variance ceiling 0.18, mean sign score > 0.70')
    print('256 independent shots, each error bound %.9f' % exp(-float(exponent)))

def profile(r):
    # Six-shell density via the derivative of its one-dimensional marginal.
    x=60*r
    if x >= 3:
        return 0.
    if x==0:
        return 60**3/(2*pi)
    minus_der=sum((-1)**j*comb(6,j)*max(3-x-j,0)**4 for j in range(3))/24
    return 60**3/(2*pi)*minus_der/x

def radial(n,l):
    # P = r psi. V = r Q. The run ends before any reflection at the outer wall.
    h=1/n
    dt=.75*h
    w2=(2*pi*dt)**2
    last=2*n
    P=[0.]*(last+1)
    old=P[:]
    stop=round(.06*n)
    V=[-sqrt(pi)*i*h*profile(i*h) for i in range(stop+1)]
    assert abs(4*pi*h*sum((i*h)**2*profile(i*h) for i in range(1,stop+1))-1)<1e-9
    # First step with zero initial velocity. Array old carries step minus one.
    for i in range(1,stop+1):
        old[i]=-.5*w2*V[i]
    vold=[v*(1-.5*w2) for v in V]
    for j in range(2*n):
        for i in range(1,stop+1):
            lap=.5625*(P[i-1]-2*P[i]+P[i+1])
            old[i]=2*P[i]-old[i]+lap-w2*V[i]
            vold[i]=(2-w2)*V[i]-vold[i]+l*l*lap
        for i in range(stop+1,min(last,stop+j+1)):
            old[i]=.875*P[i]+.5625*(P[i-1]+P[i+1])-old[i]
        P,old=old,P
        V,vold=vold,V
    return -P[n],abs(P[round(1.68*n)])

if __name__=='__main__':
    certify()
    ref=pi**1.5*(sin(pi/60)/(pi/60))**6
    print('Radial leapfrog samples at time 1.5. Unloaded analytic %.6f' % ref)
    for n in (300,600):
        a,b=radial(n,.0001)
        print('mesh 1/%d  signed point value %.6f  outer %.6f' % (n,a,b))
        assert 4<a<6 and abs(a-ref)<.005 and b<1e-6
