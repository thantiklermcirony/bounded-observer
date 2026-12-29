"""Matrix and scalar checks for ConstantRelay.md. Run with Python + NumPy.
The derivation is analytic. Random tests are spot checks, not an optimizer.
"""
from math import acos, asin, cos, pi, sin, sqrt
import numpy as np

seed = 365019
rng = np.random.default_rng(seed)
tol = 2e-10
I = np.eye(2)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1., -1.])
kron = np.kron
A = kron(kron(Z, Y), I)
B = kron(I, kron(X, Y))
e = np.eye(8, dtype=complex)[:, [0, 4]]


def require(ok, name):
    if not ok:
        raise ValueError(name)


def expm(h, t=1.):
    w, v = np.linalg.eigh(h)
    return (v * np.exp(-1j*w*t)) @ v.conj().T


def randh(n):
    g = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
    g += g.conj().T
    return g/np.linalg.norm(g, 2)


def trace_norm(m):
    return np.linalg.svd(m, compute_uv=False).sum()


def overlap(states, width):
    """Maximal real overlap after a unitary on a prefix of given width."""
    p, r = (psi.reshape(width, -1) for psi in states.T)
    return trace_norm(r @ p.conj().T)


def distinguish(states, width):
    """Half trace norm between reduced states on a suffix of given width."""
    p, r = (psi.reshape(-1, width) for psi in states.T)
    # The following difference is transposed, which preserves singular values.
    return .5 * trace_norm(p.conj().T @ p-r.conj().T @ r)


def coordinates(states, dims):
    r, c, ell = dims
    f = overlap(states, r)
    h = overlap(states, r*c)
    x = distinguish(states, c*ell)
    y = distinguish(states, ell)
    require(f <= h+tol and f*f+x*x <= 1+tol and h*h+y*y <= 1+tol, "overlap")
    return f, y, h, x


def bound(q):
    return sin(min(q/sqrt(2), pi/2))**2


def compare(a, b, t):
    """Larger rate first. Joint arc followed by a single-link upper bound."""
    a, b = max(a, b), min(a, b)
    if not b:
        return 0.
    w = sqrt(a*a+b*b)
    t0 = acos(-(b/a)**2)/w
    if t <= t0:
        return (a*b/w**2)*(1-cos(w*t))
    return sin(min(pi/2, asin(b/a)+b*(t-t0)))


print(f"Constant relay checks. Seed {seed}. Matrix tolerance {tol:g}.")
perfect = pi/sqrt(2)
for q in np.linspace(0, 3, 301):
    q0 = min(perfect, q)
    out = expm(q0*(A+B)/2) @ e
    f, y, h, x = coordinates(out, (2, 2, 2))
    obs = (out.conj().T @ kron(np.eye(4), X) @ out).diagonal().real
    require(abs(y-bound(q)) < tol and abs(f+y-1) < tol, "equal links")
    require(max(abs(obs-[y, -y])) < tol, "X readout")
print("301 equal-link constant budgets attain the predicted bias.")

pairs = 0
for b in np.linspace(.02, 1., 37):
    a = 1.
    w = sqrt(a*a+b*b)
    t0 = acos(-b*b)/w
    t1 = t0+acos(b)/b
    for t in np.linspace(0, t1, 21):
        first = expm((a*A+b*B)/2, min(t, t0))
        last = expm(b*B/2, max(0., t-t0))
        f, y, _, _ = coordinates(last @ first @ e, (2, 2, 2))
        require(abs(y-compare(a, b, t)) < tol, "unequal arc")
        require(y <= bound((a+b)*t/2)+tol, "equal-rate ceiling")
        if t <= t0:
            require(abs(f-(1-(1-cos(w*t))/w**2)) < tol, "writer overlap")
        pairs += 1
print(f"{pairs} unequal-rate paths checked, including timed switch-off after the arc.")

derivs = paths = 0
eps = 1e-5
dtol = 1e-6
for j in range(120):
    r, c, ell = (2+j%2, 2+(j//2)%2, 2)
    n = r*c*ell
    u = rng.normal(size=n)+1j*rng.normal(size=n)
    u /= np.linalg.norm(u)
    v = kron(expm(randh(r), 1.7), np.eye(c*ell)) @ u
    psi = np.column_stack([u, v])
    f, y, _, _ = coordinates(psi, (r, c, ell))
    require(abs(f-1) < tol and y < tol, "fresh marginal")
    a, b = 2*rng.dirichlet([2., 2.])*rng.uniform(.05, 2.6)
    steps = 1 if j % 3 == 0 else 5
    for i in range(steps):
        aa, bb = (a, b) if steps == 1 else (a*rng.random(), b*rng.random())
        rc = kron(randh(r*c), np.eye(ell))
        cl = kron(np.eye(r), randh(c*ell))
        local = (kron(randh(r), np.eye(c*ell))+kron(kron(np.eye(r), randh(c)), np.eye(ell))
                 +kron(np.eye(r*c), randh(ell)))
        H = (aa*rc+bb*cl)/2 + .7*local
        # Probe derivatives strictly inside the segment by centered differences.
        mid = expm(H, .5/steps) @ psi
        forward = expm(H, eps)
        f, y, h, x = coordinates(mid, (r, c, ell))
        fp, yp, _, _ = coordinates(forward @ mid, (r, c, ell))
        fm, ym, _, _ = coordinates(forward.conj().T @ mid, (r, c, ell))
        require(abs(fp-fm)/(2*eps) <= aa*sqrt(max(0., h*h-f*f))+dtol, "f speed")
        require(abs(yp-ym)/(2*eps) <= bb*sqrt(max(0., x*x-y*y))+dtol, "y speed")
        psi = expm(H, 1/steps) @ psi
        y = distinguish(psi, ell)
        t = (i+1)/steps
        require(y <= compare(a, b, t)+tol, "random arc")
        require(y <= bound((a+b)*t/2)+tol, "random rate ceiling")
        derivs += 1
    paths += 1
print(f"{paths} entangled-input paths with local terms and either rate ordering.")
print(f"{derivs} segment bounds and paired derivative checks at tolerance {dtol:g}.")

print("budget q     constant bias   constant P     timed P")
for q in (pi/8, pi/4, pi/2, perfect):
    print(f"{q:10.7f}   {bound(q):13.9f}   {(1+bound(q))/2:11.9f}   "
          f"{(1+sin(min(q, pi/2))**2)/2:11.9f}")
print(f"Perfect constant threshold {perfect:.12f}, timed {pi/2:.12f}.")
print("All checks passed.")
