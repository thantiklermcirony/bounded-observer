"""Leading gravitational balances, c=1. Run python -B BalanceSheet.py beside Drive.py."""
from fractions import Fraction as Q
from math import comb, factorial
from Drive import budget

Z = Q(0)
x = lam = Q(1, 2)
a = [Q(151,315), Z, -Q(1,3), Z, Q(1,9), Z, -Q(1,36), Q(1,144)]


def diff(p):
    return [j*b for j,b in enumerate(p) if j]


def combine(weights):
    out = [Z]*8
    p = a
    for c in weights:
        for j,b in enumerate(p):
            out[j] += b*c
        p = diff(p)
    return out


def shift(p,u):
    return [sum(b*comb(k,j)*u**(k-j) for k,b in enumerate(p) if k>=j)
            for j in range(len(p))]


def bernstein(p,lo=Q(2,5),width=Q(1,5)):
    coeff = shift(p,lo)+[Z]*(8-len(p))
    return [sum(coeff[j]*Q(comb(k,j),comb(7,j))*width**j for j in range(k+1))
            for k in range(8)]


def moments():
    # Each of the two radial profiles contributes six independent uniform
    # axial shifts in [-1/120,1/120] in units T. A difference is a sum.
    m = [Q(1)]+[Z]*7
    for _ in range(12):
        m = [sum(comb(j,i)*m[j-i]*Q(1,(i+1)*120**i)
                 for i in range(0,j+1,2)) for j in range(8)]
    assert m[0] == 1 and m[2] == Q(1,3600)
    # Integrate twice the lower half of the CDF of 12 unit uniforms.
    absmean = Q(2*sum((-1)**k*comb(12,k)*(6-k)**13 for k in range(7)),
                60*factorial(13))
    assert 0 < absmean**2 < m[2]
    return m,absmean


def angular():
    # Integrate p(z)|xz+y| and z p(z)|xz+y| on [-1,1], |y| < x.
    # Build from the second derivative 2 p(-y/x)/x, then constants.
    ev,od = [Z]*8, [Z]*8
    ev[0],od[1] = 5*x/16,Q(5,16)
    for j,c in enumerate([1,-2,1]):
        h = 2*j+2
        coef = Q(15*c,8)/x**(h-1)
        ev[h] = coef/(h*(h-1))
        od[h+1] = -coef/(x*(h+1)*h)
    return ev,od


def balances():
    D = combine([3,-3*x,x*x])
    H = combine([15,-15*x,6*x*x,-x**3])
    assert shift(H,x)[0] == Q(40133,5376)
    be = bernstein(H)
    assert min(be)>Q("7.4085") and max(be)<Q("7.4734")
    print("Bernstein interval for H",min(be),max(be))
    m,absmean = moments()
    e0 = Q(4,3)*lam*x**5  # E_star times T/hbar
    Eself = e0*(1-Q(7,4)*absmean)
    print("Solo energy times T/hbar %.12f" % float(Eself))
    ev,od = angular()
    # Equalities of polynomials in delay y, before radial averaging.
    d,h = shift(diff(D),x),shift(H,x)
    for j in range(8):
        if not j%2:
            assert -lam*d[j] == e0*((j==0)-Q(7,4)*ev[j])
        else:
            assert 2*lam*h[j] == -2*x*e0*Q(7,4)*od[j]
    print("Work and momentum transfer agree with outgoing TT energy and momentum.")
    for lag in [Z, Q(1,100)]:
        def mean(p,c):
            return sum(k*v for k,v in zip(shift(p,c),m))
        # Clock cross terms in units hbar/T, impulse cross terms in hbar/R.
        WA = -lam*mean(diff(D),x-lag)
        WB = -lam*mean(diff(D),x+lag)
        IA = lam*mean(H,x-lag)
        IB = -lam*mean(H,x+lag)
        cross = e0*(1-Q(7,4)*mean(ev,lag))
        rad_P = -2*x*e0*Q(7,4)*mean(od,lag)
        assert WA+WB == 2*cross and IA+IB+rad_P == 0
        assert (lag!=0) == (rad_P<0)
        assert abs(rad_P) <= 2*x*(Eself-abs(cross))
        print("Delay/T",lag)
        print("  Equal signs. Lab work T/hbar", *(f"{float(Eself+w):.12f}" for w in [WA,WB]))
        print("  Opposite signs. Lab work T/hbar", *(f"{float(Eself-w):.12f}" for w in [WA,WB]))
        print("  Impulses proportional to ab, R/hbar (A, B, field)",
              *(f"{float(j):.12f}" for j in [IA,IB,rad_P]))
        if not lag:
            assert Q("7.4085") < 2*IA < Q("7.4734")
            assert WA == WB and IA == -IB
        else:
            assert Eself-WB < -Q("0.00683") and Eself-WA > Q("0.01731")
            assert -Q("0.000114") < rad_P < -Q("0.000113")
            _,_,_,err,_ = budget(Q(1,10**26))
            assert err < Q("0.00546") and WB-Eself-err > Q("0.00137")
            print("Drive half-width 1e-26 T. Certified B gain > 0.00137 hbar/T.")
    assert max(bernstein(diff(diff(D)),Q("0.39"),Q("0.22"))) < -2
    def recharge(y):
        return Eself+lam*mean(diff(D),x+y)
    assert recharge(Q("0.00433093")) > 0 > recharge(Q("0.00433094"))
    print("Opposite signs. Lab B withdrawal changes sign for delay/T in (0.00433093, 0.00433094).")
    # M >= 4q/(3d^2), Theta = GM q T/(hbar R^3).
    assert 3*Q(4,3)*Q(1,8)*100/x == 100

def weak_example():
    # Distances in R, masses in m_P, lambda_R = R/l_P.
    lo,hi = Q(314,100),Q(22,7)
    mass, scale = 10**6, 10**82
    r0, r1 = Q(1,10),Q(1,8)
    def vol(r,pi):
        return 4*pi*r**3/3
    Mmin, Mmax = mass/vol(r1,hi), mass/vol(r0,lo)
    q = Q(354,1000)
    assert q*q > Q(1,8)
    # Fourier bounds for the six-shell density and spatial derivatives.
    A = [60**(3+j)*(Q(1,3+j)+Q(1,3-j))/(2*lo**2) for j in range(3)]
    assert A[0]<7400 and A[1]<500000 and A[2]<48000000
    assert A[1]*vol(r0,hi) < 2500
    # s and successive time derivatives with respect to t/R.
    sup = [1,1,1,1]
    def T(j,n):
        return q*A[2-j]*sup[j+n]/2
    assert Mmin > T(0,0)+2*T(1,0)+T(2,0)
    K = 3*10**8
    assert Mmax+max(T(j,n) for j in range(3) for n in range(2)) < K
    # Trace reversal costs <=3. Two spheres. Maximal 1/r and 1/r^2 integrals.
    h = 3*4*2*K*2*hi*r1**2
    dh = h+3*4*2*K*4*hi*r1
    assert h < 10**9 and dh < 2*10**10
    L = 12
    impulse = 8*K*vol(r1,hi)*L*dh
    assert impulse < 5*10**18
    assert impulse**2/(2*mass*scale) < Q(13,10**52)
    print("Spread reference passes the leading stress inequalities.")
    print("Bounds times R/l_P: |h| < 1e9, R |partial h| < 2e10.")
    print("Integrated Ward component in hbar/R < 5e18.")
    # Clock mass in hbar/R, nominal rate 1. Kinetic spread d < 2e32 hbar/T.
    inertia = 5*10**63
    mean_energy = Q(inertia,2)+Q(10**64,2*inertia)
    assert mean_energy < 10**64
    assert mean_energy/scale < Q(1,10**18)
    assert mean_energy*L*h/scale < Q(12,10**9)
    # First-order proper-time kick from the full, radially averaged tidal field.
    dP = q*dh/2*(Q(3,2)*2500*L+Q(1+L,2))
    assert dP < 2*10**14
    assert dP*L/(2*inertia) < Q(25,10**50)
    print("Leading tidal clock impulse < 2e14 hbar/R. Progress error/T < 2.5e-49.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    balances()
    weak_example()
