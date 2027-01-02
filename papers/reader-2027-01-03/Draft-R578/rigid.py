"""Cross-checks of R578 completion rigidity. Python 3 + NumPy."""
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
I = np.eye(2, dtype=complex)
O = I * 0
P = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
H = np.kron([[1, 1], [1, -1]], I) / np.sqrt(2)
g = np.r_[I.reshape(-1), np.zeros(4)] / np.sqrt(2)
rng = np.random.default_rng(57814)
err = 0.


def near(x, y):
    global err
    delta = np.max(abs(x - y))
    assert delta < 2e-12, (x, y, delta)
    err = max(err, delta)


def parts(k):
    sx, sy, sz = np.sin(k)
    cx, cy, cz = np.cos(k)
    u = np.array([sx*cy*cz, cx*sy*cz, cx*cy*sz])
    v = np.array([cx*sy*sz, -sx*cy*sz, sx*sy*cz])
    return cx*cy*cz, -sx*sy*sz, u, v


def quat(a, u):
    return a*I + 1j*np.einsum('i,ijk->jk', u, P)


def check(k, f):
    a, c, u, v = parts(k)
    A, B = quat(a, u), quat(c, v)
    U = np.block([[A, B], [-B, -A]])
    X, Y, Z = [np.cos(q)*I + 1j*np.sin(q)*p for q, p in zip(k, P)]
    near(H @ U @ H, np.block([[O, X@Y@Z], [Z@Y@X, O]]))
    near(u@v, -a*c)
    h = c*c + v@v
    G = (u@u)*(v@v) - a*a*c*c
    F = (u@u)*h*h
    adj = np.array([[v@v, a*c], [a*c, u@u]])
    m = np.array([-2*a*c, v@v-c*c])
    n = np.column_stack([u, v]) @ adj @ m
    near(m @ adj @ m + 4*c*c*G, F)
    den = 1 + F*f*f
    r = 8*c*c*G*f*f/den
    d = 4*c*(f*f*n + f*np.cross(u, v))/den
    near(u@d, -a*r)
    near(2*c*(v@d), (v@v-c*c)*r)
    near(d@d, 2*r-r*r)
    near((2*c*(np.cross(u, v)@d))**2, 8*c*c*G*r - F*r*r)
    D = quat(1-r, d)
    V = U @ np.block([[I, O], [O, D]])
    near(V.conj().T @ V, np.eye(4))
    near((V@V+(V@V).conj().T)/2, np.prod(np.cos(2*k))*np.eye(4))
    near(V[:, :2], U[:, :2])
    near(np.linalg.norm(np.kron(V@V-U@U, I) @ g)**2, 2*h*r)
    if f == 0 or c == 0:
        near(D, I)
    return np.linalg.norm(D-I, ord=2), 2*h*r


for _ in range(500):
    k = rng.uniform(-np.pi, np.pi, 3)
    for j in (0, 2, 5):
        check(k, np.sin(2*k[0])**j)
    q = k.copy()
    q[rng.integers(3)] = 0.
    check(q, rng.normal())
    x = np.arange(16)*np.pi/8
    y, z = k[1:]
    sy, sz = np.sin([y, z])
    cy, cz = np.cos([y, z])
    b = cy**2*sz**2+sy**2*cz**2
    samples = []
    for t in x:
        a, c, u, v = parts([t, y, z])
        samples.append([u@u, c*c+v@v])
    near(np.exp(-2j*x)@np.asarray(samples)/len(x), np.array([b-cy**2*cz**2, -b])/4)
print("1500 analytic completions, 500 plane checks, 500 leading coefficient pairs.")
distance, defect = check(np.full(3, np.pi/4), 1.)
near(distance, np.sqrt(8/35))
near(defect, 4/35)
print(f"At the mixed twist, norm of D-I = {distance:.9f}, squared two-step mismatch = {defect:.9f}.")
print(f"Largest absolute check error = {err:.2e}")
