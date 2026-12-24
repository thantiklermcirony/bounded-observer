"""R100. Finite energy-conserving phase readout. Python 3.10+ and NumPy.
Run without -O. Every test uses synthetic states and dimensionless energy.
"""
from math import asin, comb, cos, pi, sin, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

rng = np.random.default_rng(195104)
tol = 2e-10
plus = np.array([1., 1.]) / sqrt(2)
ref = np.outer(plus, plus)


def dagger(a):
    return a.conj().T


def normal(shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def random_state(k, rank):
    x = normal((k, rank))
    r = x @ dagger(x)
    return r / np.trace(r)


def distribution(n, p=.5):
    return np.array([comb(n, z) * p ** (n-z) * (1-p) ** z for z in range(n+1)])


def sector_isometry(n, k, iy=3):
    """S symmetric charge 0..n, C ladder. C' and discarded R have same widths.
    Y is degenerate, accessible by a neutral readout.
    """
    qin = np.add.outer(np.arange(n+1), np.arange(k)).ravel()
    qout = np.repeat(np.add.outer(np.arange(k), np.arange(n+1)).ravel(), iy)
    v = np.zeros((len(qout), len(qin)), complex)
    for q in range(n+k):
        a, b = np.where(qout == q)[0], np.where(qin == q)[0]
        v[np.ix_(a, b)] = np.linalg.qr(normal((len(a), len(b))))[0]
    assert np.linalg.norm(dagger(v) @ v - np.eye(len(qin))) < tol
    assert np.max(abs(v * (qout[:, None] - qin[None, :]))) < tol
    return v.reshape(k, n+1, iy, n+1, k)


def test_instrument(v, r, p=.5):
    """Return sign bias, decoupling error, recovery measure, unnormalised states.
    v[c,r,y,w,j] output reference, residual, label, input charge, input reference.
    """
    k, nw = v.shape[:2]
    states = []
    for s in (1, -1):
        psi = np.sqrt(distribution(nw-1, p)) * s ** np.arange(nw)
        a = np.einsum('crywj,w->ycrj', v, psi)
        states.append(np.einsum('ycrj,jk,ydrk->ycd', a, r, a.conj()))
    states = np.asarray(states)
    prob = np.trace(states, axis1=-2, axis2=-1).real
    assert np.max(abs(prob.sum(axis=1)-1)) < tol and prob.min() >= -tol
    d = abs(prob[0] - prob[1]).sum() / 2
    err = abs(np.linalg.eigvalsh(states - prob[..., None, None] * r)).sum() / 4
    m = abs(states.mean(axis=0)[:, 0, 1]).sum()
    # A decoder can read the returned charge too, destroying its coherence.
    diag = np.diagonal(states.real, axis1=-2, axis2=-1)
    dc = abs(diag[0] - diag[1]).sum() / 2
    assert d <= dc + tol
    return d, err, m, states, dc


def frontier(a):
    """No additional energy. Label is transformed to the neutral +/- basis."""
    v = np.zeros((2, 2, 2, 2, 2))
    v[0, 0, 0, 0, 0] = v[1, 1, 1, 1, 1] = 1
    v[1, 0, 0, 0, 1] = v[0, 1, 1, 1, 0] = cos(a)
    v[0, 1, 0, 0, 1] = v[1, 0, 1, 1, 0] = sin(a)
    h = np.array([[1, 1], [1, -1]]) / sqrt(2)
    v = np.einsum("yl,crlij->cryij", h, v)
    flat = v.reshape(8, 4)
    assert np.linalg.norm(dagger(flat) @ flat - np.eye(4)) < tol
    q = np.array([0, 1, 1, 2])
    assert np.max(abs(flat * (np.repeat(q, 2)[:, None]-q[None, :]))) < tol
    return v


def f(x):
    return cos(asin(min(1, x))/2)


def one_step():
    print("One fresh sign, two charge levels. Sharp circuit, error D includes label.")
    print("success       bias          D")
    for i in range(101):
        a = pi*i/400
        d, err, m, _, _ = test_instrument(frontier(a), ref)
        assert abs(d-.5*sin(2*a)) < tol and abs(m-.5*cos(a)) < tol
        assert abs(err - .5*(1-f(2*d))) < tol
        if i % 25 == 0:
            print(f"{(1+d)/2:.9f}   {d:.9f}   {err:.9f}")
    for i in range(1000):
        r = random_state(2, 1+i%2)
        p = .5 if i % 4 < 2 else rng.uniform(.05, .95)
        d, err, m, _, dc = test_instrument(sector_isometry(1, 2), r, p)
        t = abs(r[0, 1])
        q = 1-p
        assert dc <= 2*sqrt(p*q)*t + tol
        x = min(1, dc/(2*sqrt(p*q)*t))
        assert m <= t*sqrt(p*p+q*q+2*p*q*sqrt(1-x*x)) + tol
        assert err >= t - m - tol
        if p == .5:
            assert err >= .5*(1-f(2*d))-tol
    print("PASS 101 saturating settings and 1000 random covariant instruments")


def sequence():
    print("\nFresh independent signs read sequentially, retaining only C and labels")
    print("n       best worst success    final m")
    z = [0., 1.]
    for n in range(2, 10001):
        x = z[-1]**2
        z.append(sqrt(x + 1/4 + .25/(4*x-1)))
    for n in [1, 2, 4, 16, 100, 1000, 10000]:
        target = .5/z[n]
        m = .5
        for j in range(n, 0, -1):
            assert abs(m - target*z[j]) < tol
            a = asin(1/z[j])/2
            assert abs(m*sin(2*a)-target) < tol
            if n <= 1000:
                r = np.array([[.5, m], [m, .5]])
                d, _, new, states, _ = test_instrument(frontier(a), r)
                assert abs(d-target) < tol
                assert abs(new-m*cos(a)) < tol
                ideal = np.array([[.5, new], [new, .5]])
                assert np.max(abs(states.mean(axis=0)-.5*ideal)) < tol
            m *= cos(a)
        assert n*target**2 <= 1-4*m*m+tol
        print(f"{n:<7d} {(1+target)/2:.9f}             {m:.9f}")
    print("PASS reserve inversion and averaged conditional updates through n=1000")


def repeat_instrument(n):
    """Luders readout on the symmetric n-copy subspace, C a qubit.
    Total charge z has two basis vectors except at the endpoints.
    """
    v = np.zeros((2, n+1, 2, n+1, 2))
    for l, y in enumerate((1, -1)):
        v[0, 0, l, 0, 0] = v[1, n, l, n, 1] = 1/sqrt(2)
        for z in range(1, n+1):
            v[0, z, l, z, 0] = v[1, z-1, l, z-1, 1] = .5
            v[0, z, l, z-1, 1] = v[1, z-1, l, z, 0] = y/2
    flat = v.reshape(4*(n+1), 2*(n+1))
    assert np.linalg.norm(dagger(flat) @ flat - np.eye(2*(n+1))) < tol
    qi = np.add.outer(np.arange(n+1), np.arange(2)).ravel()
    qo = np.repeat(np.add.outer(np.arange(2), np.arange(n+1)).ravel(), 2)
    assert np.max(abs(flat * (qo[:, None]-qi[None, :]))) < tol
    return v


def full_success_profile(n):
    """Candidate x with matching dual witness l. Validations apply to tested n."""
    N = n+1
    b = distribution(n)
    r = (b+np.sqrt(np.r_[0, b[:-1]]*np.r_[b[1:], 0])) / 4
    l = np.ones(N+1)
    for j in range(N):
        l[j+1] = r[j]**2/l[j]
    # Set equal even and odd sums, preserving l[j] l[j+1] = r[j]^2.
    a = sqrt(l[1::2].sum()/l[::2].sum())
    l[::2] *= a
    l[1::2] /= a
    x = np.ones(N+1)
    for j in range(N//2):
        x[j+1] = 1-x[j]*l[j]/l[j+1]
    x[-1:N//2:-1] = 1-x[:(N+1)//2]
    assert x.min() >= 0 and x.max() <= 1 and l.min() > 0
    assert np.max(abs(l[:-1]*l[1:]/r**2 - 1)) < tol
    assert np.max(abs(x+x[::-1]-1)) < tol
    best = 2 * np.dot(r, np.sqrt(x[:-1]*(1-x[1:])))
    assert abs(l.sum()-best) < tol
    # Simple asymptotically sharp trial profile and rigorous asymptotic lower bound.
    trial = 1-np.arange(N+1)/N
    val = 2 * np.dot(r, np.sqrt(trial[:-1]*(1-trial[1:])))
    assert val <= best+tol and .5-best >= (N-4*sqrt(N))/(4*N*N)-tol
    return x, .5-best


def repeat():
    print("\nSame sign in n coherent copies, collective measurement with C a qubit")
    print("n       success        pure lower D   Luders D       best D         n best D")
    for n in [1, 2, 4, 8, 16, 32, 64, 128, 256]:
        v = repeat_instrument(n)
        for p in [.8, .5]:
            d, err, _, states, _ = test_instrument(v, ref, p)
            b = distribution(n, p)
            assert abs(d - np.sqrt(b[1:]*b[:-1]).sum()) < tol
        assert np.max(abs(states - states[..., ::-1, ::-1])) < tol
        lb = max(0., (n/(n+1))**(n/2) - sqrt(1-d*d))**2/(4*(n+1))
        assert lb-tol <= err <= 1-d+tol
        assert .5/(n+1)-tol <= 1-d <= 1/(n+1)+tol
        x, optimum = full_success_profile(n)
        assert lb-tol <= optimum <= err+tol
        # Rotate the output within the same total charge, keeping effects fixed.
        for z in range(1, n+1):
            v[0, z] *= sqrt(2*x[z])
            v[1, z-1] *= sqrt(2*(1-x[z]))
        flat = v.reshape(4*(n+1), 2*(n+1))
        assert np.linalg.norm(dagger(flat) @ flat - np.eye(2*(n+1))) < tol
        d2, err2, _, states2, _ = test_instrument(v, ref)
        assert abs(d2-d) < tol and abs(err2-optimum) < tol
        assert np.max(abs(states2-states2[..., ::-1, ::-1])) < tol
        print(f"{n:<7d} {(1+d)/2:.9f}    {lb:.9f}    {err:.9f}    "
              f"{optimum:.9f}    {n*optimum:.9f}")
    print("PASS total charge, normalisation, sign bias, primal-dual agreement")


def return_bounds():
    """Pure and mixed finite-reference estimates for the same-sign task."""
    for i in range(240):
        k, n = 2+i%3, 1+i%5
        rank = 1+(i//3)%k
        r = random_state(k, rank)
        p = rng.uniform(.02, .98)
        d, err, _, states, _ = test_instrument(sector_isometry(n, k), r, p)
        a, basis = np.linalg.eigh(r)
        root = (basis[:, -rank:] * np.sqrt(a[-rank:])) @ dagger(basis[:, -rank:])
        prob = np.trace(states, axis1=-2, axis2=-1).real
        F = np.sqrt(np.maximum(0., prob.prod(axis=0))).sum()
        assert F <= sqrt(max(0., 1-d*d))+tol
        for theta in [pi, .97*pi, .9*pi, .8*pi]:
            u = np.diag(np.exp(1j*theta*np.arange(k)))
            L = np.linalg.svd(root @ u @ root, compute_uv=False).sum()
            A = abs(p-(1-p)*np.exp(1j*theta))**n
            if rank == 1:
                assert err >= (L*max(0., A-F))**2/4-tol
            assert err >= (L*max(0., A-F))**2/8-tol
    print("PASS 240 pure/mixed return checks at four rotations")


def collective_control():
    """Factor each charge-block POVM as a matrix of measurement rows."""
    print("\nIndependent signs stored coherently for one joint measurement")
    print("n       marginal score    whole-string score")
    for n in range(1, 8):
        labels = np.arange(2**n)
        weight = np.array([int(u).bit_count() for u in labels])
        chars = (-1.)**(weight[labels[:, None] & labels[None, :]])
        prob = np.zeros_like(chars)
        for z in range(n+2):
            idx = (weight == z) | (weight == z-1)
            rows = chars[:, idx]/sqrt(2**n)
            assert np.linalg.norm(rows.T @ rows-np.eye(idx.sum())) < tol
            amplitudes = chars[:, idx]/sqrt(2**(n+1))
            prob += (amplitudes @ rows.T)**2
        assert np.max(abs(prob.sum(axis=1)-1)) < tol
        for i in range(n):
            y = chars[:, 1 << i]
            assert np.max(abs(prob @ y - .5*y)) < tol
        exact = 2*comb(2*n+2, n+1)/4**(n+1)
        assert np.max(abs(prob.diagonal()-exact)) < tol
        print(f"{n:<7d} {0.75:.9f}       {exact:.9f}")
    print("PASS sector completeness, all sign inputs, marginal and total scores")


def robustness():
    """Test the near-optimal pair inequality by rotating the physical outputs
    independently in each interior charge sector (Cayley transform)."""
    for n in range(1, 257):
        full_success_profile(n)
    n = 2
    N = n+1
    x, optimum = full_success_profile(n)
    assert abs(optimum - 1/12) < tol
    v = repeat_instrument(n)
    for z in range(1, n+1):
        v[0, z] *= sqrt(2*x[z])
        v[1, z-1] *= sqrt(2*(1-x[z]))
    dstar = 1/sqrt(2)
    factor = 2*sqrt(n)
    def lower(dp):
        return max(0., sqrt(optimum)-sqrt(factor*max(0., dp)))**2
    count = 0
    for i in range(1000):
        w = v.astype(complex)
        for z in range(1, n+1):
            a = normal((4, 4)) * 10**rng.uniform(-4, -1)
            a = a-dagger(a)
            u = np.linalg.solve(np.eye(4)-a, np.eye(4)+a)
            assert np.linalg.norm(dagger(u) @ u-np.eye(4)) < tol
            cols = np.vstack([v[0, z], v[1, z-1]]).reshape(4, 2*N)
            w[0, z], w[1, z-1] = (u @ cols).reshape(2, 2, N, 2)
        d, err, _, states, _ = test_instrument(w, ref)
        dp = (dstar-d)/2
        leak = 1 - plus @ states.mean(axis=0).sum(axis=0) @ plus
        assert dp >= -tol and err >= leak.real-tol and leak.real >= lower(dp)-tol
        count += lower(dp) > 0
    assert count > 250
    print("\nPASS primal-dual tests n=1..256 and 1000 perturbed pair instruments")
    print(f"Pair within 0.001 of optimal success requires D >= {lower(.001):.9f}")


if __name__ == "__main__":
    one_step()
    sequence()
    repeat()
    return_bounds()
    collective_control()
    robustness()
