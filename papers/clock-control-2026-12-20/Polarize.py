"""Orientation tests for radial tidal pulses. Python 3, standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, isqrt

Z,O = Q(0),Q(1)
axes = [(O,Z,Z),(Z,O,Z),(Z,Z,O)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]


def spin(a,n):
    p = [x-dot(a,n)*v for x,v in zip(a,n)]
    return [p[i]*p[j]-dot(p,p)*((i==j)-n[i]*n[j])/2
            for i,j in product(range(3),repeat=2)]


def geometry():
    dirs = set()
    for v in product(range(-3,4),repeat=3):
        r2 = dot(v,v)
        r = isqrt(r2)
        if r and r*r==r2:
            dirs.add(tuple(Q(x,r) for x in v))
    probes = axes+[(Q(1,3),Q(2,3),Q(2,3)),(Q(-2,3),Q(1,3),Q(2,3))]
    for n in dirs:
        for a,b in product(probes,repeat=2):
            s = (1-dot(n,a)**2)*(1-dot(n,b)**2)
            t = 2*dot(spin(a,n),spin(b,n))
            assert s-t == 2*dot(n,cross(a,b))**2
            if a==b:
                assert s==t
        assert all(sum(row)==0 for row in zip(*(spin(a,n) for a in axes)))
        assert sum(1-dot(n,a)**2 for a in axes)==2
    print(len(dirs)*len(probes)**2,"ordered TT contractions and scalar differences verified.")


def local():
    m2,m4 = Q(1,3),Q(1,5)
    m22 = (1-3*m4)/6
    V = 1-2*m2+m4
    S = 1-2*m2+m22
    T = 2*m22-S
    assert V == Q(8,15) and V/2==Q(4,15)
    assert T/V == -Q(1,2) and S/V == Q(3,4)
    for i in range(11):
        f = Q(i,10)
        co = (f*S+(1-f)*T)/V
        assert 3+6*co == 4*f/V == Q(15,2)*f
    for name,c in (("TT",T/V),("Scalar",S/V)):
        print(name,"normalized orthogonal covariance, sum, difference, trace:",
              c,2+2*c,2-2*c,3+6*c)


def derivative(p):
    return [i*b for i,b in enumerate(p) if i]


def shift(p,z):
    return [sum(comb(i,j)*b*z**(i-j) for i,b in enumerate(p) if i>=j)
            for j in range(len(p))]


def bernstein(p):
    n = len(p)-1
    a = shift(p,Q(2,5))
    return [sum(a[j]*Q(comb(k,j),comb(n,j))*Q(1,5)**j for j in range(k+1))
            for k in range(n+1)]

def kernels():
    # Retarded responses from F(r) = A(r)/r. Test on A = r^j at R.
    x = Q(1,2)
    for j in range(8):
        A,Ap,App,Appp = (x**j,j*x**(j-1),j*(j-1)*x**(j-2),
                         j*(j-1)*(j-2)*x**(j-3))
        Fp = (j-1)*x**(j-2)
        Fpp = (j-1)*(j-2)*x**(j-3)
        Fppp = (j-1)*(j-2)*(j-3)*x**(j-4)
        axial = 8*(Fpp/x**2-Fp/x**3)
        orth_s = 2*Fppp/x
        assert x**5*axial/8 == 3*A-3*x*Ap+x*x*App
        assert x**5*(axial+2*orth_s)/8 == x**2*(x*Appp-App)/2

    # a(z)=b8(4+z) for 0<=z<=1.
    a = [Q(comb(7,j)*sum((-1)**i*comb(8,i)*(4-i)**(7-j)
                         for i in range(5)),factorial(7)) for j in range(8)]
    ap = derivative(a)
    app = derivative(ap)
    appp = derivative(app)
    D = [3*y-3*x*p+x*x*r for y,p,r in zip(a,ap+[Z],app+[Z,Z])]
    B = [x*p-y for y,p in zip(app,appp+[Z])]
    assert min(bernstein(D)) > Q("1.52") and max(bernstein(D)) < Q("1.54")
    b2 = bernstein(derivative(derivative(B)))
    assert min(b2)>-Q("4.1") and max(b2)<0
    mid = shift(B,x)[0]
    assert mid == Q(169,192)
    lo,hi = mid-Q("4.1")/1200,mid
    assert lo>Q("0.8767") and hi<Q("0.881")
    m = [O]+[Z]*7
    for _ in range(12):
        m = [sum(comb(j,i)*m[j-i]*Q(1,(i+1)*120**i)
                 for i in range(0,j+1,2)) for j in range(8)]
    b6 = dot(shift(B,x),m)
    assert lo<b6<hi
    print("B(1/2)",mid,"mean B in [%.9f, %.9f]" % (float(lo),float(hi)))
    print("Six-shell mean B %.12f" % float(b6))
    return lo,hi,b6


def robustness(lo,hi,b6):
    # Upper bound on 72 log(4/3), via atanh(1/7).
    z = Q(1,7)
    integ = 144*(z+z**3/3+z**5/(5*(1-z*z)))
    pi_lo,pi_hi = Q("3.14"),Q(22,7)
    assert (pi_hi/90)**2 < Q(1,800)
    for power,err,rmin,phierr in [
        (Q(1,2),Q(".005"),Q(".986"),Q(".0051")),
        (Q(7),Q(".02"),Q(".80"),Q(".0251"))
    ]:
        v = power*integ/(480*pi_lo)
        assert 1-2*v>rmin
        assert phierr-phierr**3/6 > err/rmin
        gain = Q(".01")
        tilt = Q(1,800)
        total = 4*power*Q("1.54")*(gain+3*(1+gain)*tilt)+6*phierr
        phase_min,phase_max = power*lo/2,power*hi/2
        print("Lambda",power,"six-shell scalar phase %.12f" % float(power*b6/2))
        print("  Radius floor",float(rmin),"phase error below %.6f" % float(total+Q("0.000001")))
        if power==Q(1,2):
            assert total<Q(".074")
            b = phase_min-total
            assert 0 < b < phase_max+total < 1 and b-b**3/6 > Q(".14")
        else:
            assert total < Q(".75")
            assert 1-total**2/2 > Q(".71")
            d = max(pi_hi-phase_min,phase_max-pi_lo)+total
            assert 1-d*d/2 > Q(".65")
        N = 24/err**2
        assert N.denominator==1 and sum(Q(6**j,factorial(j)) for j in range(20)) > 400
        print("  Trials per real quadrature with sampling error alone", N)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    geometry()
    local()
    robustness(*kernels())
