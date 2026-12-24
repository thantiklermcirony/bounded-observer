"""Exact symbolic checks for the four fixed-charge pair completions. Run with Python + SymPy."""
from itertools import product

from sympy import I, Matrix, Rational as Q, conjugate, diag, eye, kronecker_product, symbols

if not __debug__:
    raise RuntimeError("Run without -O so the checks are active.")

x, y = symbols("x y", real=True)
swap = Matrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
Z = diag(1, -1)
signs = list(product((1, -1), repeat=2))


def eq(a, b):
    assert (a-b).expand() == 0, (a, b)


def matrix_eq(a, b):
    assert a.shape == b.shape
    for v, w in zip(a, b):
        eq(v, w)


def raw(t, a, b):
    # Unchecked, straight-line labels. Divide by 1+i*t for the physical gate.
    u = I*t
    return Matrix([[1+a*u, 0, 0, 0], [0, u, 1, 0],
                   [0, 1, u, 0], [0, 0, 0, 1+b*u]])


def squared(v):
    return v*conjugate(v)


def checked(t, a, b):
    # Adjacent position slots, with the lines exchanging positions.
    return swap*raw(t, a, b)


def tensor(*args):
    return kronecker_product(*args)


def check_pair(a, b):
    r = raw(x, a, b)
    matrix_eq(raw(0, a, b), swap)
    matrix_eq(raw(-x, a, b), r.H)
    matrix_eq(r.H*r, (1+x*x)*eye(4))
    baseline = raw(x, 1, 1)
    matrix_eq(baseline, I*x*eye(4)+swap)
    # Outer products of vectorized blocks establish equality of all
    # within-sector channels at fixed rapidity, including complex coherences.
    for block in [[0], [1, 2], [3]]:
        v = Matrix(list(r.extract(block, block)))
        w = Matrix(list(baseline.extract(block, block)))
        matrix_eq(v*v.H, w*w.H)
    # One collective generator and the equal-bit phase test.
    flip = Matrix([[0, 1], [1, 0]])
    generator = tensor(flip, eye(2)) + tensor(eye(2), flip)
    comm = (r*generator-generator*r).expand()
    assert (comm == 0*eye(4)) == (a == b == 1)
    # Exact generators in the spatial slots. The Hermitian projector h
    # generates the checked unitary by a pulse of area 2 arctan(t).
    h = (eye(4)-swap+diag(1-a, 0, 0, 1-b))/2
    matrix_eq(h, h.H)
    matrix_eq(h*h, h)
    matrix_eq(checked(x, a, b), (1+I*x)*eye(4)-2*I*x*h)
    if (a, b) == (1, -1):
        Y = Matrix([[0, -I], [I, 0]])
        matrix_eq(4*h, 2*eye(4)-tensor(flip, flip)-tensor(Y, Y)
                  -tensor(Z, eye(2))-tensor(eye(2), Z))
    # Local identity used for the arbitrary-length basis ambiguity.
    for d in (tensor(eye(2), Z), tensor(Z, eye(2))):
        matrix_eq(checked(x, -a, -b), d*checked(x, a, b).conjugate()*d)


def three(a, b):
    r12 = tensor(raw(x, a, b), eye(2))
    r23 = tensor(eye(2), raw(y, a, b))
    p23 = tensor(eye(2), swap)
    r13 = p23*tensor(raw(x+y, a, b), eye(2))*p23
    scattering = (r12*r13*r23).expand()
    matrix_eq(scattering, r23*r13*r12)
    denom = (1+x*x)*(1+y*y)*(1+(x+y)**2)
    total = 0
    for bit, s in enumerate((a, b)):
        v = tensor(eye(2)[:, bit], Matrix([0, 1, -1, 0]))
        amp = (v.H*scattering*v)[0]
        eq(amp, (1-I*y)*(1-I*(2*x+y)+2*s*x*(x+y)))
        eq(squared(amp), (1+y*y)*((2*x*(x+y)+s)**2+(2*x+y)**2))
        # Same input as the fair-order test. By the full matrix identity
        # above, these equal-spacing predictions hold for either order.
        v12 = tensor(Matrix([0, 1, -1, 0]), eye(2)[:, bit])
        v13 = p23*v12
        out = scattering.subs(y, x)*v12
        null_amp = (v13.H*out)[0]
        eq(null_amp, -(x*x+1)*(1+2*s*I*x))
        eq(squared(null_amp), denom.subs(y, x))
        eq((v12.H*out)[0], amp.subs(y, x))
        total += squared(amp)
    p = (total.subs({x: 1, y: 1})/(8*denom.subs({x: 1, y: 1}))).expand()
    assert p == Q(13+2*(a+b), 20)
    return scattering, p


def four(a, b):
    # 0101 input and output in position slots. The line order fully reverses.
    t = [3*x, 2*x, x, 0]
    v = eye(16)[:, 5]
    norm = 1
    for j in [0, 1, 2, 0, 1, 0]:
        u = t[j]-t[j+1]
        v = tensor(eye(2**j), checked(u, a, b), eye(2**(2-j)))*v
        norm *= 1+u**2
        t[j], t[j+1] = t[j+1], t[j]
    assert t == [0, x, 2*x, 3*x]
    eq((v.H*v)[0], norm)
    z = x*x
    numerator = (256*z**3+96*z**2-15*z+1) if a == b else (8*z-1)**2*(1+z)
    denominator = (z+1)**2*(4*z+1)**2*(9*z+1)
    eq(squared(v[5])*denominator, numerator*norm)
    if a != b:
        eq(v[5], (1+z)*(1-8*z))
    p = (numerator/denominator).subs(x, Q(1, 8)**Q(1, 2))
    assert p == (Q(256, 1377) if a == b else 0)
    return p


def main():
    baseline = three(1, 1)[0]
    print("Signs | three-line singlet return at x=y=1 | four-line 0101 at x^2=1/8")
    for a, b in signs:
        check_pair(a, b)
        scattering, p3 = three(a, b)
        for u, v in zip(scattering, baseline):
            eq(squared(u), squared(v))
        p4 = four(a, b)
        print(f"{a:+d},{b:+d} | {str(p3): >5} | {p4}")
    print("PASS  four unitary branches, common fixed-charge pair channels, collective-X test")
    print("PASS  projector pulse generators and the mixed-sign XX realization")
    print("PASS  full 8x8 Yang-Baxter equations, basis probabilities and singlet readout")
    print("PASS  all branches give 1/4 on 12 to 13 at equal gaps, 12 to 12 separates")
    print("PASS  local alternating-Z conjugacy and exact six-crossing return polynomials")
    # Each checked unitary has a fixed eigenbasis and phases 1 or (1-i*t)/(1+i*t).
    # The derivative bound 2 gives a telescope of 6*2*0.01 in amplitude.
    err = 6*2*Q(1, 100)
    assert Q(43, 100)**2 < Q(256, 1377)
    assert (Q(43, 100)-err)**2 == Q(961, 10000)
    assert err**2 == Q(144, 10000)
    print("With |delta t| <= 0.01 per crossing, same signs > 0.0961, mixed <= 0.0144.")
    print("Exact model predictions only. No measured data.")


if __name__ == "__main__":
    main()
