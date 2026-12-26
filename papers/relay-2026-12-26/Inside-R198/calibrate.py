"""R198. Recover velocities with fixed, unknown, unequal angular gains."""
import numpy as np


def unit(x):
    return x/np.linalg.norm(x, axis=-1, keepdims=True)


I = np.eye(3)
dirs = unit(np.array([*I, *(I[i]+t*I[j] for i in range(3) for j in range(i)
                           for t in (-1, 1)), [1, 1, 1]], float))
tri = unit(np.array([[1, (i-1.5)/1.5, (j-1.5)/1.5]
                     for i in range(5) for j in range(5-i)], float))
assert len(dirs) == 10 and len(tri) == 15
for U, n in ((dirs, 3), (tri, 4)):
    x, y, z = U.T
    V = np.column_stack([x**i*y**j*z**(n-i-j)
                         for i in range(n+1) for j in range(n+1-i)])
    assert np.linalg.matrix_rank(V) == len(U)


def signal(U, vs, gain, powers):
    # rows: preparations. columns: orientations (+ followed by -), axis.
    p = vs @ U.T
    trans = (np.cross(vs[:, None, :], U[None, :, :])**2).sum(axis=2)
    return powers[:, None, None]*gain*trans[:, None, :] / (
        1-np.array([1., -1.])[:, None]*p[:, None, :])**2


def pair(U, a, b, eps=0.):
    ratio = np.log(a)-np.log(b)
    t = np.tanh((ratio[0]-ratio[1])/4)
    x, y, z = U.T
    mat = np.column_stack([x*x, y*y, z*z, np.sqrt(2)*x*y,
                           np.sqrt(2)*x*z, np.sqrt(2)*y*z])
    J = np.column_stack([U, -t[:, None]*mat])
    _, sig, vt = np.linalg.svd(J, full_matrices=False)
    a0 = np.sqrt(len(U))*eps
    assert sig[-1] <= a0+1e-13
    h = np.sqrt(2)*a0/sig[-2]
    v = vt[-1]
    i, j, k = v[6:]/np.sqrt(2)
    H = np.diag(v[3:6])+np.array([[0, i, j], [i, 0, k], [j, k, 0]])
    mu = np.linalg.eigvalsh(H)[1]
    assert abs(mu) > h
    err = h/abs(mu)*(1+1/(abs(mu)-h))
    return v[:3]/mu, H/mu, err


def triple(data, eps=0.):
    d1, H1, r1 = pair(dirs, data[0], data[1], eps)
    d2, H2, r2 = pair(dirs, data[0], data[2], eps)
    h, L = d1-d2, H1-H2
    s = h@h
    v = 2*(L@h)/s-h*(h@L@h)/s**2
    collar = 2*(r1+r2)/np.sqrt(s)
    return np.array([v, v-d1, v-d2]), np.array([collar, collar+r1, collar+r2])


def double(data):
    d, H, _ = pair(tri, data[0], data[1])
    vals, vecs = np.linalg.eigh(I+np.outer(d, d)/4-H)
    m = np.sqrt(max(0., vals[-1]))*vecs[:, -1]
    trials = [np.array([e*m+d/2, e*m-d/2]) for e in (1, -1)]
    def spread(vs):
        ideal = signal(tri, vs, 1., np.ones(2))
        log_powers = np.log(data)-np.log(ideal)
        return np.ptp((log_powers[0]-log_powers[1]).mean(axis=0))
    return min(trials, key=spread)


rng = np.random.default_rng(198091)
for n in range(180):
    vs = unit(rng.normal(size=(3, 3)))*rng.uniform(.13, .86, size=(3, 1))
    if n < 30:
        vs = unit(vs[0])*np.array([[.6], [.3], [-.45]])
    powers = np.exp(rng.uniform(-5, 5, size=3))
    G = np.exp(rng.uniform(-7, 7, size=(2, len(dirs))))
    data = signal(dirs, vs, G, powers)
    got, _ = triple(data)
    assert abs(got-vs).max() < 1e-9
    H = np.exp(rng.uniform(-7, 7, size=(2, len(tri))))
    two = signal(tri, vs[:2], H, powers[:2])
    assert abs(double(two)-vs[:2]).max() < 1e-8
    alt = signal(tri, -vs[1::-1], H, powers[:2])
    def contrast(a):
        u = np.log(a[0])-np.log(a[1])
        return u[0]-u[1]
    assert abs(contrast(two)-contrast(alt)).max() < 1e-12
print("180 two-preparation and 180 three-preparation recoveries, including 30 collinear cases.")
print("The reversed and negated pair passes every opposite-direction contrast in every case.")

vs = np.array([[.31, .14, -.23], [-.13, .46, .23], [.41, -.29, .07]])
gain = np.exp(rng.uniform(-2, 2, size=(2, len(dirs))))
data = signal(dirs, vs, gain, np.array([.5, 8., 1.4]))
for eps in (1e-6, 1e-5, 1e-4):
    mx = bound = 0.
    for j in range(50):
        got, rad = triple(data*np.exp(rng.uniform(-eps, eps, size=data.shape)), eps)
        err = np.linalg.norm(got-vs, axis=1)
        assert np.all(err <= rad)
        mx, bound = max(mx, err.max()), max(bound, rad.max())
    print("Log error %.0e. Largest velocity error %.3g, largest certified radius %.3g."%
          (eps, mx, bound))

# A different gain for each preparation can disguise an entirely different triple.
alt = .7*vs[:, [2, 0, 1]]
fake_gain = data/signal(dirs, alt, 1., np.ones(3))
assert np.allclose(signal(dirs, alt, fake_gain, np.ones(3)), data)
print("Independent angular gains can hide a different triple exactly.")


def matter(P, W):
    # P and W list momenta and recovered velocities as rows.
    drift = (W[0]+W[1])/2
    u = W-drift
    r = (P*u).sum(axis=1)
    candidates = []
    for i in (0, 2, 3):
        for j in range(i+1, len(P)):
            a, b = P[j]@u[i], P[i]@u[j]
            if abs(a*b) < 1.e-10:
                continue
            beta = a/b
            if abs(beta-1) > 1.e-6:
                wi = (beta*r[j]-r[i])/(beta*beta-1)
                candidates.append((abs(beta-1),wi*(wi-r[i])))
    if not candidates:
        return None
    m2 = max(candidates)[1]
    idx = [0, 2, 3]
    wi = (r[idx]+np.sqrt(r[idx]**2+4*m2))/2
    A = np.linalg.solve(P[idx], wi[:, None]*u[idx]).T
    return drift, np.sqrt(m2), A


for n in range(100):
    P = np.array([I[0], -I[0], I[1], I[2], 2*I[0]])
    drift = unit(rng.normal(size=3))*.13
    A = .32*I
    if n >= 20:
        U, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        A = U @ np.diag([.19, .36, .52]) @ U.T
    m = rng.uniform(.75, 1.65)
    W = drift+P@A/np.sqrt(m*m+((P@A)*P).sum(axis=1))[:, None]
    G = np.exp(rng.uniform(-4, 4, size=(2, len(dirs))))
    data = signal(dirs, W, G, np.exp(rng.uniform(-2, 2, size=5)))
    v123, _ = triple(data[:3])
    v4 = triple(data[[0, 1, 3]])[0][-1]
    v5 = triple(data[[0, 1, 4]])[0][-1]
    vv = np.vstack([v123, v4, v5])
    assert abs(vv-W).max() < 1.e-10
    out = matter(P[:4], vv[:4])
    if n < 20:
        assert out is None
        out = matter(P, vv)
    d0, m0, A0 = out
    assert max(abs(d0-drift).max(), abs(m0-m), abs(A0-A).max()) < 1e-8
print("80 anisotropic laws recovered at four momenta. A fifth resolves 20 isotropic controls.")

# Two initial motions calibrate the asymmetry. Two adaptive motions then need
# only three of the original opposite pairs each. The gain is never supplied.
for n in range(100):
    O, _ = np.linalg.qr(rng.normal(size=(3,3)))
    A = O@np.diag(rng.uniform(.12, .63, size=3))@O.T
    drift = .06*unit(rng.normal(size=3))
    m = rng.uniform(.55, 1.45)
    p = .45*I[0]
    G = np.exp(rng.uniform(-5, 5, size=(2, len(tri))))
    def probe(k, axes):
        v = drift+A@k/np.sqrt(m*m+k@A@k)
        return signal(tri[axes], v[None, :], G[:, axes], np.exp(rng.uniform(-3, 3, size=1)))[0]
    data = np.array([probe(k, slice(None)) for k in (p, -p)])
    vs = list(double(data))
    b = (vs[0]-vs[1])/2
    P = [p, -p]
    ix = [0, 4, 14]
    R = tri[ix]
    h = np.log(data[0][:, ix])
    offset = (h[0]-h[1])/4-np.arctanh(R@vs[0])
    for e in I[1:]:
        w = e-p*((b@e)/(b@p))
        k = 2*p+np.linalg.norm(p)*unit(w)
        new = np.log(probe(k, ix))
        vs.append(np.linalg.solve(R, np.tanh((new[0]-new[1])/4-offset)))
        P.append(k)
    d0, m0, A0 = matter(np.array(P), np.array(vs))
    assert max(abs(d0-drift).max(), abs(m0-m), abs(A0-A).max()) < 1e-8
print("100 adaptive four-momentum recoveries with unknown uneven gains, 72 readings each.")
