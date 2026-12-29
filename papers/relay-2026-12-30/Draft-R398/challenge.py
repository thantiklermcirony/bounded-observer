"""Daniel John Murray · Bounded Observer R398 · 30 December 2026.
Deterministic finite models for Challenge.md. Run with NumPy and Python 3.11.
"""
from math import comb, sin, cos, pi, sqrt
import numpy as np

I = np.eye(2)
J = np.eye(4)
X = I[::-1]
Z = np.diag([1., -1.])
Y = 1j*X@Z
tensor = np.kron
A, V = tensor(Z, I), tensor(I, Z)
H = -tensor(X, I)/2 + (tensor(X, Z)-tensor(I, X))/sqrt(2)
H0 = tensor(X, X)


def near(x, y):
    assert np.max(np.abs(x-y)) < 2.e-11


def propagator(h, t):
    e, b = np.linalg.eigh(h)
    return (b*np.exp(-1j*t*e))@b.conj().T


def later(h, t):
    u = propagator(h, t)
    return u.conj().T@A@u


def blank_and_write(state, h, t):
    x = later(h, t)
    p = np.trace(state@(J+A)).real/2
    q1 = np.trace(state@(J-x)).real/2
    q2 = np.trace((V@state@V)@(J+x)).real/2
    return p, (q1+q2)/2


def boundary():
    # Exact sharpness at H0, t = pi/4. Probe the entire disk boundary.
    d = -tensor(Y, X)
    near(later(H0, pi/4), -d)
    near(V@d@V, -d)
    for k in range(64):
        z = k*pi/32
        rho = (J+cos(z)*A+sin(z)*d)/4
        assert np.linalg.eigvalsh(rho)[0] > -2.e-11
        p, q = blank_and_write(rho, H0, pi/4)
        near(2*p-1, cos(z))
        near(2*q-1, sin(z))
        if k == 8:
            near((p+q)/2, (2+sqrt(2))/4)
            print("64 boundary cases, balanced score %.9f"%((p+q)/2))


def retention_loss(delta):
    c, s = cos(delta), sin(delta)
    return (1-c**3+s*s*sqrt(1+c*c))/2


def coupled():
    near(later(H, pi/2), -tensor(Z, Y))
    near(propagator(H, pi), -1j*tensor(X, I))
    rho = tensor((I+Z)/2, (I+Y)/2)
    p, q = blank_and_write(rho, H, pi/2)
    near(p, 1.)
    near(q, 1.)
    print("Coupled source, blank %.6f write %.6f"%(p, q))
    for t in np.linspace(-pi, pi, 97):
        _, q = blank_and_write(rho, H, t)
        near(q, (1+sin(t)**3)/2)
        for k in [0, 1]:
            a = (-1)**k
            sl = slice(2*k, 2*k+2)
            block = a*later(H, t)[sl, sl]
            c, s = cos(t), sin(t)
            near(block, c**3*I+sqrt(2)*c*s*s*Z-s**3*Y)
            fail = (I+a*later(H, pi+t)[sl, sl])/2
            worst = np.linalg.eigvalsh(fail)[-1]
            near(worst, retention_loss(t))
            assert worst <= (3+2*sqrt(2))*t*t/4+2.e-11
            near(later(H, pi*(k+1)), (-a)*A)
    for d in [0., .01, .1]:
        w = (1+cos(d)**3)/2
        loss = retention_loss(d)
        print("Timing +/- %.2f, write >= %.9f, retention loss <= %.9f, "
              "write and ten returns >= %.9f"%(d, w, loss, w*(1-loss)**10))


def tail(n, k, p):
    return sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(k, n+1))


def scores():
    for p, n in [((2+sqrt(2))/4, 44), ((2+sqrt(2))/4+.02, 52),
                 (.5, 10), (.52, 11)]:
        assert p**n < .001 <= p**(n-1)
        print("Ceiling %.9f, %d of %d, tail %.9f"%(p, n, n, p**n))
    p = (2+sqrt(2))/4+.02
    assert (7/8)**52 < .001
    k = next(i for i in range(101) if tail(100, i, p) < .001)
    print("Ceiling %.9f, at least %d of 100, tail %.9f"%(p,k,tail(100,k,p)))


if __name__ == "__main__":
    boundary()
    coupled()
    scores()
