"""Numerical checks of Fidelity.md. Python 3.11 and NumPy."""

import numpy as np


def adj(x):
    return x.conj().T


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-9, rtol=2e-9)


def uniform(n):
    return np.ones(n) / np.sqrt(n)


def pair(tags, c):
    n, a, _ = np.shape(tags)
    close(np.vdot(c, c), 1)
    gamma = np.zeros((n*a, n*a), complex)
    for j, tag in enumerate(tags):
        close(np.vdot(tag, tag), 1)
        block = slice(j*a, (j+1)*a)
        gamma[block, block] = tag @ adj(tag) / n
    column = np.vstack([w.conjugate()*t for w, t in zip(c, tags)]) / np.sqrt(n)
    h = column @ adj(column)
    close(np.trace(h), 1/n)
    assert np.linalg.eigvalsh(gamma-h).min() > -1e-12
    return gamma, h


def dual(matrices, s):
    """Minimize the convex spectral objective by interval reduction."""
    gamma, h = matrices

    def objective(t):
        return t*s + np.maximum(np.linalg.eigvalsh(h-t*gamma), 0).sum()

    lo, hi = 0., 1.
    for _ in range(54):
        left, right = (2*lo+hi)/3, (lo+2*hi)/3
        if objective(left) < objective(right):
            hi = right
        else:
            lo = left
    return min(objective(0), objective(1), objective((lo+hi)/2))


def plateau(tags, c):
    gamma, h = pair(tags, c)
    inverses = [np.linalg.pinv(t, rcond=1e-12) for t in tags]
    j = sum(abs(w)**2 * v @ t for w, v, t in zip(c, inverses, tags))
    vals, vecs = np.linalg.eigh(j)
    theta = vals[-1]
    b = vecs[:, vals > theta-1e-9]
    mat = adj(b) @ sum(abs(w)**2 * v @ adj(v) for w, v in zip(c, inverses)) @ b
    s0 = theta * np.trace(np.linalg.inv(mat)).real / len(tags)
    # Independent effect from the kernel of the supporting pencil.
    vals, vecs = np.linalg.eigh(theta*gamma-h)
    assert vals[0] >= -1e-10
    v = vecs[:, vals < 1e-10]
    effect = v @ adj(v)
    close(np.trace(gamma @ effect), s0)
    close(np.trace(h @ effect), theta*s0)
    return theta, s0


def notebook(m, e):
    p = np.full((m, m), (1-e)/(m-1))
    np.fill_diagonal(p, e)
    return [np.diag(np.sqrt(row)) for row in p]


def missing(m, k, s):
    a = (m-k)/(k*(m-1))
    b = m/(k*(m-1))
    return min(s, a) + (k-1)/k * max(0., min(s, b)-a)


def noisy(m, e, s):
    a = (1-e)/(m-1)
    start = m*e*a/(a+(m-1)*e)
    finish = e*e + (1-e)*a
    if s <= start:
        return s
    if s >= finish:
        return 1/m
    x = (a-s)/(a-e)
    return (np.sqrt(e*x) + np.sqrt((1-e)*(1-x)))**2/m


def check_examples():
    count = 0
    for m in range(2, 7):
        tags = notebook(m, 0)
        for k in range(2, m+1):
            matrices = pair(tags[:k], uniform(k))
            a, b = (m-k)/(k*(m-1)), m/(k*(m-1))
            expected = (1, a) if k < m else ((m-1)/m, b)
            close(plateau(tags[:k], uniform(k)), expected)
            for s in (0, a/2, a, (a+b)/2, b, (1+b)/2, 1):
                close(dual(matrices, s), missing(m, k, s))
                count += 1
    print("Missing-entry curve checks:", count)
    count = 0
    for m in (2, 3, 5):
        for e in (0., 1e-4, .01, .1, 1/m, .73, 1.):
            tags = notebook(m, e)
            matrices = pair(tags, uniform(m))
            a = (1-e)/(m-1)
            left, right = m*e*a/(a+(m-1)*e), e*e+(1-e)*a
            if 0 < e < 1:
                close(plateau(tags, uniform(m)), (1, left))
            for s in (left/2, left, (left+right)/2, right, (1+right)/2, 1):
                close(dual(matrices, s), noisy(m, e, s))
                count += 1
    print("Noisy notebook curve checks:", count)
    print("Three routes, conditional fidelity")
    print("noise     s=0.01     s=0.10     s=0.30     s=0.50")
    for e in (0, .01, .1, 1/3):
        values = [noisy(3, e, s)/s for s in (.01, .1, .3, .5)]
        print(f"{e:.4f}", " ".join(f"{v:10.6f}" for v in values))
    for u in (0., .4, .98, 1.):
        tags = [np.array([[1., 0.]]), np.array([[1j*u, np.sqrt(1-u*u)]])]
        matrices = pair(tags, uniform(2))
        theta = (1+u)/2
        close(plateau(tags, uniform(2)), (theta, .5 if u else 1.))
        for s in (.01, .25, .5, .75, 1.):
            value = theta*min(s, .5)+(1-theta)*max(s-.5, 0)
            close(dual(matrices, s), value)
    print("Pure tag curves checked at 4 overlaps, including 0 and 1")


def check_complex():
    rng = np.random.default_rng(552)

    def unit(shape):
        x = rng.normal(size=shape) + 1j*rng.normal(size=shape)
        return x/np.linalg.norm(x)

    for count in range(30):
        n, a, d = 3, 2 + count % 3, 3
        tags = [unit((a, d)) for _ in range(n)]
        c = unit(n)
        gamma, h = pair(tags, c)
        theta, s0 = plateau(tags, c)
        if a >= d:
            close(theta, 1)
        close(dual((gamma, h), s0/2), theta*s0/2)
        # Compare the trace formulas with explicit output tag vectors.
        vals, vecs = np.linalg.eigh(h-.45*theta*gamma)
        v = adj(vecs[:, vals > 1e-11])
        outgoing = np.vstack([(v[:, i*a:(i+1)*a] @ t).ravel()
                              for i, t in enumerate(tags)]) / np.sqrt(n)
        w = outgoing @ adj(outgoing)
        s, g = np.trace(w).real, np.vdot(c, w @ c).real
        close(s, np.trace(v @ gamma @ adj(v)))
        close(g, np.trace(v @ h @ adj(v)))
        close(g, dual((gamma, h), s))
        # Perturb the source while keeping the successful operation fixed.
        changed = [t + .02*unit((a, d)) for t in tags]
        changed = [t/np.linalg.norm(t) for t in changed]
        other = pair(changed, c)
        delta = np.sqrt(1-abs(np.vdot(tags, changed)/n)**2)
        s2, g2 = [np.trace(v @ x @ adj(v)).real for x in other]
        assert abs(s-s2) <= delta+1e-10
        assert abs(g/s-g2/s2)*max(s, s2) <= delta+1e-10
        assert abs(g-dual(other, s)) <= delta+1e-10
    print("Complex tag tests of the plateau, contraction and stability:", count+1)


if __name__ == "__main__":
    check_examples()
    check_complex()
