"""R279. A shared fixed-charge reference prepared before a gap is announced.

Credit for the exact mathematical optimizer and its Toeplitz certificate
goes to A. M. Childs and T. Lee, Optimal quantum adversary lower bounds
for ordered search, Theorem 1 and Sections 5.2-5.3, arXiv:0708.3396.
https://arxiv.org/pdf/0708.3396#page=7
Their nonnegative adversary value for symmetrized ordered search on n
items equals the reciprocal of the all-gap visibility checked here.

There are n=L+1 reference sectors |i,L-i>. Given a gap g, the two
equiprobable signal states are (|0,g> +/- |g,0>)/sqrt(2). Local charge
measurements split them into disjoint blocks. Local sign
measurements with a sector phase correction attain the block trace
distance. Thus visibility, twice success probability minus one, is
sum_i |rho[i,i+g]|. Positivity bounds this by c(sqrt(diag rho),g)
and one real pure state attains every such bound at once. No filtering
or extra coherence is used. This assumes known reference phases and
the ability to mix degenerate states within a fixed local charge.

V(n,k) is the maximum over nonnegative unit x of min_{g=1..k} c(x,g).
Duplicating each amplitude d times and dividing by sqrt(d) linearly
interpolates between adjacent overlaps. In the other direction group
each block of d entries into its Euclidean norm and use Cauchy-Schwarz
on gaps divisible by d. Thus V(d n,d k)=V(n,k). This does not include
the additional d-1 gaps of an all-gap test on d n sites.

The rational tests are exact. The independent second-order cone
optimizations and mixed-state and local measurement checks are numerical.
Importing profile and c only requires NumPy. Running the complete replay
also requires CVXPY with Clarabel.
"""

from fractions import Fraction as F
from math import comb

import numpy as np


def profile(n):
    """Unit amplitudes for n reference levels, including the two endpoints."""
    if n < 1:
        raise ValueError("Expected at least one level")
    i = np.arange(n)
    j = np.arange(1, (n - 1) // 2 + 1, dtype=float)
    b = np.r_[1., np.cumprod((2*j - 1)/(2*j))]
    x = b[np.minimum(i, n-1-i)]
    return x / np.linalg.norm(x)


def c(x, g):
    """Noncyclic real autocorrelation, including the squared norm at zero."""
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or g < 0:
        raise ValueError("Expected a vector and nonnegative gap")
    if g >= len(x):
        return 0.
    return float(x[:len(x)-g] @ x[g:])


def exact(n):
    """Check every overlap and both dual certificates over the rationals."""
    last, m = n - 1, (n - 1) // 2
    b = [F(comb(2*i, i), 4**i) for i in range(n)]
    a = [b[min(i, last-i)] for i in range(n)]
    norm2 = sum(v*v for v in a)
    d = b[:m+1]
    if last % 2 == 0:
        d[m] /= 2
    lam = [F(0)] * (m+1)
    for i in reversed(range(m+1)):
        lam[i] = d[i] - sum(lam[r]*b[r-i] for r in range(i+1, m+1))
        # Independent inverse series from sqrt(1-z).
        inverse = d[i] - sum(b[j]*d[i+j]/(2*j-1) for j in range(1, m-i+1))
        assert lam[i] == inverse and lam[i] >= d[i]*b[m-i] > 0
    ma = [F(0)] * n
    weights = [F(0)] * n
    for r, value in enumerate(lam):
        g = last - r
        weights[g] = 2*value/norm2
        for i in range(n-g):
            ma[i] += value*a[i+g]
            ma[i+g] += value*a[i]
    assert ma == a and sum(weights) == 1 and 2*sum(lam) == norm2
    x = profile(n)
    assert abs(c(x, 0) - 1) < 1e-13
    assert np.max(abs(x - np.array(a, float)/np.sqrt(float(norm2)))) < 1e-13
    for g in range(1, n):
        r = last-g
        assert sum(b[i]*b[r-i] for i in range(r+1)) == 1
        overlap = sum(a[i]*a[i+g] for i in range(n-g))
        assert overlap >= 1 and (overlap == 1) == (r <= m)
        assert weights[g]*(overlap-1) == 0
        assert abs(c(x, g) - float(overlap/norm2)) < 1e-13
    return np.array(a, float), np.array(lam, float), float(norm2)


def phase(z):
    return z / abs(z) if z != 0 else 1.


def rigidity(rows, a, lam, norm2):
    """The rows purify rho. The weighted deficit is a sum of squared distances."""
    rho = rows @ rows.conj().T
    n = len(a)
    last, m = n-1, (n-1)//2
    vectors = rows/a[:, None]
    loss, energy = 1., 0.
    for r, coefficient in enumerate(lam):
        g = last-r
        diag = np.diag(rho, k=g)
        loss -= 2*coefficient*sum(abs(diag))
        for i, z in enumerate(diag):
            j = i+g
            diff = vectors[i] - phase(z)*vectors[j]
            energy += coefficient*a[i]*a[j]*np.vdot(diff, diff).real
    assert abs(loss-energy) < 1e-12
    # Align phases on a spanning tree. Join the endpoints first.
    correction = np.ones(n, complex)
    correction[last] = phase(rho[0, last])
    for i in range(1, last):
        parent = last if i <= m else 0
        correction[i] = correction[parent]*phase(rho[parent, i])
    aligned = correction[:, None]*rows
    fidelity = np.linalg.norm(profile(n) @ aligned)**2
    assert 1-fidelity <= max(2/a[m], norm2)*energy + 2e-12
    return loss, fidelity


def local_test(rho, g):
    """Compute the local joint distribution explicitly, then the block optimum."""
    n = len(rho)
    one = np.eye(4)[:, [1, 2]]  # local alternatives |0,g> and |g,0>
    plus, minus = [np.kron(np.array([[1, s], [s, 1]])*.5, rho) for s in (1, -1)]
    distance = 0.
    success = np.zeros(2)
    total = np.zeros(2)
    for t in range(n+g):
        # Alice's total t determines Bob's total L+g-t.
        idx = ([t] if t < n else []) + ([n+t-g] if t >= g else [])
        blocks = [state[np.ix_(idx, idx)] for state in (plus, minus)]
        distance += .5*sum(abs(np.linalg.eigvalsh(blocks[0]-blocks[1])))
        if len(idx) == 1:
            mass = np.array([v[0, 0].real for v in blocks])
            total += mass
            success += .5*mass
            continue
        adjust = phase(rho[t, t-g]).conjugate()
        for u in (1, -1):
            for v in (1, -1):
                alice = np.array([1, u*adjust])/np.sqrt(2.)
                bob = np.array([1, v])/np.sqrt(2.)
                probe = one.T @ np.kron(alice, bob)
                probs = np.array([np.vdot(probe, block @ probe).real for block in blocks])
                assert min(probs) >= -1e-13
                total += probs
                guess = int(u*v < 0)
                success[guess] += probs[guess]
    target = sum(abs(np.diag(rho, k=g)))
    assert abs(distance-target) < 1e-12
    assert max(abs(total-1)) < 1e-12
    assert max(abs(2*success-1-target)) < 1e-12
    assert target <= c(np.sqrt(rho.diagonal().real), g) + 1e-12


def soc_bounds(cp, n, k):
    """Independent feasible amplitudes and normalized dual gap weights."""
    left, right = np.triu_indices(n, k=1)
    select = right-left <= k
    left, right = left[select], right[select]
    groups = ((right-left)[None, :] == np.arange(1, k+1)[:, None]).astype(float)
    p = cp.Variable(n, nonneg=True)
    r = cp.Variable(len(left))
    t = cp.Variable()
    cone = cp.SOC(p[left]+p[right], cp.vstack([p[left]-p[right], 2*r]), axis=0)
    minimum = groups @ r >= t
    problem = cp.Problem(cp.Maximize(t), [cp.sum(p) == 1, cone, minimum])
    optimum = problem.solve(solver="CLARABEL", tol_gap_abs=1e-9,
                            tol_gap_rel=1e-9, tol_feas=1e-9)
    assert problem.status == cp.OPTIMAL
    x = np.sqrt(np.maximum(p.value, 0.))
    x /= np.linalg.norm(x)
    lower = min(c(x, g) for g in range(1, k+1))
    w = np.maximum(minimum.dual_value, 0.)
    w /= w.sum()
    dual = np.zeros((n, n))
    dual[left, right] = .5*w[right-left-1]
    upper = np.linalg.eigvalsh(dual+dual.T)[-1]
    assert lower-3e-6 <= optimum <= upper+3e-6
    assert -1e-12 <= upper-lower <= 3e-6
    if k == n-1:
        assert lower-3e-6 <= c(profile(n), k) <= upper+3e-6
    if k == 1:
        assert lower-3e-6 <= np.cos(np.pi/(n+1)) <= upper+3e-6
    return lower, upper, x


def main():
    import cvxpy as cp

    rng = np.random.default_rng(279)
    sizes = [*range(2, 81), 101, 128]
    local_count = 0
    for n in sizes:
        a, lam, norm2 = exact(n)
        pure = (profile(n)*np.exp(2j*np.pi*rng.random(n)))[:, None]
        mixed = rng.normal(size=(n, 4)) + 1j*rng.normal(size=(n, 4))
        mixed /= np.linalg.norm(mixed)
        near = np.column_stack((np.sqrt(.999)*pure, np.sqrt(.001)*mixed))
        for columns in (pure, mixed, near):
            loss, fidelity = rigidity(columns, a, lam, norm2)
            if columns is pure:
                assert abs(loss) < 1e-12 and abs(fidelity-1) < 1e-12
            if n <= 10:
                rho = columns @ columns.conj().T
                for g in range(1, n):
                    local_test(rho, g)
                    local_count += 1
    print("Childs and Lee certificate, n=2..80, 101, 128")
    print("Exact profiles %d    mixed or pure checks %d    local sign tests %d" %
          (len(sizes), 3*len(sizes), local_count))
    count = 0
    for n in range(2, 11):
        for k in range(1, n):
            low, high, x = soc_bounds(cp, n, k)
            low2, high2, y = soc_bounds(cp, 2*n, 2*k)
            assert max(abs(low-low2), abs(high-high2)) <= 3e-6
            doubled = np.repeat(x, 2)/np.sqrt(2.)
            paired = np.linalg.norm(y.reshape(n, 2), axis=1)
            for g in range(1, k+1):
                assert abs(c(doubled, 2*g)-c(x, g)) < 1e-12
                assert abs(c(doubled, 2*g-1)-.5*(c(x, g-1)+c(x, g))) < 1e-12
                assert c(paired, g) >= c(y, 2*g)-1e-12
            count += 1
    print("Clarabel primal and eigenvalue checks %d    doubling checks %d    tolerance 3e-6" %
          (2*count, count))
    print("Worst visibility across every positive gap")
    print("   n        optimal          flat       gain")
    for n in (2, 3, 4, 8, 16, 64, 1001, 10001):
        # The last gap is tight for both profiles by the exact formula.
        best = c(profile(n), n-1)
        flat = c(np.ones(n)/np.sqrt(n), n-1)
        print("%5d    %.9f    %.9f    %8.3f" % (n, best, flat, best/flat))


if __name__ == "__main__":
    main()
