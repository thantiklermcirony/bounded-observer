"""R504. Reversible readout and two real records. Synthetic finite matrices only."""
import numpy as np


I = np.eye(2)
X = I[::-1]
Z = np.diag([1., -1.])
R = X @ Z
W = np.kron(R, R)
XX = np.kron(X, X)
ZA = np.kron(Z, I)
P, U, V, Q = np.eye(4)  # 00, 01, 10, 11
rt2 = np.sqrt(2.)
rng = np.random.default_rng(504317)
tol = 2.e-10


def check(a, b):
    assert np.max(np.abs(np.asarray(a) - np.asarray(b))) < tol, (a, b)


def halfnorm(a):
    return np.sum(np.abs(np.linalg.eigvalsh(a))) / 2


def mix(x, y, factor):
    # Precompose with a phase flip with probability (1-factor)/2.
    a, b = np.sqrt((1 + factor) / 2), np.sqrt((1 - factor) / 2)
    return np.column_stack([a*x, b*x]), np.column_stack([a*y, -b*y])


def assess(x, y):
    # Two 4 by dim(E) real matrices are the encoder's isometry columns.
    check([np.sum(x*x), np.sum(y*y), np.sum(x*y)], [1, 1, 0])
    e = 1 - (x[0] @ x[0] + y[3] @ y[3]) / 2
    plus, minus = (x+y)/rt2, (x-y)/rt2
    a, b = plus @ plus.T, minus @ minus.T
    d = halfnorm(a - b)
    t, s = np.trace(W @ a), np.trace(W @ b)
    sigma = (a + ZA @ b @ ZA) / 2
    m, local = np.trace(W @ sigma), np.trace(XX @ sigma)
    check(m, (t-s)/2)
    check(local, np.trace(XX @ (a-b))/2)
    env = x.T @ x - y.T @ y
    D = halfnorm(env)
    first = np.outer(x[0], x[0]) - np.outer(y[3], y[3])
    z, D0, Dr = x[0] @ y[3], halfnorm(first), halfnorm(env - first)
    check(D0**2 + z**2, (1-e)**2)
    assert D**2 + d**2 <= 1 + tol
    floor = max(0., 1-2*e)**2
    for v in (m, local):
        assert Dr**2 + (v-z)**2 <= e**2 + tol
        nearest = 0. if v*z <= 0 else min(abs(v), abs(z))
        assert D**2 + nearest**2 >= floor - tol
    G = np.sqrt(max(0., d**2 - 1 + floor))
    assert G**2 <= min(m**2, local**2) + tol
    if G > 1.e-6:
        assert z*m > 0 and z*local > 0
    assert ((s+t)/2)**2 <= 1 - floor + tol
    # General fixed-sign inequality. Allow for sqrt(roundoff) near d=1.
    for value in (t, s):
        ell = (1+abs(value))/2
        slack = 2*np.sqrt(max(0.,1-d**2)*max(0.,1-value**2))
        assert 4*(1-e) <= (1+np.sqrt(ell))**2 + slack + 1.e-7
    return e, d, t, s, m, local, D


def edge(e, c):
    a = np.array([1., 0.])
    b = np.array([c, np.sqrt(1-c*c)])
    x = np.sqrt(1-e)*np.outer(P, a) + np.sqrt(e)*np.outer(U, b)
    y = np.sqrt(1-e)*np.outer(Q, b) + np.sqrt(e)*np.outer(V, a)
    return x, y


def attain(e, d):
    if e >= .5:
        a, b = np.sqrt(2-2*e), np.sqrt(2*e-1)
        return mix((a*P+b*V)[:, None], (a*V-b*P)[:, None], d)
    h = 2*np.sqrt(e*(1-e))
    if d < h:
        return mix(*edge(e, 0.), d/h)
    return edge(e, min(1., np.sqrt(d*d - h*h)/(1-2*e)))


def reversible(ell):
    plus = (np.sqrt(ell)*(P+Q) + np.sqrt(1-ell)*(U+V))/rt2
    minus = (P-Q)/rt2
    return ((plus+minus)/rt2)[:, None], ((plus-minus)/rt2)[:, None]


for error in np.linspace(0., 1., 41):
    for bias in np.linspace(0., 1., 41):
        e, d, t, s, m, local, D = assess(*attain(error, bias))
        G2 = max(0., bias**2 - 1 + max(0., 1-2*error)**2)
        check([e, d, t+s, t-m, m*m], [error, bias, 0., 0., G2])
print("The two-sign bound is attained at all 1,681 (e,d) grid points.")
print("      e       d       t+      t-    mix t   mix XX   E bias")
for error, bias in [(.01, .95), (.10, .60), (.10, .65), (.25, 1.), (.50, 1.)]:
    print(" ".join(f"{v if abs(v)>1.e-12 else 0.:7.4f}" for v in assess(*attain(error, bias))))

for ell in np.linspace(.5, 1., 51):
    e, d, t, s, *_ = assess(*reversible(ell))
    check([4*(1-e), d, t, s], [(1+np.sqrt(ell))**2, 1., 2*ell-1, -1.])
print("51 isometries attain the single-sign inequality at d=1.")
e, d, t, s, *_ = assess(*reversible(.5))
print(f"Fixed-plus counterexample: e={e:.9f}, d={d:.3f}, t+={abs(t):.3f}, t-={s:.3f}.")

active = 0
for dim in (1, 2, 3, 5, 8):
    for _ in range(400):
        pair = np.zeros((4, dim, 2))
        pair[0, :, 0] = rng.normal(size=dim)
        pair[3, :, 1] = rng.normal(size=dim)
        pair += 10**rng.uniform(-3., 1.) * rng.normal(size=pair.shape)
        cols = np.linalg.qr(pair.reshape(-1, 2))[0].reshape(4, dim, 2)
        e, d, *_ = assess(cols[:, :, 0], cols[:, :, 1])
        active += int(d*d + max(0., 1-2*e)**2 > 1 + 1.e-9)
print(f"2,000 random encoders checked. {active} had a strictly positive guarantee.")

for dim in (1, 2, 4, 7):
    for _ in range(100):
        q = np.linalg.qr(rng.normal(size=(4, 4)))[0]
        k = rng.integers(1, 4)
        plus = q[:, :k] @ rng.normal(size=(k, dim))
        minus = q[:, k:] @ rng.normal(size=(4-k, dim))
        plus /= np.linalg.norm(plus)
        minus /= np.linalg.norm(minus)
        e, d, t, s, *_ = assess((plus+minus)/rt2, (plus-minus)/rt2)
        check(d, 1.)
        for value in (t, s):
            assert 4*(1-e) <= (1+np.sqrt((1+abs(value))/2))**2 + tol
print("400 encoders with orthogonal sign supports passed the d=1 bound.")

x, y = edge(0., 0.)
e, d, t, s, *_ = assess(x, y)
full = np.column_stack([x.ravel(), y.ravel()])
check(full.T @ full, I)
check([e, d, t, s, halfnorm(full @ X @ full.T)], [0., 0., 0., 0., 1.])
print("Perfect classical copy, orthogonal memory labels. AB bias 0, ABE bias 1.")
print("Synthetic tests only.")
