"""R403. Synthetic checks for Ticks.md. Requires NumPy, no sibling imports."""
import itertools
import math

import numpy as np


T = math.pi / 2
I = np.eye(4)
A = (np.roll(I, 1, axis=0) + np.roll(I, -1, axis=0)) / 2
ORDER = [0, 1, 3, 2]
RNG = np.random.default_rng(4032026)


def near(a, b, tol=4e-11):
    np.testing.assert_allclose(a, b, rtol=0, atol=tol)


def tv(a, b):
    return np.sum(np.abs(a - b), axis=-1) / 2


def target(t):
    return I * math.cos(t)**2 + A * math.sin(t)**2


def quantum_generator(m=2):
    """One station in the left group, the rest in the right group."""
    x = np.array([[0., 1.], [1., 0.]])
    z = np.diag([1., -1.])
    xr = np.ones((1, 1))
    for _ in range(m - 1):
        xr = np.kron(xr, x)
    h = (np.kron(x, np.eye(len(xr))) + np.kron(z, xr)) / math.sqrt(2)
    near(h @ h, np.eye(2**m))
    values, basis = np.linalg.eigh(h)

    def probabilities(t):
        u = (basis * np.exp(-1j * t * values)) @ basis.conj().T
        return (np.abs(u)**2).T
    return probabilities


def check_squares():
    for m in range(2, 7):
        prob = quantum_generator(m)
        words = 2**m
        left = 2**(m - 1)
        right = left - 1
        squares = set()
        for x in range(words):
            square = (x, x ^ left, x ^ left ^ right, x ^ right)
            squares.add(tuple(sorted(square)))
        assert len(squares) == 2**(m - 2)
        for t in (0., .19, .61, T / 2, T, 2*T, math.sqrt(2)):
            observed = prob(t)
            expected = np.zeros_like(observed)
            for x in range(words):
                expected[x, x] = math.cos(t)**2
                expected[x, x ^ left] = math.sin(t)**2 / 2
                expected[x, x ^ right] = math.sin(t)**2 / 2
            near(observed, expected)


def check_rational_step():
    # The update U=(I-2iW)/3 is specified using integer matrices.
    # Compute real and imaginary parts of (3U)^n by exact matrix multiplication.
    x = np.array([[0, 1], [1, 0]], dtype=object)
    z = np.diag([1, -1]).astype(object)
    w = np.kron(x, np.eye(2, dtype=object)) + np.kron(z, x)
    real = identity = np.eye(4, dtype=object)
    imag = np.zeros_like(identity)
    a, b = 1, 0
    for n in range(101):
        assert np.array_equal(real, a*identity)
        assert np.array_equal(imag, -b*w)
        assert a*a+2*b*b == 9**n
        masses = (real**2+imag**2)[np.ix_(ORDER, ORDER)]
        near(np.asarray(masses / (9**n), dtype=float), target(n*math.acos(1/3)))
        real, imag = real + 2*imag@w, imag - 2*real@w
        a, b = a-4*b, b+2*a
    print("Rational quantum step: exact integer matrix recurrence through gap 100.")


def machine(p, q, shared=False):
    """Four cyclic classes. The rows of launch also specify the reset law."""
    advance = np.kron(I, np.roll(np.eye(q), 1, axis=1))
    launch = np.zeros((4, 4*q))
    decoder = np.zeros((4*q, 4))
    delta = math.pi * p / q
    if not shared:
        for x in range(4):
            launch[x, x*q] = 1.
            for r in range(q):
                decoder[x*q+r] = target(r*delta)[x]
    else:
        # One recurrent class per edge. A read reselects one of two edges.
        assert q % 2 == 0 and p % 2 == 1
        for x in range(4):
            y = (x+1) % 4
            launch[x, x*q] = .5
            launch[y, x*q+q//2] = .5
            for r in range(q):
                decoder[x*q+r, x] = math.cos(r*delta)**2
                decoder[x*q+r, y] = math.sin(r*delta)**2
    for a in (launch, advance, decoder):
        assert np.min(a) >= 0
        near(a.sum(axis=1), np.ones(len(a)))
    return launch, advance, decoder


def check_ticks():
    prob = quantum_generator()
    trials, pairs, shared = 0, 0, 0
    for q in range(1, 13):
        for p in range(1, q+1):
            if math.gcd(p, q) != 1:
                continue
            delta = math.pi * p / q
            trials += 1
            for edge in ([False, True] if q % 2 == 0 else [False]):
                shared += int(edge)
                x, P, B = machine(p, q, edge)
                values = []
                for n in range(4*q+1):
                    g = target(n*delta)
                    near(x @ B, g)
                    near(prob(n*delta)[np.ix_(ORDER, ORDER)], g)
                    if n < q:
                        values.append(x @ B)
                    x = x @ P
                    pairs += 1
                if q > 1:
                    harmonic = np.exp(-2j*np.arange(q)*delta)
                    coeff = np.tensordot(harmonic, np.array(values), axes=1) / q
                    near(coeff, (I-A) * (.5 if q == 2 else .25))
                    assert np.count_nonzero(np.abs(coeff[A > 0]) > .1) == 8
                    # Full periods of the block Hankel table have bounded real rank.
                    H = np.block([[values[(r+s) % q] for s in range(q)]
                                  for r in range(q)])
                    assert np.linalg.matrix_rank(H, tol=1e-9) == (6 if q == 2 else 9)
    print(f"Reduced step ratios {trials}. Additional edge-based counters {shared}.")
    print(f"Quantum, target and hidden conditional tables agreed in {pairs} checks.")
    print("Neighbor harmonics passed. Real block ranks 6 at q=2, 9 at q=3..12.")


def check_adaptive():
    # Enumerate all report words, including impossible branches.
    q, p = 6, 5
    counts = 0
    prob = quantum_generator()
    observed = [prob(n*math.pi*p/q)[np.ix_(ORDER, ORDER)] for n in range(11)]
    for edge in (False, True):
        launch, P, B = machine(p, q, edge)
        powers = [np.linalg.matrix_power(P, n) for n in range(11)]
        start = np.array([.1, .2, .3, .4])
        total = 0.
        for word in itertools.product(range(4), repeat=5):
            mass = start[word[0]] * launch[word[0]]
            expected = start[word[0]]
            for i in range(1, len(word)):
                n = sum((j+1)*(v+2) for j, v in enumerate(word[:i])) % 11
                x, y = word[i-1:i+1]
                mass = ((mass @ powers[n]) @ B[:, y]) * launch[y]
                expected *= observed[n][x, y]
            near(mass.sum(), expected)
            total += expected
            counts += 1
        near(total, 1.)
    print(f"Adaptive five-read probabilities passed for {counts} words across two machines.")


def check_geometry():
    # Check (5) in the proof, including noisy mixtures and both assignments.
    expected = np.block([[I, A], [A, I]])
    directions = np.array([(a, b) for a in (-1, 1) for b in np.linspace(-1, 1, 41)])
    directions = np.vstack((directions, directions[:, ::-1]))
    for edge in (False, True):
        launch, P, B = machine(1, 2, edge)
        for noise in (0., .01, .025, .05):
            noisy = (1-noise)*B + noise * RNG.dirichlet(np.ones(4), size=8)
            decoder = np.hstack((noisy, P @ noisy))
            rows = np.vstack((launch, launch @ P))
            table = rows @ decoder
            err = max(tv(table[:, :4], expected[:, :4]).max(),
                      tv(table[:, 4:], expected[:, 4:]).max())
            assignment = []
            for e in (0, 1):
                a, b = e, 4+(1-e)
                xy = np.column_stack((decoder[:, a]-decoder[:, a+2],
                                      decoder[:, b]-decoder[:, b+2]))
                d = 2-decoder[:, [a, a+2, b, b+2]].sum(axis=1)
                assignment.append(d < 1)
                allowed = [a, a+2, b, b+2]
                lhs = xy @ directions.T - d[:, None]
                assert np.min((rows[allowed] @ lhs).max(axis=0)) >= 1-4*err-1e-10
                assert np.max(lhs[d >= 1]) <= 1e-10
                support = (xy[d < 1] @ directions.T).max(axis=0)
                assert np.min(support) >= 1-4*err-1e-10
            assert not np.any(assignment[0] & assignment[1])
            assert [int(a.sum()) for a in assignment] == [4, 4]
    # Barycentric difference determinants used by the area estimate.
    v = np.array([a-b for a in np.eye(3) for b in np.eye(3) if not np.array_equal(a,b)])
    near(max(abs(np.linalg.det(np.stack((a[:2], b[:2])))) for a in v for b in v), 1.)
    # Exhaustive rectangle-cover check of the exact support pattern for q=2.
    # The two components are each a 4 by 4 matrix with one missing permutation.
    for group in ([0, 2, 5, 7], [1, 3, 4, 6]):
        block = expected[np.ix_(group, group)] > 0
        near(block.sum(axis=1), np.full(4, 3))
        near(block.sum(axis=0), np.full(4, 3))
        rects = []
        for r in range(1, 16):
            row = np.array([bool(r & (1 << j)) for j in range(4)])
            col = np.all(block[row], axis=0)
            if col.any():
                rects.append(row[:, None] & col[None, :])
        for k in (3, 4):
            can_cover = any(np.array_equal(np.logical_or.reduce(subset), block)
                            for subset in itertools.combinations(rects, k))
            assert can_cover == (k == 4)
    threshold = (1 - 1/math.sqrt(2)) / 4
    miss = 12*14*math.exp(-2*3200*.04**2)
    false = math.exp(-2*3200*(threshold-.04)**2)
    assert miss < .0061 and false < .00086
    print("q=2, two support blocks each need four rectangles. Noisy projections passed.")
    print(f"Seven-state TV floor {threshold:.8f}. Design error bounds {miss:.8f}, {false:.8f}.")


def poisson(mean):
    # The tests use means no larger than 128. Discarded tails are negligible.
    assert 0 <= mean <= 128
    a = np.empty(600)
    a[0] = math.exp(-mean)
    for j in range(1, len(a)):
        a[j] = a[j-1] * mean / j
    near(a.sum(), 1.)
    return a


def check_cap(mu):
    g, h = poisson(mu), poisson(2*mu)
    a = np.zeros_like(g)
    a[0] = 1
    if g[0]+h[0] >= 1:
        j = 0
        lower = g[0]
    else:
        remaining = 1-g[0]-h[0]
        upper_tails = np.cumsum((g+h)[::-1])[::-1]
        j = int(np.flatnonzero(upper_tails >= remaining)[-1])
        a[j] = (remaining-upper_tails[j+1])/(g[j]+h[j])
        a[j+1:] = 1
        assert 0 <= a[j] <= 1
        near(g @ a, 1 - h @ a)
        # Independent lower bound from the optimal convex combination of errors.
        weight = h[j]/(g[j]+h[j])
        lower = weight*g[0] + (1-weight)*(1-h[0])
        lower += np.minimum(0., weight*g[1:]-(1-weight)*h[1:]).sum()
    discrepancy = max(g @ a, 1 - h @ a)
    near(discrepancy, lower)
    near_bound = (1-tv(g, h))/2
    assert discrepancy + 1e-12 >= max(near_bound, g[0])
    # Implement the actual finite capped counter and the four-word decoder.
    size = j+2
    r = np.zeros((size, size))
    r[np.arange(size), np.minimum(np.arange(size)+1, size-1)] = 1.
    decoder = np.array([t*I+(1-t)*A for t in a[:size]])
    state = np.eye(size)[0]
    laws = np.zeros((2, size))
    for k in range(len(g)):
        laws[0] += g[k]*state
        laws[1] += h[k]*state
        state = state @ r
    actual = np.tensordot(laws, decoder, axes=1)
    near(np.max(tv(actual, np.stack((A, I)))), discrepancy)
    print(f"{mu:6.2f}  {near_bound:11.8f}  {discrepancy:11.8f}  {j:3d}")


def check_rings():
    for length in (3, 4, 5, 9, 16, 30):
        rate = 2/math.sin(2*math.pi/length)
        answers = np.cos(math.pi*np.arange(600)/length)**2
        for t in (0., .041, T/2, T, 2*T, 3*T, 2*math.pi, 10.):
            f = poisson(rate*t) @ answers
            predicted = (1+math.exp(-2*t*math.tan(math.pi/length))*math.cos(2*t))/2
            near(f, predicted)
            assert abs(f-math.cos(t)**2) <= .5+1e-12
    print("Six continuous-time cyclic counters matched the damped prediction.")


if __name__ == "__main__":
    check_squares()
    print("Two-group quantum squares passed for 2 through 6 observed qubits.")
    check_rational_step()
    check_ticks()
    check_adaptive()
    check_geometry()
    print("Poisson cap comparison with immediate repeatability")
    print("rate*T     TV bound      optimum    j")
    for z in (.1, .5, 1., 2., 4., 8., 16., 32., 64.):
        check_cap(z)
    check_rings()
    print("All checks are synthetic. No observed apparatus data.")
