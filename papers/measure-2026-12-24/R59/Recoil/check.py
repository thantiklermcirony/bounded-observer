"""Certified examples for the classical recoil note. Python + python-flint."""
from fractions import Fraction as Q
from flint import arb as R, ctx

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
ctx.prec = 512
pi = R.pi()
k = 2*pi
# g is 4/3 on |u| <= 1/4, and (4/3) times a degree-7 ramp at each edge.
p = [1, 0, 0, 0, -35, 84, -70, 20]
area = sum(Q(a, i+1) for i, a in enumerate(p))
area2 = sum(Q(a*b, i+j+1) for i, a in enumerate(p) for j, b in enumerate(p))
C2 = Q(16, 9)*(1+area2)/2
assert area == Q(1, 2) and C2 > 1
print("Unit bump, plateau 4/3. Integral of g^2 =", C2)
G = R(C2.numerator)/C2.denominator
g = R(4)/3


def primitive(t, epoch):
    # Radius 1/k and zero velocity at the specified epoch.
    s = k*t
    j, y = (k*epoch).bessel_j(1), (k*epoch).bessel_y(1)
    r = (pi*epoch/2)*(j*s.bessel_y(0)-y*s.bessel_j(0))
    v = (pi*k*epoch/2)*(y*s.bessel_j(1)-j*s.bessel_y(1))
    return (t**2*(v*v+(k*r)**2)+t*r*v)/2


def circle(t, epoch=R(1)):
    return primitive(t, epoch)-primitive(R(1), epoch)


for s in [R(1), R("1.15")]:
    diff = primitive(s, s)-s**2/2
    assert diff.contains(0) and abs(diff)<R("1e-65")


def row(t, kind):
    # ell=1, T=3, p=1, blank added field, Writer backgrounds.
    j = (t**2-1)/4 if kind == "line" else circle(t)
    a = (j+circle(t,R("1.15"))+t.log()/4).exp()
    q = 1/(t/3).log()
    w = 1/a
    assert 0 < w < 1
    Ppeak = q*g/w
    d = q*q/(2*t*w)
    cost = G*d
    normal = G*q*q/(2*t)
    assert (cost-a*normal).contains(0)
    K = Ppeak**2/(2*a*t)
    assert K > 0 and Ppeak > 2*t
    # Upper bound on all future orthonormal Riemann components.
    curv = (2+(Ppeak/t)**2+2/t**2)/a**2
    # Natural log of the proper-time lower bound to the plateau edge.
    # Integrate only the second half of the outward interval.
    log_wait = K/16-R(8).log()
    # Lower bound at t=tau-w/4 for absolute Ricci scalar, on log scale.
    log_past = K/2 + 2*(Ppeak/(t*a)).log()-R(2).log()
    # Coefficient gained at late times, enclosing the entire modal tail.
    modes = (G/w-1)*q**2/(2*t)
    late_min = modes*(-1/(16*pi**2*t**2)).exp()
    assert 0 < late_min < modes < cost
    # Sharp bound when the aperture may change width, h fixed at both edges.
    Qpost = q
    D = Qpost**2/(2*t*w)
    Z = D/(1+(1+D**2).sqrt())
    budget = 2*(D.asinh()-Z)
    assert 0 < Z < 1 and 0 < budget < D
    assert (budget-(4*Z.atanh()-2*Z)).contains(0)
    opt_width = w*(2+(1+D**2).sqrt())/3
    assert w < opt_width < 1
    return [a, normal, cost, K, curv, log_wait, log_past, late_min, budget, opt_width]


print("T=3, unit proper length. Each quantity below is an Arb enclosure.")
keys = ["lapse", "normal cost", "area cost", "expansion jump", "curvature cap",
        "log wait floor", "log past |R| floor", "slope floor", "edge floor",
        "relaxed width"]
for name, epochs in [("circle", (8, 12, 20)), ("line", (8, 12, 20))]:
    print(name, "at t =", *epochs)
    values = [row(R(t), name) for t in epochs]
    for i, key in enumerate(keys):
        entries = [v[i] for v in values]
        print(key, *(a.str(8) for a in entries))
        if i in (1, 4, 9):
            assert entries[0] > entries[1] > entries[2]
        else:
            assert entries[0] < entries[1] < entries[2]
print("All checks passed.")
