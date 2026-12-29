"""Audit.md. Synthetic quantum instruments, no measured data. Run with assertions."""
from math import sqrt
import numpy as np

rng = np.random.default_rng(40404)


def random_array(*shape):
    return rng.normal(size=shape) + 1j*rng.normal(size=shape)


def iso(m, n):
    return np.linalg.qr(random_array(m, n), mode="reduced")[0]


def adj(x):
    return x.conj().T


def sq(x):
    return np.vdot(x, x).real


def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-11, rtol=2e-11)


def bell(d):
    return np.eye(d)/sqrt(d)


def miss(x, axes, phi):
    # Orthogonal component after projecting two specified factors onto phi.
    tmp = np.moveaxis(x, axes, (0, 1))
    flat = tmp.reshape(phi.size, -1)
    col = phi.reshape(-1, 1)
    rest = flat - col@(adj(col)@flat)
    return np.moveaxis(rest.reshape(tmp.shape), (0, 1), axes)


def signed_exchange(x):
    # Indices A, P, R, J (returned sign), H, F (all old records).
    return x.swapaxes(0, 1) * np.array([1., -1.])[None, None, None, :, None, None]


def advance(w, x):
    # Next ordinary operation on A,H alone. Its second output includes all
    # newly emitted records, environments and hidden degrees of freedom.
    return np.einsum("cmah,aprjhf->cprjmf", w, x, optimize=True)


def ideal(w, x, target):
    # Directly insert a fresh Bell pair. Keep the entire old state as reference.
    d, m, _, h = w.shape
    D = miss(w.transpose(0, 2, 1, 3)/sqrt(d), (0, 1), target)
    old = np.moveaxis(x, 4, 0).reshape(h, -1)
    return sq(D.reshape(d*d*m, h) @ old)


def audit(b, a, w, target):
    d = b.shape[0]
    h = miss(b, (1, 2), bell(d))
    g = b-h
    e = sq(h)
    delta = sq(a-signed_exchange(b))/4
    # Independently resolve the X_L outcomes and the J times swap sign.
    dark = sum(sq(z-l*signed_exchange(z))/4
               for l in (-1, 1) for z in [(b+l*a)/2])
    check(delta, dark)
    def wrong(z):
        return sq(miss(advance(w, z), (0, 2), target))
    u = wrong(a)/2
    pg = wrong(signed_exchange(g))
    ph = ideal(w, h, target)
    p = ideal(w, b, target)
    check(p, pg+ph)
    upper = (sqrt(2*u)+2*sqrt(delta)+sqrt(e))**2 + e
    assert ph <= e + 1e-11 and p <= upper + 1e-11
    # Simultaneous constraints for wrong, correct and subsequent death.
    def weights(z):
        y = advance(w, z)
        miss_y = sq(miss(y, (0, 2), target))
        return np.maximum([miss_y, sq(y)-miss_y, sq(z)-sq(y)], 0.)
    twice_use, good = weights(a), weights(signed_exchange(g))
    s, nu = sq(b), sq(a)
    c = (s+nu-4*delta)/2
    overlap = np.sqrt(good*twice_use).sum()
    assert ((np.sqrt(good)-np.sqrt(twice_use))**2).sum() <= (
        2*sqrt(delta)+sqrt(e))**2 + 1e-10
    if s > 1e-12:
        B = c*sq(g)/s - sqrt(max(e*sq(g)/s, 0.)*max(nu-c*c/s, 0.))
        assert overlap >= B-1e-9
    return np.array([p, u, delta, e, upper])


def history(d, n, loss, steps=4):
    # One fixed installed instrument with control columns 0 and 1.
    z = d*n
    rows = 2*d**3*n
    body = iso(rows, 2*z)
    if loss:
        body = body@iso(4*z, 2*z)[:2*z]
    v0, v1 = body[:, :z], body[:, z:]
    w = v0.reshape(d, -1, d, n)
    U = iso(d, d)
    # Input order A, H, external spectator Z, purification memory.
    x = np.einsum("az,h->ahz", bell(d), iso(n, 1)[:, 0]).reshape(z, d)
    phi = bell(d)
    totals = []
    for _ in range(steps):
        b, a = [(v@x).reshape(d, d, d, 2, n, -1) for v in (v0, v1)]
        phi = U@phi
        qb = sq(miss(b.reshape(*b.shape[:-1], d, -1), (0, 5), phi))
        wt = advance(w, b)
        qnext = sq(miss(wt.reshape(*wt.shape[:-1], d, -1), (0, 5), U@phi))
        result = audit(b, a, w, U@bell(d))
        assert sqrt(qnext) <= sqrt(qb)+sqrt(result[0])+1e-11
        totals.append(result)
        # Retain A,H,Z and compress the untouched history into a purification.
        t = b.reshape(*b.shape[:-1], d, -1).transpose(0, 4, 5, 1, 2, 3, 6)
        left, s, _ = np.linalg.svd(t.reshape(z*d, -1), full_matrices=False)
        x = (left*s).reshape(z, -1)
    p, u, delta, e, _ = np.mean(totals, axis=0)
    assert p <= (sqrt(2*u)+2*sqrt(delta)+sqrt(e))**2 + e + 1e-11


def tag(d):
    F = bell(d)
    # Two ideal output columns first without the returned erasure sign.
    b = np.einsum("ak,pr->aprk", np.eye(d), F)
    a = b.swapaxes(0, 1)
    no_tag = np.concatenate([b, a], axis=3).reshape(d**3, 2*d)
    check(np.linalg.norm(no_tag, 2)**2, 1+1/d)
    best = (a-b/d)/sqrt(1-1/d**2)
    iso2 = np.concatenate([b, best], axis=3).reshape(d**3, 2*d)
    check(adj(iso2)@iso2, np.eye(2*d))
    floor = sq(best-a)/(4*d)
    check(floor, (1-sqrt(1-1/d**2))/2)
    ordinary = np.stack([b, b], axis=3)/sqrt(2)
    test = np.stack([a, -a], axis=3)/sqrt(2)
    signed = np.concatenate([ordinary, test], axis=4).reshape(2*d**3, 2*d)
    check(adj(signed)@signed, np.eye(2*d))
    U = iso(d, d)
    w = (ordinary.reshape(-1, d)@U).reshape(d, -1, d, 1)
    x, y = [(v.reshape(-1, d)@F).reshape(d, d, d, 2, 1, d)
            for v in (ordinary, test)]
    check(audit(x, y, w, U@F), 0.)
    print(f"d={d}: no sign success ceiling {d/(d+1):.8f}, "
          f"lossless dark floor {floor:.8f}, signed isometry passed.")


def extremal():
    # Return A entangled with a spectator. J is read as a classical sign.
    F = bell(2)
    I = np.eye(2)
    X = I[::-1]
    Z = np.diag([1., -1.])
    def part(r, hidden):
        return np.einsum("af,pr,j,h->aprjhf", F, r, np.ones(2)/sqrt(2), hidden)
    b0, b1 = part(F, I[0]), part(F, I[1])
    w = np.stack([np.kron(I, I[:, 0:1]), np.kron(X, I[:, 1:2])],
                 axis=-1).reshape(2, 2, 2, 2)
    check(adj(w.reshape(4, 4))@w.reshape(4, 4), np.eye(4))
    b = .8*b0+.6*b1
    p, u, delta, e, _ = audit(b, signed_exchange(b), w, F)
    check([p, delta, e], [2*u, 0, 0])
    assert p > .3
    p, u, delta, e, _ = audit(b, signed_exchange(.8*b0), w, F)
    check([p, u, e], [4*delta, 0, 0])
    print("Isolated use and dark terms attained. Hidden flag and coherence checks passed.")
    for eps in (1e-2, 1e-4, 1e-8):
        b = sqrt(1-eps)*b0+sqrt(eps)*part(X@F, I[1])
        a = signed_exchange(b)
        t = sqrt(eps)
        V = np.zeros((2, 2, 2, 2))
        V[:, 0, :, 0] = I/sqrt(1+t)
        V[:, 1, :, 0] = t*(Z@X)/sqrt(1+t)
        V[:, 1, :, 1] = -sqrt(1-t)*Z
        check(np.linalg.norm(V.reshape(4, 4), 2), 1.)
        p, u, delta, e, _ = audit(b, a, V, F)
        check([u, delta, e, p/e], [0, 0, eps, 2*(1-t)])
        check(sq(advance(V, a)), 1-t)
        print(f"PR failure {eps:.0e}, ideal error / failure {p/e:.8f}, "
              f"test step survival {1-t:.8f}.")


if __name__ == "__main__":
    for d in (2, 3, 5):
        tag(d)
    for d, n, count in [(2, 1, 12), (2, 2, 12), (3, 1, 6)]:
        for loss in (False, True):
            for _ in range(count):
                history(d, n, loss)
    print("60 fixed installed instruments, 240 joint outcome checks and 60 pooled bounds passed.")
    extremal()
    print("All data are synthetic.")
