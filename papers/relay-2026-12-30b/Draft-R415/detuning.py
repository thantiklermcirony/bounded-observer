"""R415 Detuning.md. Synthetic checks with Python 3.11 and NumPy."""
from math import comb, exp, fsum, pi, sin, sqrt

import numpy as np


def close(a, b, tol=3e-12):
    np.testing.assert_allclose(a, b, rtol=0., atol=tol)


def sinc(x):
    return sin(x)/x if x else 1.


def distribution(n):
    return {(b, c): comb(n, c)*comb(n-c, b)/3**n
            for c in range(n+1) for b in range(n-c+1)}


def finite(n, delta, T):
    # Compressed pure-product basis, one normalized ket per occupation.
    d = distribution(n)
    b, c = np.array(list(d)).T
    w = np.sqrt(list(d.values()))
    even = c % 2 == 0
    odd = ~even
    # Form the integer part of each gap before adding the detuning.
    def gaps(x):
        return x[even, None]-x[odd]

    g = gaps(b+2*c)+delta*gaps(c)
    block = w[even, None]*w[odd]*np.sinc(T*g/pi)
    return 2*np.linalg.svd(block, compute_uv=False).sum()


def invariant(n, p, q):
    # Reduced rational energy p/q. The keys are exact integers.
    bins = np.zeros((2, p*n+1))
    for (b, c), w in distribution(n).items():
        bins[c % 2, q*b+p*c] += w
    return 2*np.sqrt(bins[0]*bins[1]).sum()


def dense(n, delta, T):
    # Independent calculation in 3**n dimensions by quadrature over the wait.
    psi = np.array([1., 1., 1j])/sqrt(3)
    v, e = np.ones(1, complex), np.zeros(1)
    for _ in range(n):
        v = np.kron(v, psi)
        e = (e[:, None]+[0., 1., 2.+delta]).ravel()
    x, weights = np.polynomial.legendre.leggauss(128)
    states = v[:, None]*np.exp(-1j*T*e[:, None]*x)
    a = (states*weights) @ states.conj().T/2
    return np.abs(np.linalg.eigvalsh(a-a.conj())).sum()/2


def translation(n, delta, T, p, q):
    assert p >= q > 0 and q % 2
    d = distribution(n)
    f = fsum(sqrt(u*d.get((b-p, c+q), 0.)) for (b, c), u in d.items())
    lower = 1-1.5*p*p/(n+1)
    assert f >= lower-1e-12
    return f*abs(sinc(T*(2*q-p+delta*q)))


def alias(n, delta, T, q, h):
    assert q % 2 == 0 and h % 2
    eps = pi*(q*delta-h)
    return min(1., pi*abs(q)/(2*T)+sqrt(1-(1-8/9*sin(eps/2)**2)**n))


def arc(a):
    r = a % pi
    return min(r, pi-r)/a if a else 1.


def arc_upper(n, delta, T):
    return min(1., arc(abs(delta)*T)+4*pi*sqrt(2*n)*abs(delta)/9+2*pi/T)


def six(a):
    w = 2*sqrt(2)/9
    return 13*w*sinc(a)/6-w**3*(3*sinc(a)+sinc(3*a))/8


def matrices():
    count = 0
    for delta in (0., -.31, sqrt(2)/9, .5):
        for T in (.031, 1.25, pi, 2*pi):
            for n in range(1, 5):
                close(dense(n, delta, T), finite(n, delta, T))
                count += 1
    print(f"{count} explicit density matrices agreed with the parity-block formula.")
    for q in range(2, 10):
        p = 2*q+1
        target = 2*sqrt(comb(p, q))/3**p if q % 2 else 0.
        close(invariant(p-1, p, q), 0.)
        close(invariant(p, p, q), target)
        for n in (1, 2, p-1, p, p+1):
            close(finite(n, 1/q, pi*q), invariant(n, p, q))
            if q % 2 == 0:
                close(invariant(n, p, q), 0.)
    print("Rational onset and exact full-period waits passed for q=2 through 9.")


def bounds():
    count = 0
    for delta in (-sqrt(2)/10, .023, .25, 1/3, sqrt(2)-1):
        for T in (1., pi/.023, 6*pi, 55*pi, 1000*pi):
            for n in (1, 2, 5, 6, 10, 14):
                c = finite(n, delta, T)
                for q in (1, 3, 5):
                    p = round((2+delta)*q)
                    assert translation(n, delta, T, p, q) <= c+1e-12
                for q in (2, 4, 10, 44):
                    h = 2*round((q*delta-1)/2)+1
                    assert c <= alias(n, delta, T, q, h)+1e-12
                assert c <= arc_upper(n, delta, T)+1e-12
                if n >= 6:
                    assert abs(six(delta*T)) <= c+1e-12
                count += 1
    print(f"{count} finite cases passed for translations, aliases and arc bounds.")


def arithmetic():
    # q[j]*delta - h[j] = (-1)**j delta**(j+1).
    for A in (2, 4, 10, 100):
        delta = 2/(A+sqrt(A*A+4))
        h, q = 0, 1
        for j in range(14):
            assert q % 2 == (j+1) % 2 and h % 2 == j % 2
            if q < 100000:
                close(q*delta-h, (-1)**j*delta**(j+1), 1e-11)
            assert (A*q+h)*delta**(j+1) < 1
            h, q = q, A*q+h
    print("Alternating odd/even denominators checked for four quadratic detunings.")


def pair_meter():
    # Common wait, with the phase of the relative two-copy amplitude carried
    # by the (|02>+|20>)/sqrt(2) component against |11>.
    y = np.array([[0., -1j], [1j, 0.]])
    left = np.eye(9)[4]
    right = (np.eye(9)[2]+np.eye(9)[6])/sqrt(2)
    B = 1j*(np.outer(right, left)-np.outer(left, right))
    close(B.conj().T, B)
    close(B @ B @ B, B)
    close(np.kron(y, B).imag, 0.)
    delta, T = sqrt(2)/1000, 100*pi
    energies = (np.array([0., 1., 2.+delta])[:, None]+[0., 1., 2.+delta]).ravel()
    close(np.linalg.norm(B*(energies[:, None]-energies), 2), delta)
    x, weights = np.polynomial.legendre.leggauss(96)
    scores = []
    for u in x:
        # The overall base phase cancels at every individual delay.
        v = np.array([1., 1., 1j])*np.exp(-1j*T*u*np.array([0., 1., 2.+delta]))/sqrt(3)
        w = np.kron(v, v)
        probs = np.array([np.vdot(w, P @ w).real
                          for P in ((B@B-B)/2, np.eye(9)-B@B, (B@B+B)/2)])
        close(probs.sum(), 1.)
        law = np.convolve(probs, np.convolve(probs, probs))
        scores.append(np.sign(np.arange(-3, 4)) @ law)
    a = delta*T
    close(np.dot(weights, scores)/2, six(a))
    print("Six-copy signed majority. T=100*pi and delta=sqrt(2)/1000.")
    print(f"Pair bias {2*sqrt(2)/9*sinc(a):.9f}, majority bias {six(a):.9f}.")
    print(f"Majority success {(1+six(a))/2:.9f}, optimal success {(1+finite(6, delta, T))/2:.9f}.")
    print(f"200 independent trials. Hoeffding tail at margin 0.15 is {exp(-9):.9f}.")
    ladder(np.kron(y, B), delta, T)


def ladder(meter, delta, T):
    # Check a real joint signed observable on signal, two copies and five rungs.
    L = 4
    s = np.tile(np.add.outer([0, 1, 2], [0, 1, 2]).ravel(), 2)
    c = np.tile(np.add.outer([0, 0, 1], [0, 0, 1]).ravel(), 2)
    lift = np.zeros((len(s)*(L+1),)*2, complex)
    for energy in np.unique(s):
        idx = np.flatnonzero(s == energy)
        top = max(c[idx])
        for R in range(top, top+L):
            j = R-c[idx]
            assert min(j) >= 0 and max(j) <= L
            r = idx*(L+1)+j
            lift[np.ix_(r, r)] = meter[np.ix_(idx, idx)]
    H = np.add.outer(s+delta*c, delta*np.arange(L+1)).ravel()
    close(lift*(H[:, None]-H), 0.)
    close(lift.imag, 0.)
    close(lift, lift.conj().T)
    close(np.max(np.abs(np.linalg.eigvalsh(lift))), 1.)
    close(np.trace(lift.reshape(len(s), L+1, len(s), L+1), axis1=1, axis2=3), 0.)
    # Compare a ladder with fixed phase at readout to one launched with the copies.
    for t in (0., .6*T, T):
        phase = np.exp(-1j*t*(s+delta*c))
        for age in (0., t):
            r = np.exp(-1j*age*delta*np.arange(L+1))/sqrt(L+1)
            prep = np.kron(np.diag(phase), r[:, None])
            residual = np.exp(-1j*(t-age)*delta*c)
            close(prep.conj().T @ lift @ prep,
                  L/(L+1)*meter*np.outer(residual.conj(), residual))
    for k in range(1, 11):
        for S in range(4*k+1):
            assert S//2-max(0, S-2*k) <= k
    eta = 1-3/48
    print("Energy-conserving ladder lift checked explicitly with a pair and five rungs.")
    print(f"Six copies and 48 rungs. Fixed-phase success {(1+eta*six(delta*T))/2:.9f}, "
          f"shared-wait success {(1+eta*six(0.))/2:.9f}.")
    print(f"At delta*T=pi the predictions are {(1+eta*six(pi))/2:.9f} and "
          f"{(1+eta*six(0.))/2:.9f}, respectively.")


def table():
    # Fixed irrational, large but finite wait. n stays small for direct SVD.
    delta = sqrt(2)/10000
    print("delta=sqrt(2)/10000. Finite uniform wait T=a/delta.")
    print("  a/pi       C_2          C_6         C_16     arc limit")
    for ratio in (.125, .5, .75, 1., 1.25, 1.5, 2.):
        a = ratio*pi
        values = [finite(n, delta, a/delta) for n in [2, 6, 16]]
        print(f"{ratio:6.3f}   " + "  ".join(f"{x:.8f}" for x in [*values, arc(a)]))
    print("The last column refers to joint scaling, not a fixed-detuning limit.")
    print("Synthetic calculations only.")


if __name__ == "__main__":
    matrices()
    bounds()
    arithmetic()
    pair_meter()
    table()
