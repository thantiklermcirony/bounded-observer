"""R54. Certified distance budgets and scheduling tests. Standard Python 3.
Run python -B check.py with assertions enabled. Floating point is used only
to suggest endpoints whose enclosing inequalities are then verified exactly.
"""
from fractions import Fraction as F
from math import comb, isqrt, log
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")

# Fixed grids for endpoints, function values, and Simpson panels.
E, V, N = 10**12, 10**16, 8192
assert N % 2 == 0


def bounds(a, digits=9):
    """Round both ends of a rational interval outwards."""
    lo, hi = a
    assert lo <= hi
    base = 10**digits

    def dec(m):
        t = abs(m)
        return ("-" if m < 0 else "") + f"{t//base}.{t%base:0{digits}d}"
    return "["+dec(int(lo*base//1))+", "+dec(int(-(-hi*base//1)))+"]"


def plus(a,b):
    return a[0]+b[0], a[1]+b[1]


def minus(a,b):
    return a[0]-b[1], a[1]-b[0]


def ln(q):
    assert q > 0
    u = (q-1)/(q+1)
    n = 44
    p = 2*sum(u**(2*k+1)/(2*k+1) for k in range(n))
    err = 2*abs(u)**(2*n+1)/((2*n+1)*(1-u*u))
    return p-err, p+err


def derivative_bound(pre, sound):
    # Majorize terms c*t^p*(a+d*t^m)^(-r) after four derivatives.
    # 0<=t<=1 and a>=1, so sum the absolute coefficient bounds.
    d, m = (1,3) if pre else (2,6)
    c = 1+int(not pre)+int(sound)  # sqrt(2)<2, 2 sqrt(2)<3
    p = 4 if sound and not pre else 1
    terms = [(F(c), p, F(3,2) if sound else F(1))]
    for _ in range(4):
        new = []
        for c,p,r in terms:
            if p:
                new.append((c*p, p-1, r))
            new.append((c*r*d*m,p+m-1,r+1))
        terms = new
    return sum(c for c,p,r in terms)


@lru_cache(None)
def primitive(pre, sound, q):
    # Integrate 0 to q/E. Prelaunch variable t=b; postlaunch t=v^(-1/6).
    # q/E is a LOWER bound on the exact endpoint, within 4/E.
    assert 0 <= q <= E
    if q == 0:
        return F(0), F(0)
    d = E*N
    p = 0
    if pre:
        da,db,dc = 2*d**3, V*d**2, 2*V**2*d**7
    else:
        da,db,dc = d**6, 2*V*d**5, 8*V**2*d**10
    for j in range(1,N+1):
        t = j*q
        den = da+t**3 if pre else da+2*t**6
        if sound:
            val = isqrt(dc*(t*t if pre else t**8)//den**3)
        else:
            val = db*t//den
        p += val*(1 if j==N else 4 if j%2 else 2)
    approx = F(q*p, E*3*N*V)
    error = derivative_bound(pre,sound)/(45*N**4)
    # All integrands <=2. Endpoint slack is unnecessary at the exact 1.
    return approx-error, approx+error+F(1,V)+(F(8,E) if q<E else 0)


@lru_cache(None)
def pre_endpoint(v):
    assert 0 < v < 1
    q = int(float(v)**(1/3)*E)-1
    assert F(q,E)**3 < v < F(q+4,E)**3
    return q


@lru_cache(None)
def post_endpoint(z):
    assert z > 0
    v = 1+3*float(z)
    for _ in range(12):
        v -= (v-1+2*log(v)-3*float(z))*v/(v+2)
    q = int(v**(-1/6)*E)-1
    a,b = F(q,E), F(q+4,E)
    assert 0 < a < b <= 1
    # z(t)=(t^-6 - 1 -12 ln t)/3 decreases strictly.
    assert a**-6-1-12*ln(a)[1] > 3*z > b**-6-1-12*ln(b)[0]
    return q


def before(v,sound):
    # From given v to launch, v=1.
    return minus(primitive(True,sound,E),primitive(True,sound,pre_endpoint(v)))


def after(z,sound):
    # From a postlaunch reading to infinity.
    q = E if not z else post_endpoint(z)
    return primitive(False,sound,q)


def travel(a,b,sound):
    return minus(after(a,sound),after(b,sound))


def prepare(v,sound):
    return plus(before(v,sound),travel(0,1,sound))


def lead(v):
    a,b = ln(3/(2+v))
    return a/3,b/3


def sheets(D):
    # Complete transverse sheets for 128 longitudinal midpoint samples.
    def count(r):
        return sum(F(k,512)**2 + F(1,8192) <= r*r for k in range(-127,128,2))
    assert count(D[0]) == count(D[1])
    return count(D[0])


def profile(D):
    # A full transverse sheet at x is covered iff x^2+2/128^2 <= D^2.
    # All accessible shares have |x|<=D. Bound the fraction of source weight.
    def weight(x):
        u = min(1, 4*x)
        return sum(F((-1)**j*comb(6,j),2*j+1)*u**(2*j+1) for j in range(7))
    r2 = D[0]**2-F(1,8192)
    a = F(isqrt(r2.numerator*E**2//r2.denominator),E)
    return weight(a)/weight(1),weight(D[1])/weight(1)


def main():
    D2 = F(1,16)+F(1,8192)
    root = isqrt(D2.numerator*E**2//D2.denominator)
    radius = (F(root,E), F(root+1,E))
    print("Covering radius for full slab on 4 x (1/64) x (1/64):",bounds(radius,11))
    print("All brackets rounded outwards. Finite travel distances from background only.")
    for sound in (False,True):
        name = "sound" if sound else "light"
        print("\n"+name, "comoving distances")
        print("Fourth derivative majorants, pre and post:", derivative_bound(True,sound),derivative_bound(False,sound))
        life = plus(primitive(True,sound,E),after(0,sound))
        print("v -> 0 to infinity  ",bounds(life))
        print("v=0.1 to launch     ",bounds(before(F(1,10),sound)))
        print("v=0.1 to z=1        ",bounds(prepare(F(1,10),sound)))
        for a,b in [(0,1),(1,2),(2,3),(0,3),(3,22),(3,23),(3,30)]:
            print(f"z={a} to {b:<2}           ",bounds(travel(a,b,sound)))
        for z in range(4):
            print(f"z={z} to infinity     ",bounds(after(z,sound)))
        assert life[1] < 1
        assert after(0,sound)[1]**2 < 4*F(3,16)
        print("128 transverse sheets within each two-leg budget")
        start = travel(0,1,sound)
        finish = after(3,sound)
        for title, prep in [("z=0",start),("v=0.1",prepare(F(1,10),sound))]:
            common = tuple(min(a,b) for a,b in zip(prep,finish))
            print(f" from {title:6} to z=1, return after z=3:",sheets(common))
            print(" accessible fraction of smooth slab weight:",bounds(profile(common),6))
        if sound:
            assert prepare(F(1,10),sound)[1] < radius[0]
            assert after(3,sound)[1] < radius[0]
            lo,hi = F("0.02997881"),F("0.02997882")
        else:
            assert prepare(F(1,10),sound)[0] > radius[1]
            assert travel(3,23,sound)[0] > radius[1]
            assert F(95,100)*min(prepare(F(1,10),sound)[0],travel(3,30,sound)[0]) > radius[1]
            assert prepare(F(1,10),sound)[1] < F(17,64)
            assert min(prepare(F(9,100),sound)[0],travel(3,30,sound)[0]) > F(17,64)
            print("Light axis routing target 17/64, v=.09 to z=1:",bounds(prepare(F(9,100),sound)))
            print("Light axis routing target 17/64, v=.08 to z=1:",bounds(prepare(F(8,100),sound)))
            assert travel(3,F("22.1551140"),sound)[1] < radius[0]
            assert travel(3,F("22.1551141"),sound)[0] > radius[1]
            print("Earliest return z, depart at z=3: [22.1551140, 22.1551141]")
            lo,hi = F("0.14136624"),F("0.14136625")
        assert prepare(lo,sound)[0] > radius[1] and prepare(hi,sound)[1] < radius[0]
        print("Latest start v for arrival by z=1:",bounds((lo,hi),8))
        print("Minimum proper lead in H0^-1:",bounds((lead(hi)[0],lead(lo)[1])))
    print("\nProper lead at v=0.1:",bounds(lead(F(1,10))))
    print("All interval checks passed.")


if __name__ == "__main__":
    main()
