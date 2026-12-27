"""Independent finite checks of the d+1 derivative bound, A = H + iB.

Each experiment starts at I/d and reports Y/tr(Y), Y = exp(tA) exp(tA)*.
Exact calculations use integer realifications of Gaussian integer matrices.
The final numerical comparison evaluates the flows separately at finite times.
"""

from collections import Counter
from math import comb
from random import Random

import numpy as np


def realify(a):
    """Complex multiplication becomes real multiplication, adjoint transpose."""
    x, y = a.real, a.imag
    block = np.block([[x, -y], [y, x]])
    assert np.max(abs(block)) < 2**40 and np.all(block == np.rint(block))
    return block.astype(np.int64).astype(object)


def jets(a, last):
    """Return d**(n+1) rho^(n)(0) via the product rule for Y = tr(Y) rho."""
    d = len(a)
    u = realify(a)
    y = np.eye(2*d, dtype=object)
    result = [y]
    traces = [d]
    for n in range(1, last+1):
        y = u @ y + y @ u.T
        assert isinstance(y.trace(), int) and y.trace() % 2 == 0
        traces.append(y.trace() // 2)
        z = d**n * y
        for k in range(1, n+1):
            z -= (comb(n, k) * d**(k-1) * traces[k]) * result[n-k]
        assert z.trace() == 0 and np.array_equal(z, z.T)
        result.append(z)
    return result


def full_oracle(a, b):
    """Compare raw derivatives through d², independently of the sharp cutoff.

    Equal real traces fix the scale by det Y = exp(2 t Re tr A). If all
    powers L_A**n I and L_B**n I agree through n=d², the two maps agree
    on the entire cyclic space of I, by Cayley-Hamilton on Hermitian matrices.
    Here L_A(X) = AX + XA*. None therefore certifies equality for all t.
    """
    assert a.trace().real == b.trace().real
    d = len(a)
    p, q = realify(a), realify(b)
    x = y = np.eye(2*d, dtype=object)
    for n in range(1, d*d+1):
        x, y = p @ x + x @ p.T, q @ y + y @ q.T
        if not np.array_equal(x, y):
            return n
    return None


def first_obstruction(h, b, delta):
    """First j with [delta, ad_B**j H] nonzero, over j=0,...,d-1."""
    x, y, z = map(realify, (h, b, delta))
    for j in range(len(h)):
        if not np.array_equal(z @ x, x @ z):
            return j
        x = y @ x - x @ y
    return None


def compare(h, b, delta):
    """Test by three routes and include a scalar shift in the normalized run."""
    d = len(h)
    for x in (h, b, delta):
        assert np.array_equal(x, x.conj().T)
    a = h + 1j*b
    other = a + 1j*delta
    base = jets(a, d+1)
    rival = jets(other + (-2+3j)*np.eye(d), d+1)
    first = next((k for k in range(d+2)
                  if not np.array_equal(base[k], rival[k])), None)
    j = first_obstruction(h, b, delta)
    assert first == full_oracle(a, other)
    assert first == (None if j is None else j+2)
    return first, rival[-1] - base[-1]


def site(d, k):
    a = np.zeros((d, d), dtype=int)
    a[k, k] = 1
    return a


def path(d):
    edge = np.diag(np.ones(d-1, dtype=int), 1)
    return site(d, 0), edge + edge.T, site(d, d-1)


def sharp():
    # A change of phase rate at the far end first appears at order d+1.
    # The projector onto (|1> + i**d |d>)/sqrt(2) sees exactly 2/d there.
    for d in range(2, 17):
        first, change = compare(*path(d))
        assert first == d+1
        w = np.zeros((d, d), complex)
        w[-1, 0] = 1j**d
        w[0, -1] = w[-1, 0].conjugate()
        assert np.array_equal(change, 2*d**(d+1) * realify(w))
    print("Exact paths d=2..16, first distinct derivative d+1, projector change 2/d")


def hidden():
    # H and B do not commute, nor do B and delta. Nevertheless the second
    # tensor factor evolves unitarily and cancels in Y for both generators.
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    eye = np.eye(2)
    h = np.kron(z, eye)
    b = np.kron(2*x, eye) + np.kron(eye, z)
    delta = np.kron(eye, y)
    assert np.any(h @ b != b @ h) and np.any(delta @ b != b @ delta)
    assert compare(h, b, delta)[0] is None
    print("Exact hidden pair d=4, [H,B] and [B,delta] nonzero, identical trajectory")
    return h, b, delta


def random_checks():
    rng = Random(275)
    outcomes = Counter()
    nonzero = [-2, -1, 1, 2]
    for d in range(2, 7):
        def array():
            return np.array([[complex(rng.randint(-2, 2), rng.randint(-2, 2))
                              for _ in range(d)] for _ in range(d)])

        def hermitian():
            a = array()
            return a + a.conj().T

        for _ in range(8):
            h, b = hermitian(), hermitian()
            cases = [(h, b, hermitian()), (h, b, h)]
            # Delayed changes of varying depths with random complex hoppings.
            e = np.diag([complex(rng.choice(nonzero), rng.randint(-2, 2))
                         for _ in range(d-1)], 1)
            k = rng.randrange(1, d)
            chain = e + e.conj().T + np.diag(hermitian().diagonal())
            cases.append((site(d, 0), chain, site(d, k)))
            # A hidden block, then basis mixing to hide visible sparsity.
            u, v = hermitian(), hermitian()
            for a in (u, v):
                a[:-1, -1] = a[-1, :-1] = 0
            cases.append((u, v, site(d, d-1)))
            # Unnormalized Householder, an integer multiple of a unitary.
            w = array()[:, :1]
            assert np.any(w)
            q = 2*w @ w.conj().T - (w.conj().T @ w)[0, 0]*np.eye(d)
            for i, triple in enumerate(cases):
                first, _ = compare(*(q @ a @ q.conj().T for a in triple))
                if i == 2:
                    assert first == k+2
                if i == 3:
                    assert first is None
                outcomes[first] += 1
    print("Exact random cases", sum(outcomes.values()), "equal for all t", outcomes[None])
    print("First differences by order", sorted((k, v) for k, v in outcomes.items() if k))


def density(a, t):
    """Independent floating-point exponential by scaling and squaring."""
    g = t*a
    steps = 0
    while np.linalg.norm(g, np.inf) > .5:
        g = g/2
        steps += 1
    eye = np.eye(len(a))
    k = eye
    for j in range(28, 0, -1):
        k = eye + (g @ k)/j
    for _ in range(steps):
        k = k @ k
    y = k @ k.conj().T
    return y/y.trace().real


def finite_time(dark):
    h, b, delta = path(4)
    a = h + 1j*b
    v = np.array([1., 0., 0., 1.])/np.sqrt(2)
    for t in (.1, .5, 1.):
        p, q = (float((v @ density(g, t) @ v).real) for g in (a, a+1j*delta))
        assert q > p
        print(f"Path d=4 t={t:.1f} projector {p:.10f} vs {q:.10f}")
    h, b, delta = dark
    a = h + 1j*b
    for t in (-1., .125, .5, 1., 2.):
        x = density(a, t)
        assert np.max(abs(x - np.eye(4)/4)) > .01
        assert np.max(abs(x - density(a+1j*delta, t))) < 1e-12
    print("Hidden pair, five nonstationary samples agree within 1e-12")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    sharp()
    pair = hidden()
    random_checks()
    finite_time(pair)
