"""R200. Recoil, local slopes and the price of measuring a rare gap.
Python 3.12 with NumPy. No downloads. All events are synthetic.
"""
import math as m
import numpy as np

rng = np.random.default_rng(20031)
norm = np.linalg.norm
# Angular quadrature in the radiation calibration.
z, wz = np.polynomial.legendre.leggauss(42)
phi = np.pi * np.arange(88) / 44
r = np.sqrt(1 - z*z)
u = np.stack([np.outer(r, np.cos(phi)), np.outer(r, np.sin(phi)),
              np.broadcast_to(z[:, None], (42, 88))], axis=2).reshape(-1, 3)
weight = np.repeat(wz, 88)/(4*88)  # dOmega / (8 pi)
assert abs(sum(weight) - 0.5) < 1e-12
gamma = 0.5772156649015329


def F(v):
    uv = u @ v
    return (v - uv[:, None]*u)/(1 - uv[:, None])


def cusp(v, w):
    c = (1 - v@w) / m.sqrt((1 - v@v)*(1 - w@w))
    x = m.acosh(max(1., c))
    return 0. if x == 0 else x / m.tanh(x) - 1


def angular(velocities, charges, strength):
    amp = sum(a*F(v) for a, v in zip(charges, velocities, strict=True))
    return strength*weight*np.sum(amp*amp, axis=1)


def pair(velocities, charges, strength):
    assert abs(sum(charges)) < 1e-12
    return -strength*sum(charges[i]*charges[j]*cusp(v, velocities[j])
                         for i, v in enumerate(velocities) for j in range(i))


def log_accept(B, ratio):
    assert 0 < ratio <= 1 and B >= 0
    return -gamma*B - m.lgamma(1+B) + B*m.log(ratio)


def slope(y1, y2, d1, d2):
    return (y2-y1)/m.log(d2/d1)


def ball():
    v = rng.normal(size=3)
    return rng.uniform(.05, .72) * v/norm(v)


# Test the current identity with arbitrary kinematics before imposing
# conservation. Four charges here are signed, with inputs negative.
for _ in range(120):
    vv = [ball() for _ in range(4)]
    charges = [-1., -.7, 1., .7]
    measure = angular(vv, charges, .4)
    B = np.sum(measure)
    assert abs(B - pair(vv, charges, .4)) < 5.e-11
    h = 1 + .42*u[:, 0] - .21*u[:, 1]
    d1, d2 = .03, .43
    assert d2 < np.min(h)
    # Directly integrate the cost of excluding every point above d_i.
    logs = [log_accept(B, 1.) - measure @ np.log(h/d) for d in (d1, d2)]
    assert abs(slope(*logs, d1, d2) - B) < 1.e-11
    for d, y in zip((d1, d2), logs):
        assert log_accept(B, d/np.max(h)) <= y + 1.e-12
        assert y <= log_accept(B, d/np.min(h)) + 1.e-12
print('120 four-leg direct integrals matched the signed pair formula and weighted cuts.')

# Center of momentum, two particles with T(p) = |p|^2/2, one neutral.
# The current is a separate model input. No relativistic energy law is used.
n, a, _ = np.eye(3)
P = .45*n
gap, H, vmax = .90, 1., .8
strength = 2/(137*np.pi)
Lambda = .1
print('Centre-of-momentum example. The unit of momentum and mass is one.')
print('    t      B/t^2     accept   trials95    nests10   min false residual/t')
for j in range(5):
    t = .1/2**j
    D = t*t
    Z = 2*(H*t*t+(1+vmax)*D)/gap
    assert H*(2*t+2*Z+D) < gap/2
    pe = m.sqrt(P@P-t*t)*n + t*a
    B = strength*cusp(P, pe)
    assert abs(B - sum(angular([P, pe], [-1, 1], strength))) < 1.e-13
    assert B <= strength*.5*(norm(P-pe)/(1-vmax)**2)**2
    f = m.exp(log_accept(B, D/Lambda))
    # Synthetic hard bin probability t^4, independent launches.
    trials = m.ceil(m.log(.05)/m.log1p(-f*t**4))
    # Binomial fractional RMS of the rejection fraction, not of a fitted cross section.
    reject = -m.expm1(-B*m.log(10.))
    nests = m.ceil((1-reject)/(.01*reject))
    assert abs(slope(log_accept(B, D/(10*Lambda)), m.log(f), D/10, D) - B) < 1e-13
    violations = []
    for _ in range(80):
        # Arbitrary total radiation momentum in the allowed ball.
        S = D*rng.random()
        k = rng.normal(size=3)
        k *= S*rng.random()/norm(k)
        def energy(z):
            out = P + t*a + z*n
            other = -out-k
            return (out@out + other@other)/2 + S - P@P
        l, h = -Z, Z
        assert energy(l) < 0 < energy(h)
        for __ in range(55):
            x = (h+l)/2
            if energy(x) > 0: h = x
            else: l = x
        out = P+t*a+x*n
        other = -out-k
        assert max(norm(out), norm(other)) <= vmax
        assert norm(out+other+k) < 1.e-12 and abs(energy(x)) < 1.e-12
        assert norm(out-P-t*a) <= Z and norm(other+P+t*a) <= Z+D
        # A candidate transfer F(p)=p_x p_y violates the first-order law.
        bad = (out[0]*out[1]+other[0]*other[1])/t
        assert abs(bad-.90) < t + 2*vmax*(Z+D)/t
        violations.append(bad)
    print(f'{t:8.5f} {B/t**2:10.7f} {f:10.7f} {trials:10d} {nests:10d} {min(violations):10.6f}')
assert abs(B/t**2 - strength/(3*(1-.45**2))) < 1e-7
print('400 exact recoil checks. Tangent deficit held within the finite error bound.')


# All nearby charged pairs can reach a neutral target chart in this non-Lorentz example.
# E_charge=|p|^2/2, E_neutral(k)=|k|^2/3+.02 |k|^4 with a strictly positive Hessian.
def neutral(q):
    return (q@q) / 3 + .02*(q@q)**2


def neutral_speed(q):
    return (2/3 + .08*(q@q))*q


def vel_to_q(v):
    l, h = 0., 2.
    for _ in range(52):
        m0 = (l+h)/2
        if (2/3+.08*m0*m0)*m0 < norm(v): l = m0
        else: h = m0
    return v*m0/norm(v)


def boost(v, b):
    g = 1/m.sqrt(1-b@b)
    return (v+((g-1)*((v@b)/(b@b))-g)*b)/(g*(1-b@v))


for _ in range(150):
    p = .4*ball()
    d = ball()
    d /= norm(d)
    perp = np.cross(d,ball())
    v0 = p + .2*perp/norm(perp)
    q0 = vel_to_q(v0)
    t = rng.uniform(.005,.045)
    f = p+t*d
    goal = (f@f-p@p)/2
    l, h = -.25, .25
    for __ in range(52):
        off = (l+h)/2
        q = q0+off*d
        if neutral(q)-neutral(q-t*d)<goal: l = off
        else: h = off
    assert abs(neutral(q)-neutral(q-t*d)-goal) < 1.e-13
    assert norm(neutral_speed(q)-p)>.19
    b = ball()
    b1, b2 = cusp(p, f), cusp(boost(p,b),boost(f,b))
    assert abs(b1-b2) < 1.e-12
    # Different, bounded energy costs. Integrate directly in each coordinate system.
    for vi,vf in [(p,f),(boost(p,b),boost(f,b))]:
        measure = angular([vi,vf], [-1.,1.], 1.)
        h = 1 + .3*u[:, 1]
        logs = [log_accept(sum(measure), 1.) - measure @ np.log(h/d0) for d0 in (.02,.1)]
        assert abs(slope(*logs,.02,.1)-b1)<1.e-11
print('150 charged transitions closed with a nonquadratic neutral target. Exponent changes below 1e-11 for common test boosts.')
# A change to the ruler changes the fourth-order coefficient, even if the quadratic term matches.
def single(x):
    return x/m.tanh(x)-1


for x in (.04, .02, .01):
    miss = (single(2*x)/4-single(x))/x**4
    assert abs(miss + 1/15) < 3e-4
print('A twofold rapidity rescaling with a quarter gain left the predicted fourth-order discrepancy.')

# A fixed wide angular bin changes its inferred exponent with the cuts.
bs = (.04, .3)
def mix(d):
    return m.log(sum(m.exp(log_accept(b, d)) for b in bs)/2)
early = slope(mix(.05), mix(.5), .05, .5)
late = slope(mix(1e-16), mix(1e-15), 1e-16, 1e-15)
assert bs[0] < late < early < bs[1] and abs(late-bs[0]) < .0001
print(f'Unresolved mixture of B=0.04 and 0.30. Inferred slopes {early:.6f} then {late:.6f}.')
# A fixed-angle expansion need not control a shrinking deflection.
for t in (.1, .05, .025, .0125):
    small = t*t
    assert t>small and t>0  # mandatory radiation >=t rules out a t^2 budget
    expected = m.exp(log_accept(small, m.exp(-1/small))) if t>=.05 else m.exp(log_accept(small,1.)-1)
    assert abs(expected-m.exp(-1)) < .0001
print('Checked polynomial and exponential cut schedules and a mandatory-loss obstruction.')

