"""Global free-recoil thresholds in 3D and unweighted final-state density.

Parent rest energy 2 and unit speed. Each daughter has rest energy 1
and limiting speed 4/5. N=1 models an allowed single emission. N=2
models oppositely charged daughters with identical dispersions.

No work or momentum reservoir. Density is the integral of the energy
delta function against the N outgoing daughter momentum measures d^3k.
The parent momentum is fixed by conservation. Neither matrix elements,
normalizations of states, nor a decay rate are inferred.
"""
from fractions import Fraction as Rat
import csv
import math
import numpy as np

S = .8
A = S*S


def fast(p):
    return math.hypot(2., p)


def slow(r, n):
    return math.hypot(n, S*r)


def bisect(f, lo, hi):
    assert f(lo) <= 0 <= f(hi)
    for _ in range(68):
        mid = (lo+hi)/2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def threshold(n):
    # Rational bisection gives a certificate for the positive root.
    # Both P^2 and the cubic are strictly increasing for x>0.
    a = Rat(16,25)
    def poly(x):
        return n*n*x*x*(1+a+2*a*x)-4
    def squared(x):
        return (1+a*x)**2*n*n*(1+2*x)/(1-a)
    l, h = Rat(0), Rat(2)
    for _ in range(128):
        m = (l+h)/2
        if poly(m)<0:
            l=m
        else:
            h=m
    assert poly(l)<0<=poly(h)
    scale = 10**12
    i = math.isqrt(int(squared(l)*scale**2))
    assert Rat(i,scale)**2 < squared(l) <= squared(h) < Rat(i+1,scale)**2
    x = float((l+h)/2)
    r = n*math.sqrt((1+2*x)/(1-A))
    p = (1+A*x)*r
    q = p-r
    assert abs(q/fast(q)-A*r/slow(r,n)) < 2.e-15
    assert abs(fast(p)-fast(q)-slow(r,n)) < 5.e-15
    print(f"N={n} exact bracket {i/scale:.12f} < P* < {(i+1)/scale:.12f}")
    print("  x %.12f, r* %.12f, q* %.12f, outgoing speed %.12f" %
          (x,r,q,q/fast(q)))
    return p,r


def optimum(p,n):
    # An independent minimization uses equality of outgoing velocities.
    def derivative(r):
        return A*r/slow(r,n)-(p-r)/fast(p-r)
    r = bisect(derivative,0.,p)
    return r,fast(p)-fast(p-r)-slow(r,n)


def event(p,r,n):
    # Rotate the threshold transfer at a strictly larger incident p.
    # With two daughters, choose a nonzero relative transverse offset
    # that uses half the spare squared energy for forward emission.
    spare = (fast(p)-fast(p-r))**2-slow(r,n)**2
    assert spare>0
    h = math.sqrt(spare/(8*A)) if n==2 else 0.
    d = math.sqrt(n*n+A*r*r+n*n*A*h*h)
    c = (2*fast(p)*d+r*r-d*d)/(2*p*r)
    assert 0<c<1
    v = np.array([0.,0.,p])
    R = r*np.array([math.sqrt((1-c)*(1+c)),0.,c])
    daughters = np.tile(R/n,(n,1))
    if n==2:
        daughters[:,1]=[h,-h]
    recoil = v-R
    total = fast(np.linalg.norm(recoil))+sum(slow(np.linalg.norm(k),1) for k in daughters)
    assert np.linalg.norm(recoil+daughters.sum(axis=0)-v) < 2.e-13
    assert abs(total-fast(p)) < 2.e-13
    return math.degrees(math.acos(c)),h,abs(total-fast(p))


def prefactor(p,r,n):
    # Quadratic expansion in 3N daughter coordinates. In the orthogonal
    # relative coordinates the Hessian blocks are B repeated N-1 times
    # and B+N*C once. B and C are the slow and fast energy Hessians.
    f = fast(p-r)
    d = slow(r/n,1)
    B = np.diag([A/d,A/d,A/d**3])
    C = np.diag([1/f,1/f,4/f**3])
    determinant = np.linalg.det(B)**(n-1)*np.linalg.det(B+n*C)
    slope = p/fast(p)-(p-r)/f
    assert slope>0
    z = 1.5*n
    return (2*math.pi)**z*slope**(z-1)/(math.gamma(z)*math.sqrt(determinant))


def density(p,n,peak,order):
    # Integrate out the direction of the total daughter momentum R, r=|R|.
    # At fixed r the available daughter energy H ranges up to
    # Hmax=F(p)-F(p-r). Only r between the two collinear roots contributes.
    E = fast(p)
    def margin(r):
        return E-fast(p-r)-slow(r,n)
    lo = bisect(margin,0.,peak)
    hi = bisect(lambda r:-margin(r),peak,E/S)
    z,w = np.polynomial.legendre.leggauss(order)
    angle = np.pi*z/2
    r = (lo+hi)/2+(hi-lo)*np.sin(angle)/2
    wr = w*np.pi*(hi-lo)*np.cos(angle)/4
    D = np.hypot(n,S*r)
    if n==1:
        # Integral over cos(theta) supplies F(|p-R|)/(pr).
        return 2*np.pi/p * np.dot(wr,r*(E-D))

    # At fixed total daughter momentum R and energy H, integrate over
    # k1. The energy constraint fixes the angle between k1 and R.
    # Allowed E1 runs from H/2-b to H/2+b with
    # b=s*r/2*sqrt(1-4/(H^2-a*r^2)). Hence the internal density is
    # 2*pi/(a^2*r) times the integral of E1*(H-E1) on this interval.
    # The radial sine substitution above and the square below remove
    # endpoint square roots from the numerical integration.
    span = np.maximum(E-np.hypot(2.,p-r)-D,0.)[:,None]
    u = (z+1)/2
    delta = span*u**2
    H = D[:,None]+delta
    g = delta*(2*D[:,None]+delta)
    b = S*r[:,None]/2*np.sqrt(g/(4+g))
    integral = b*(H**2/2-2*b**2/3)
    return (2*np.pi)**2/(p*A**2) * (wr @ ((E-H)*integral*span*u) @ w)


def run():
    rows=[]
    for n in (1,2):
        pc,rc = threshold(n)
        measured = bisect(lambda p:optimum(p,n)[1],0.,20.)
        assert abs(measured-pc)<1.e-12
        factor=prefactor(pc,rc,n)
        print("  numerical P* %.12f, density coefficient %.10f, exponent %.1f" %
              (measured,factor,1.5*n-1))
        samples=[.5,2.,pc-.1,pc,pc+1.e-6,pc+.0001,pc+.01,pc+.1,
                 6.,6.76659660143107,8.,18.,82.]
        for p in sorted(samples):
            r,g = optimum(p,n)
            if p>pc:
                assert g>0
                angle,h,err = event(p,rc,n)
                rho = density(p,n,r,80)
                low = density(p,n,r,48)
                assert rho>0 and abs(rho-low)<5.e-7*rho
                ratio = rho/(factor*(p-pc)**(1.5*n-1))
                if p-pc<2.e-6:
                    assert abs(ratio-1.)<1.e-5
                    print("  density / leading approximation %.10f" % ratio)
            elif p==pc:
                assert abs(g)<1.e-13
                angle=h=rho=0.
                err=abs(g)
                ratio=''
            else:
                assert g<0
                angle=h=err=ratio=''
                rho=0.
            rows.append([n,pc,rc,p,r,g,angle,h,err,rho,ratio])
    with open("threshold.csv","w",newline="") as f:
        out=csv.writer(f)
        out.writerow(["daughters","P_threshold","transfer_threshold","P",
                      "transfer_optimal","max_surplus","angle_degrees_at_threshold_transfer",
                      "relative_transverse_per_daughter","energy_error",
                      "unweighted_density","density_over_leading"])
        out.writerows(rows)
    print("PASS  2 exact brackets, 26 momentum cases. Ideal kinematics only.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
