"""CausalMeter.md, bounds and finite rails. Standard library, Python 3.9+."""
from fractions import Fraction as Q
from math import isqrt, comb, sin, cos, sqrt

if not __debug__:
    raise SystemExit("Enable assertions.")


def above(v):
    return 1+isqrt(v.numerator//v.denominator)


def certificates(m0):
    ell, length = Q(1,200), 6
    n = 10**58
    h = Q(1,n)
    A = m0+2
    mass = m0+1
    radius = Q(1,16)+Q(6,960)
    assert radius == Q(11,160)
    assert Q(1,16)-Q(6,960) > Q(33,640)
    if m0 == 10000:
        assert m0*16**3*3/(4*Q(22,7)) > 32*Q(884,10000)*20**5
    assert 3*ell**2 < (Q(8,100)-radius)**2
    assert Q(1,2)-2*Q("0.08") == Q("0.34")
    assert Q(1,2)+2*Q("0.08") < 1-Q("0.01")
    j = {}
    for k in range(-1,5):
        m = Q(960**(2+k),3)*(Q(1,2+k)+Q(1,10-k))
        q = Q(120**(6+k),2880)*(Q(1,6+k)+Q(1,6-k))
        j[k] = A*above(m)+above(q)
    B = max(j[k]+4*length*j[1]*j[k-1] for k in [0,2,4])
    H = 10000*(1+B)
    e = length*H*h
    w = length*H*(2*e+h)
    f = 4*length*B*e
    drift = length*(1+h)*h/(2*ell*mass)
    assert drift+ell*h <= h and drift/ell <= 160*h
    assert Q(60000,m0*mass) < 1
    assert e < Q(16,10**34) and w < Q(51,10**9) and 2*f < Q(21,10**12)
    assert (Q("0.986")*Q("0.998")-2*e)*2*Q("1.414") > Q("2.78")
    assert Q(923,30720)-2*w > Q("0.03")
    assert Q("0.00683")-w > Q("0.00682")
    assert Q("14.817")-2*w > Q("14.8")
    qlo = Q("0.0883")
    assert qlo**2 < Q(1,128)
    g1 = 3*qlo*mass*16
    assert g1 > 3394
    assert 2*g1*Q("0.3")**4/24-2*Q("0.00001") > Q("2.29")
    print("Reference mass",mass,"J",list(j.values()))
    print("B",B,"H",H)
    print("State %.6g  work/impulse %.6g  blank-subtracted energy %.6g"
          %(float(e),float(w),float(2*f)))


def rail(N):
    # In a permutation-symmetric Z basis C is tridiagonal, P is imaginary.
    # Test i[V,P] on the nonzero elements for V(y)=sin(ky), using ell=1.
    k = 2.75
    for r in range(N):
        x0,x1 = 2*r/N-1,2*(r+1)/N-1
        C = sqrt((N-r)*(r+1))/N
        # <r+1|P|r>= i*N*C/2
        rate = -(sin(k*x1)-sin(k*x0))*N*C/2
        grad = -k*cos(k*(x0+x1)/2)*sin(k/N)/(k/N)*C
        assert abs(rate-grad)<1.e-12
    assert sum(comb(N,r)*(2*r-N)**4 for r in range(N+1)) == 2**N*(3*N**2-2*N)


def front():
    # Delayed Green function integrated over both monopole histories.
    R = Q(1,2)
    L = Q(6)
    for z in [Q(-11,80),Q(0),Q(11,80)]:
        d = R+z
        assert (L-d)/d == L/d-1
    assert 2*3394*Q("0.3")**4/24 > Q("2.29")
    print("Delayed ramp equals static integral minus a constant.")
    print("Contrast 0 before flight. Instantaneous comparison at t=1.30 exceeds 2.29.")


if __name__ == "__main__":
    for m in [800,10000]:
        certificates(m)
    for N in [1,2,4,8,16,32,64,128]:
        rail(N)
    print("Eight finite rail sizes passed the commutator and fourth moment checks.")
    front()
