"""R111 Weak. Rational budget and estimator, then a floating-point illustration."""
from fractions import Fraction as F
from math import isqrt, log, exp

if not __debug__:
    raise RuntimeError("Enable assertions")


def q(v):
    return F(str(v))


k, load, beam = F(3, 2), F(1, 64), F(1, 1024)
left, right, u = q(".011"), q(".012"), F(2, 5)
times = [F(0), u*left, left, left+u*right, left+right]
raw = F(2, 10**10)
digit = 10**18


def budget():
    # Model equations and H bounds in the two windows are inputs.
    E0 = F(21,80)
    R,L,A = q("1.05"),q("1.4"),q("4.75")
    dA,dl,ddA,ddl = q(".75"),q("1.04"),q(".57"),q(".22")
    assert 1+3*load < R
    assert F(3,4)*5*E0+3*load+beam < dl
    term,total = F(1),F(1)
    for i in range(1,8):
        term *= dl/i
        total += term
    assert total+term*(dl/8)/(1-dl/8) < 3
    assert F(3,4)*16*E0/(5*R)-R/16 > q(".53")
    low = q(".53")*(A-4)/R
    assert 1+low+low**2/2>L
    assert R/L<=dA and load/L+R*dl/L**2<ddA
    assert max(k/5+beam/A+3*load/(2*A),R*dl/A)/L < ddl
    assert 2*load*dl/L**2+R*ddl/L**2+2*R*dl**2/L**3 < 1
    assert 5*dl-F(1,2)<5 and R/2<5
    assert q(".0015")+dA*(times[-1]+raw)<q(".02")
    assert q(".0005")>raw*dA
    assert q(".0006")-q(".00005")>q(".0005")
    assert q(".00065")+dA*q(".001")<q(".0015")
    pmin,pmax,qmin = q(".089"),q(".097"),q("1.58")
    assert pmin**2*5**3<1<pmax**2*A**3 and A/3>qmin
    root = q("2.17")
    assert root**2<q("4.74")
    assert (F(3,2)/A**2+F(45,4)*dA*ddA/A**3+
            F(105,8)*dA**3/A**4)/root < q(".06")
    assert ddA/L+(2*dA*dl+5*ddl)/L**2+10*dl**2/L**3 < 6
    # Absolute partial derivative sums in the perturbed rectangle.
    rho = q("4.74")
    assert (1+q("3.01")/(2*rho))/root < q(".62")
    assert F(3,2)/(rho**2*root)<q(".032")
    assert 1/q("1.39")+q("5.01")/q("1.39")**2 < 4
    e = q("4.2e-10")
    assert (1+max(dA,dl))*raw<e
    assert 1+2*max((1-u)**2/(4*u),u**2/(4*(1-u))) < 2
    assert F(1,432) < F(1,400)  # max x(1-x)|x-1/2| < 1/20
    pe = (2*(q(".032")*e+F(1,digit))+q(".06")*right**3/80)/pmin
    qe = (4*e+6*((1-u)*right)**2/8)/qmin
    fe = q(".62")*e+F(4,digit)
    assert pe<q("1.5e-8") and qe<q("2.5e-5") and fe<q("2.61e-10")
    dmin = k*qmin*pmin/pmax*(left+right)/2
    assert dmin>q(".025")
    slope = (2*fe/(left*pmin)+5*pe)/(1-pe)
    den = (1+pe)*(1+qe)/(1-pe)-1
    assert (1-pe)*(1-qe)/(1+pe)>=1-den
    assert F(1,5)+beam/(k*A)<q(".201")
    err = (2*slope/dmin+den*q(".201"))/(1-den)
    cap = q(".00006")
    assert err<cap and q("1.2")*cap<q(".000075")
    drift = beam/k*(1/A-1/q("4.93"))
    assert drift<q(".0000051")
    assert q(".8")*(q(".0004")-drift)-2*q(".000075")>2*q(".000075")
    print("Rational budget conditional on the window bounds")
    print("Raw absolute error per stretch and normalized clock jitter",float(raw))
    print("Relative interpolation bounds p %.8g q %.8g"%(float(pe),float(qe)))
    print("Denominator lower bound %.9g, per-average error bound %.9g"%
          (float(dmin),float(err)))
    print("Beam difference bound %.9g (rounded)"%float(drift))
    print("Threshold 0.00015 with gain [0.8,1.2] and common offset passed")


def read(A,ell):
    assert A>0 and ell>0
    b = F(isqrt((digit**2*A.denominator)//A.numerator),digit)
    assert b*b*A<=1<(b+F(1,digit))**2*A
    return b/A,A/ell,b*ell


def panel(samples,h,rising):
    # Coordinate x in [0,1]. p is quadratic, q is linear on each subpanel.
    p0,p1,p2 = (v[0] for v in samples)
    q0,q1,q2 = (v[1] for v in samples)
    c = ((p2-p0)*u-(p1-p0))/(u*(1-u))
    b = p2-p0-c
    assert p0+u*(b+u*c)==p1
    mass = p0+b/2+c/3
    assert mass>0
    factor = (1 if rising else -1)/mass
    weights = [F(0 if rising else 1),factor*p0,factor*b/2,factor*c/3]
    integral = F(0)
    for lo,hi,x,y in ((F(0),u,q0,q1),(u,F(1),q1,q2)):
        n = (y-x)/(hi-lo)
        m = x-n*lo
        for j,g in enumerate(weights,1):
            integral += g*(m*(hi**j-lo**j)/j+n*(hi**(j+1)-lo**(j+1))/(j+1))
    return (samples[-1][2]-samples[0][2])/(h*mass),h*integral


def estimate(pairs):
    """Five rational (area, normalized longitudinal stretch) measurements."""
    assert len(pairs)==5
    samples = [read(A,l) for A,l in pairs]
    a,m = panel(samples[:3],left,True)
    b,n = panel(samples[2:],right,False)
    assert m>0 and n>0
    return (b-a)/(k*(m+n))


def rhs(state,beta):
    # Independent floating-point illustration in normalized proper time.
    A,l,R,phi,p,X,v,w,b = state
    y = max(0.,min(1.,(A-4)*1e8))
    def S(d):
        z = (1+d)*y/(1+d*y)
        return z**3*(10+z*(-15+6*z))
    s = .5*(S(100)+S(10000))
    z = max(0.,min(1.,(phi-log(4))/.15))
    f = .3*(4*z*(1-z))**3
    fp = 384*z*z*(1-z)**2*(1-2*z)
    g = X*(X*X-1)
    H = .2+f*g*exp(w)
    assert abs(H-.2)<.15
    E = p*p+exp(-phi)*v*v+b*b+H
    Bp = (.75*A*E+(1-s+s*l)/64+beta)/R-R/(4*A)
    return (R/l,Bp,s/64,p/l,(-p*R/A-exp(-phi)*v*v/2-fp*g*exp(w)/2)/l,
            v/l,((p-R/A)*v-exp(phi+w)*f*(3*X*X-1)/2)/l,b/l,
            (-b*R/A-f*g*exp(w)/2)/l)


def step(y,h,beta):
    def add(r,z):
        return [a+r*d for a,d in zip(y,z)]
    f1 = rhs(y,beta)
    f2 = rhs(add(h/2,f1),beta)
    f3 = rhs(add(h/2,f2),beta)
    f4 = rhs(add(h,f3),beta)
    return add(h/6,[a+2*b+2*c+d for a,b,c,d in zip(f1,f2,f3,f4)])


def demo(sign,n,beta):
    y = [4.,1.,1.,log(4),.25,float(sign),0.,0.,0.]
    for _ in range(32):
        y = step(y,2.e-8/32,beta)
    assert y[0]>4+1.e-8
    estimates = []
    for j,area in enumerate((4.75,4.91)):
        while y[0]<area+.0006:
            y = step(y,.001,beta)
        assert abs(y[0]-area-.001)<.0005
        pairs = []
        last = 0.
        for i,t in enumerate(times):
            direction = (-1)**(i+j)
            moment = float(t)+direction*1.8e-10
            for _ in range(n):
                y = step(y,(moment-last)/n,beta)
            last = moment
            pairs.append((q(round(y[0]-direction*1.8e-10,12)),
                          q(round(y[1]+direction*1.8e-10,12))))
        estimates.append(estimate(pairs))
    delta = estimates[1]-estimates[0]
    assert (delta>q(".00015"))==(sign<0)
    print("beta %.10g sign %+d n=%2d early %.9f late %.9f difference %+.9f"%
          (beta,sign,n,float(estimates[0]),float(estimates[1]),float(delta)))


if __name__=="__main__":
    budget()
    for rising in (True,False):
        assert panel([(F(2),F(3),F(1))]*3,left,rising)==(0,3*left/2)
    print("Illustration only, RK4 with alternating sensor and timing errors")
    for beta in (0.,float(beam)):
        for n in (8,16):
            for sign in (1,-1):
                demo(sign,n,beta)
    print("PASS")
