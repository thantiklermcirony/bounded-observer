"""Positive streams and their resolved stress. Run beside Tides.py, standard library."""
from fractions import Fraction as Q
from itertools import product
from math import cos, sin
from Tides import tidal, div

Z = Q(0)
tau = Q(1, 2)
v = Q(1, 2)
T = tau/2
a = v*T
F = Q(3)
axes = (1, 2, 3)
pairs = [(i, j) for i in range(4) for j in range(i, 4)]


def q(t):
    x = t/tau
    return x*x*(1-x)**2 if 0 < x < 1 else Z


def h(t):
    x = t/tau
    return 2*x*(1-x)*(1-2*x)/tau if 0 < x < 1 else Z


def primitive(t):
    x = min(Q(1), max(Z, t/tau))
    return tau*(x**3/3-x**4/2+x**5/5)


def quadrature(n):
    # Interpolate on n interior rational points, then integrate on [0,1].
    x = [Q(i, n+1) for i in range(1, n+1)]
    result = []
    for j, p in enumerate(x):
        co = [Q(1)]
        for i, y in enumerate(x):
            if i != j:
                co = [(b-y*c)/(p-y) for b, c in zip([Z]+co, co+[Z])]
        w = sum(b/(k+1) for k, b in enumerate(co))
        result.append((p, w))
    for k in range(n):
        assert sum(w*s**k for s, w in result) == Q(1, k+1)
    return result


nodes = quadrature(8)
line = [(sign*x*a, a*w) for x, w in nodes for sign in (-1, 1)]


def point_data(t, s):
    # Two energy deviations at a regular point. Right-hand value at zero.
    d = abs(s)/v
    right = h(t-d)/v
    left = -h(t-2*T+d)/v
    return (right, left) if s >= 0 else (left, right)


def masses(t):
    return ((-a, 2*q(t-T)), (Z, -2*(q(t)+q(t-2*T))), (a, 2*q(t-T)))


def potential(t, s):
    d = abs(s)/v
    return v*(primitive(t-d)-primitive(t-2*T+d)) if abs(s) <= a else Z


def piecewise(t):
    # Additional breaks for the compact polynomial in retarded time.
    cut = {Z, a}
    for x in (t, t-tau, 2*T-t, 2*T+tau-t):
        if 0 < x < T:
            cut.add(v*x)
    cut = sorted(cut)
    for l, r in zip(cut, cut[1:]):
        for s, w in nodes:
            for sign in (1, -1):
                yield sign*(l+(r-l)*s), (r-l)*w


def balances():
    for n2 in (1, 2):
        assert n2*v*v < 1 and 2*F*n2*v*v < 2*F
        # Outgoing minus incoming energy flux for the two beams at a wall.
        assert 2*F*v*v*n2 == (F*v)*2*v*n2
    assert F > 1/(2*tau*v) and 1 > 4*Q(1, 16)
    for n in range(-4, 45):
        t = n*tau/20
        E = J = P = M = Q2 = Z
        for s, m in masses(t):
            E += m
            P += s*m
            Q2 += s*s*m
            assert 1+m > 0
        for s, w in piecewise(t):
            l, r = point_data(t, s)
            assert min(l, r)+F > 0
            E += w*(l+r)
            P += w*s*(l+r)
            M += w*v*(l-r)
            Q2 += w*s*s*(l+r)
            J += w*potential(t, s)
        assert E == P == M == 0 and Q2 == 2*J
        # Local flux jumps at -a, 0 and +a per stream.
        changes = [-h(t-T), h(t)+h(t-2*T), -h(t-T)]
        bounds = [(Z, Z), point_data(t, -a), (-h(t-2*T)/v, h(t)/v),
                  point_data(t, Z), point_data(t, a), (Z, Z)]
        for j, rate in enumerate(changes):
            A, B = bounds[2*j:2*j+2]
            assert v*(B[0]-A[0]) == -v*(B[1]-A[1]) == rate
    print("49 times. Exact flux jumps, energy, dipole, momentum and quadrupole.")
    print("Positive stream and storage margins, both speeds below one.")


def stream_average(t, s, degree):
    # Average the stream h(t-delay) over the required temporal window.
    def value(y):
        if degree == 2:
            return h(y)
        if degree == 1:
            return (q(y+tau/2)-q(y-tau/2))/tau
        return (primitive(y+tau)-2*primitive(y)+primitive(y-tau))/tau**2
    d = abs(s)/v
    l, r = value(t-d)/v, -value(t-2*T+d)/v
    return (l, r) if s >= 0 else (r, l)


def direct(w, center):
    # Compute the resolved source from streams and reservoirs, without f.
    # Vectors have a dummy zeroth coordinate. Sites use doubled coordinates.
    result = {}
    for i, j in pairs:
        if not w[i] or not w[j]:
            continue
        count = [(k == i)+(k == j) for k in range(4)]
        sites = [range(0, 5, 2) if count[0] != 1 else (1, 3)]
        for k in axes:
            if not w[k]:
                sites.append((0,))
            elif count[k] == 1:
                # The mixed line fits inside [0,1], the axis crosses zero.
                sites.append((1,) if center[k] else (-1, 1))
            elif count[k] == 2:
                sites.append(() if center[k] else (0,))
            else:
                sites.append((0, 2) if center[k] else (-2, 0, 2))
        for site in product(*sites):
            t = tau*site[0]/2
            points = [(Z, Q(1))] if i == j and i else line

            def weight(s):
                value = Q(1)
                for k in axes:
                    y = abs(Q(site[k], 2)-center[k]-w[k]*s)
                    if count[k] == 0:
                        value *= max(Z, 1-y)
                    elif count[k] == 1:
                        value *= int(y < Q(1, 2))
                    else:
                        assert not y and abs(w[k]) == 1
                return value

            total = Z
            for s, r in points:
                l, b = stream_average(t, s, count[0])
                total += r*weight(s)*(l+(-1)**count[0]*b)
            total *= w[i]*w[j]*v**(2-count[0])
            if count[0] == 2:
                total += sum(weight(s)*m for s, m in masses(t))
            if total:
                result[site, i, j] = total
    return result

def compare():
    ga = v*tau/30
    gm = 11*v*v*tau*tau/480
    assert potential(tau, Z) == ga
    assert sum(r*potential(tau, s) for s, r in line) == gm
    for i, j in pairs:
        if not i:
            continue
        center = [Z]+[Q(i != j and k in (i, j), 2) for k in axes]
        target = {}
        for sign in ((1, -1) if i != j else (1,)):
            w = [1]+[int(k == i)+sign*int(k == j and i != j) for k in axes]
            factor = Q(sign, 2) if i != j else Q(1)
            for key, value in direct(w, center).items():
                target[key] = target.get(key, Z)+factor*value
        target = {k: b for k, b in target.items() if b}
        site = (2,)+tuple(int(2*x) for x in center[1:])
        pred = tidal({(site, i, j): ga if i == j else gm})
        assert target == pred and not div(target)
    print("All six discrete source columns from direct window integrals match Tides.")
    print("Diagonal gain", ga, "and mixed gain", gm)
    return ga, gm


def pulses(ga, gm):
    count = 0
    # Resolve one command at each potentially contributing lag.
    taps = {n: (potential(n*tau,Z), sum(r*potential(n*tau,s) for s,r in line))
            for n in range(-5,9)}
    first = [0, 0, 0]
    for weights in product((-1, 0, 1), repeat=6):
        if not any(weights):
            continue
        kind = int(sum(weights) == 0)+int(sum(weights) == 0 and
                                          sum(j*a for j, a in enumerate(weights)) == 0)
        first[kind] += 1
        # Responses of both mapped columns for q(t) and its translates.
        for col, gain in enumerate((ga,gm)):
            measured = [sum(b*taps[n-j][col] for j,b in enumerate(weights))
                        for n in range(9)]
            assert measured == [0]+[gain*b for b in weights]+[0,0]
            assert sum(measured) == gain*sum(weights)
            assert sum(j*x for j, x in enumerate(measured)) == gain*sum(
                (1+j)*x for j, x in enumerate(weights))
        for d in range(3):
            # Borders of all individual pulses have zero local command.
            assert h(d*tau) == q(d*tau) == 0
        count += 1
    assert first == [588, 126, 14]
    print(count, "nonzero lists. Orders 0, 1, and at least 2:", *first)


def sinc(x):
    return sin(x)/x if x else 1.0


def angular():
    # Direct integration of the delayed profile versus the two sinc factors.
    count = 0
    fine = [(sign*x*a,a*w) for x,w in quadrature(14) for sign in (-1,1)]
    for omega, k in product((-10., -1.2, 0., 2.4, 13.), (-7., -2., 0., 3., 11.)):
        val = 0j
        for s,r in fine:
            y = (float(T)-abs(float(s/v)))
            angle = omega*float(T)-k*float(s)
            val += float(v*r)*2*y*sinc(omega*y)*complex(cos(angle), sin(angle))
        x = float(T)*omega
        left = (x-k*float(a))/2
        right = (x+k*float(a))/2
        scale = sinc(left)*sinc(right)
        pred = 2*float(a*a)*complex(cos(x), sin(x))*scale
        assert abs(val-pred) < 1e-10
        assert abs(scale-1) <= (x*x+(k*float(a))**2)/12+1e-14
        count += 1
    print(count, "angle and frequency comparisons by numerical quadrature.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    balances()
    pulses(*compare())
    angular()
