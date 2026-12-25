"""R185 Clock.md. Deterministic quadratures and finite exact identities."""
from cmath import exp
from fractions import Fraction
from math import asinh, cos, fsum, pi, sin, sqrt


# E = hbar = gap = 1, final a = 2. Each qubit starts in |+>.
center = 12
energies = (0, 1, 1, 2)


def primitive(a, q):
    return sqrt(a*a + q) - sqrt(q)*asinh(sqrt(q)/a)


def unscaled(q):
    return 2*(primitive(2, q) - primitive(1, q))


root_alpha = (2*unscaled(center+1)-unscaled(center)-unscaled(center+2))/pi
assert root_alpha > 0


def action(q):
    return unscaled(q)/root_alpha


def elapsed(q):
    return (asinh(sqrt(q))-asinh(sqrt(q)/2))/(root_alpha*sqrt(q))


def unitary(q):
    return exp(-1j*action(q))


def inner(v, w):
    return sum(x.conjugate()*y for x, y in zip(v, w))


def norm2(v):
    return inner(v, v).real


def integrate(f, lo, hi, n):
    """Composite Simpson rule on one smooth piece, real or complex."""
    assert n % 2 == 0 and lo < hi
    step = (hi-lo)/n
    z = [f(lo), f(hi)]
    z.extend((4 if j % 2 else 2)*f(lo+j*step) for j in range(1, n))
    return step/3*complex(fsum(u.real for u in z), fsum(u.imag for u in z))


def scale_state(p):
    return [unitary(p+k)/2 for k in energies]


target = scale_state(center)
tau = elapsed(center+1)
assert abs(norm2(target)-1) < 1e-13
assert abs(2*abs(target[0]*target[3]-target[1]*target[2])-1) < 1e-12
assert abs((action(center+1.0001)-action(center+0.9999))/0.0002-tau) < 2e-7


def read(width, n):
    lo, hi = center-width/2, center+width/2
    assert lo >= max(energies)

    def xi(p):
        if not lo < p < hi:
            return 0.0
        return sqrt(2/width)*sin(pi*(p-lo)/width)

    def density(p):
        return xi(p)**2

    assert abs(integrate(density, lo, hi, n)-1) < 1e-12
    # Fixed scale, discard the clock energy.
    def fidelity(p):
        return density(p)*abs(inner(target, scale_state(p)))**2
    fs = integrate(fidelity, lo, hi, n).real
    # TV distance and overlap of the unit energy shift. Split at the crossover.
    d = min(1, 1/width)
    tv = d+sin(pi*d)/pi
    overlap = (1-d)*cos(pi*d)+sin(pi*d)/pi
    mid = center+0.5
    if width > 1:
        exact_tv_check = integrate(density, mid-1, mid, n).real
        exact_overlap_check = integrate(lambda p: xi(p)*xi(p-1), lo+1, hi, n).real
        assert abs(tv-exact_tv_check) < 2e-12 and abs(overlap-exact_overlap_check) < 2e-12
    assert fs <= (1+tv)/2+1e-11 and tv**2+overlap**2 <= 1+1e-12
    if width < 1:
        # Closed lower estimate in Clock section 5. No numerical optimization.
        delta = width*pi*(18/(13-width/2))**1.5/2
        assert fs >= cos(delta/2)**4 > 0.999
    else:
        assert (1+tv)/2 < 0.55

    # In material time the reduced state is obtained by tracing q.
    # Integrate in q, piecewise at all endpoints of the shifted supports.
    cuts = sorted({p+k for p in (lo, hi) for k in energies})
    span = cuts[-1]-cuts[0]

    def sum_pieces(f):
        return sum(integrate(f, x, y, n) for x, y in zip(cuts, cuts[1:]))

    def phi(q, k):
        return exp(1j*(q-k)*tau)*xi(q-k)/2

    def projected(q):
        return abs(inner(target, [phi(q, k) for k in energies]))**2

    ft = sum_pieces(projected).real
    assert ft <= 0.5+1e-10
    if width < 1:
        assert abs(ft-3/8) < 1e-10
    for k in set(energies):
        assert abs(sum_pieces(lambda q: abs(phi(q, k))**2)-0.25) < 1e-10
    # Conditional event seen from both frames. First integrate using p and the
    # clock POVM. Then project on the geometry packet using q and the same tau.
    at_scale, at_time = [], []
    for k in energies:
        at_scale.append(integrate(lambda p: xi(p)*unitary(p+k)*exp(1j*p*tau),
                                  lo, hi, n)/(2*sqrt(2*pi)))
        at_time.append(sum_pieces(lambda q: phi(q, k)*unitary(q))/sqrt(span))
    err = max(abs(x-sqrt(span/(2*pi))*y) for x, y in zip(at_scale, at_time))
    assert err < 5e-9 and 0 < norm2(at_time) <= 1
    joint = abs(inner(target, at_scale))**2/norm2(at_scale)
    assert abs(joint-abs(inner(target, at_time))**2/norm2(at_time)) < 1e-8
    return fs, ft, (1+tv)/2, joint, norm2(at_time), err


def sharpness(n):
    # Arbitrary phase law, energy bands of length 1, not the Friedmann kernel.
    assert n % 2
    signs = [1 if j % 4 < 2 else -1 for j in range(n+2)]
    amp = [Fraction(signs[j]+2*signs[j+1]-signs[j+2], 4) for j in range(n)]
    assert sum(x*x for x in amp)/n == (1+Fraction(1, n))/2


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print("E=hbar=gap=1   a=2   p0=12")
    print(f"alpha={root_alpha**2:.12g}   tau={tau:.9f}")
    for w in (1/64, 20):
        panels = 8192 if w > 1 else 2048
        first = read(w, panels)
        second = read(w, 2*panels)
        assert max(abs(x-y) for x, y in zip(first[:5], second[:5])) < 1e-8
        fs, ft, bound, joint, probability, err = second
        print(f"width={w}   launch time sd={pi/w:.8f}")
        print(f"  fixed scale F={fs:.8f}   TV upper={bound:.8f}   material time F={ft:.8f}")
        print(f"  matched conditional 1-F={1-joint:.6g}   geometry filter probability={probability:.8f}")
    print("Two-frame amplitude conversion error < 5e-9 in both quadratures.")
    for n in range(1, 102, 2):
        sharpness(n)
    print("51 odd-band examples saturate the TV bound exactly for general phase laws.")
