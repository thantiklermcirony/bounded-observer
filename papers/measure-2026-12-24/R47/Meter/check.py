"""Test the linear-generator cost, the echo and calibration failures.

Small matrices and scalar stress tests only. The analytic estimates use the
assumed R47 packet bound, independently of any Fourier discretization here.
"""
from math import pi, sqrt, sin
from fractions import Fraction as F
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

Y, P, s = 10600, 10**90, 18
k = F(80594, 34124)
eps = F(2, 10**7)
assert k>1
eta = eps + F(Y**6, 2*P**2)  # R_* >= sqrt(D) >= P/Y^3
adv2 = F(Y**3-1, 24*s*P)**2 / k
assert adv2 < F(1794, 10**84)**2
assert ((1+F(355,226)*(s-1))*eta)**2 < F(307, 10**13)

def bounds():
    star2 = (1+k)*P**2
    print("At s=18, P=1e90, Y=10600")
    print("Single-history advantage at most %.10g" % sqrt(adv2))
    print("Today, floor on strength for exact adjacent resolution %.10g" %
          (2*pi*s*sqrt(k)*P))
    print("Today, strength of matched phase comparison %.10g" %
          (2*pi*s*sqrt(star2)))
    print("Relative arm mismatch for first near-inversion %.10g" %
          float(1/(2*s*star2)))
    print("Ideal-arm parity error at most %.10g" %
          ((1+(s-1)*pi/2)*float(eta))**2)
    print("At 1 ppm shared gain error, at most %.10g" %
          ((1+(s-1)*pi/2)*(float(eta)+1e-6))**2)
    print("Upper bound on correct parity after arm mismatch at q=1 %.10g" %
          (pi*float(eps)/2)**2)

def speed():
    # A visible subsystem and an on-off path. In each interval the oscillator
    # and its eigenbasis can change. Controls may mix both paths.
    gen = np.random.default_rng(4701)
    def unitary(n):
        return np.linalg.qr(gen.normal(size=(n,n))+1j*gen.normal(size=(n,n)))[0]
    n, slots = 4, 8
    largest = 0.
    for _ in range(120):
        a = b = unitary(2*n)[:,0]
        cost = 0.
        for j in range(slots):
            v, control = unitary(n), unitary(2*n)
            floor = gen.uniform(.05,1)
            levels = floor + gen.uniform(0,2,size=n)
            q, width = gen.integers(1,6), 6
            t = gen.uniform(-4,4)
            h0 = np.sqrt(levels+q/width)
            h1 = np.sqrt(levels+(q+1)/width)
            delta = 1/(width*(np.min(h1)+np.min(h0)))
            assert delta <= 1/(2*width*sqrt(floor))
            def run(z, h):
                return control@np.r_[z[:n], v@(np.exp(1j*t*h)*(v.conj().T@z[n:]))]
            a, b = run(a,h0), run(b,h1)
            cost += abs(t)*delta
            dist = sqrt(max(0,1-abs(np.vdot(a,b))**2))
            limit = sin(min(pi/2,cost/2))
            assert dist <= limit+1e-10
            largest = max(largest,dist/limit)
    # One common eigenstate in a balanced on-off path attains the curve.
    f, g = sqrt(5+1/6), sqrt(5+2/6)
    for phase in np.linspace(0,pi,33):
        t = phase/(g-f)
        a, b = [np.array([1,np.exp(1j*t*u)])/sqrt(2) for u in (f,g)]
        assert abs(1-abs(np.vdot(a,b))**2-sin(phase/2)**2)<1e-12
    print("960 changing-basis comparisons passed, largest distance/bound %.6f" % largest)
    print("33 sharp eigenstate comparisons passed")

def echo():
    # Compare the explicit controlled-arm phase with the rationalized
    # formula, including finite background spread and shared gain error.
    largest = 0
    tests = 0
    for red in (1,2,8):
        b0 = 200**2*(1/red**3+float(k)/red**6)
        target = sqrt(b0)
        duration = 2*pi*s*target
        for q in range(1,s+1):
            m = q-1
            for gain in (0,-.001,.1):
                for scale in (.03,.35,.9,.999999,1,1.0001,1.1,2,18):
                    base = scale**2*b0
                    u,v = sqrt(base+q/s),sqrt(base+1/s)
                    d = (u+v)/(2*target)
                    phase = pi*m*(1+gain)/d
                    # Direct subtraction is only viable in these toy examples.
                    assert abs(phase-duration*(1+gain)*(u-v))<5e-8
                    p = sin((phase-pi*m)/2)**2
                    limit = ((1+pi*m/2)*(abs(d-1)+abs(gain)))**2
                    assert p <= limit+2e-14
                    if limit>1e-13:
                        largest = max(largest,p/limit)
                    tests += 1
    # Deliberately test the near-zero denominator tail.
    for m in (1,2,17):
        for x in np.geomspace(1e-10,1e5,501):
            assert abs(sin(pi*m*(1/x-1)/2)) <= (1+pi*m/2)*abs(x-1)+1e-13
    print("%d echo comparisons passed, largest error/bound %.6f" % (tests,largest))
    print("1503 denominator checks passed")
    # Swap both the routes and which generator each physical path realizes.
    # Constant path gains cancel, but a constant generator bias does not.
    swap = np.array([[0,1],[1,0]])
    trials = 0
    for g,h in ((.94,1.06),(.45,1.55),(.3,.6)):
        for q in range(1,s+1):
            u,v = sqrt(8+q/s),sqrt(8+1/s)
            t = 2*pi*s*sqrt(8)
            first = np.diag(np.exp(1j*t*np.array([g*u,h*v])/2))
            second = np.diag(np.exp(1j*t*np.array([g*v,h*u])/2))
            actual = swap@second@swap@first
            ideal = np.diag(np.exp(1j*t*(g+h)*np.array([u,v])/2))
            assert np.max(abs(actual-ideal))<1e-11
            trials += 1
    print("%d route reversal checks passed" % trials)
    # Absolute subtraction fails even in much smaller floating-point models.
    base = float((1+k)*P**2)
    assert sqrt(base+2/s)-sqrt(base+1/s)==0
    phase = 2*pi*sqrt(base)/(sqrt(base+2/s)+sqrt(base+1/s))
    assert abs(phase-pi)<1e-14
    print("Adjacent model phases at P=1e90, naive 0, rationalized %.10g" % phase)

if __name__ == "__main__":
    bounds()
    speed()
    echo()
