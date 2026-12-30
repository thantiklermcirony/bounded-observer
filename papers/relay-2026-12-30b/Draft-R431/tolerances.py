"""Direct eight-dimensional matrices and independent noisy coefficient tests."""
from functools import reduce
import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
eye = np.eye(3)
def op(i, a):
    return reduce(np.kron, [a if i == j else I for j in range(3)])

xx, yy, zz = [[op(i, a) for i in range(3)] for a in (X, Y, Z)]
single = xx + yy + zz
def comm(h, a):
    return 1j * (h @ a - a @ h)

def block(h):
    first = [comm(h, a) for a in single]
    return np.array([np.vdot(b, a)/8 for a in first for b in single+first])

def model(lam):
    r = np.sqrt(1-lam**2/4)
    a = np.sqrt(2/(1+r*r))
    return a*sum((xx[i]+r*yy[i]) @ (xx[(i+1)%3]-r*yy[(i+1)%3])
                 for i in range(3)) + lam*reduce(np.matmul, yy)

h0 = model(0)
v = reduce(np.matmul, yy)
# Exactly one insertion of the derivative of H at zero.
c = 0
for i in range(3):
    z = zz[0]
    for j in range(3):
        z = comm(v if i == j else h0, z)
    c += np.vdot(xx[0], z)/8
assert c == 32
print("Linear coefficient in d^3/dt^3 from Z1 to X1:", int(c.real))
print("lambda   endpoint error   singular-axis error   total error")
for lam in [0.4, 0.2, 0.1, 0.05, 0.025]:
    h = model(lam)
    np.testing.assert_allclose(block(h), block(h0), atol=3e-13)
    np.testing.assert_allclose(block(model(-lam)), block(h), atol=3e-13)
    t = np.sqrt(2)
    r = np.sqrt(1-lam*lam/4)
    s = (1+r)/np.sqrt(1+r*r)
    for i in range(3):
        j = (i+1)%3
        l = (xx[i]+yy[i])/t
        u = (xx[j]-yy[j])/t
        for p in [xx[i]@u, l@xx[j]]:
            for candidate in [h, model(-lam)]:
                assert abs(np.vdot(p, candidate)/8-s)<1e-13
        d = 2-(np.vdot(l@u, h)/8).real
    e = np.linalg.norm(h-h0)/np.sqrt(8)
    assert e >= lam-1e-12 and e*e <= 24*d+1e-13
    print(f"{lam:6.3f}   {t-s:.7e}    {d:.7e}         {e:.7e}")

def cof(m):
    return np.cross(m[[1, 2, 0]], m[[2, 0, 1]])

def norm(x):
    return np.linalg.norm(x)

rng = np.random.default_rng(431)
def unit():
    x = rng.normal(size=3)
    return x/norm(x)

def budget(ms):
    return sum(m@m.T for m in ms)

def endpoint(j, ms, x):
    y = j.T@x
    a = norm(y)
    y /= a
    b = max(0, np.linalg.eigvalsh(budget(ms)-j@j.T)[-1])
    delta = abs(x@ms[0]@y-a)
    return b, np.sqrt(b+2*a*delta), y, a

for k in range(600):
    rank = k%3+1
    j = rng.normal(size=(3, rank))@rng.normal(size=(rank, 3))
    ms = rng.normal(size=(5, 3, 3))*10**rng.uniform(-4, -0.4)
    ms[0] += j
    x, z = unit(), unit()
    b, xi, y, a = endpoint(j, ms, x)
    d, xj, _, _ = endpoint(j.T, ms.transpose(0, 2, 1), z)
    omega = norm(sum(cof(m) for m in ms)-cof(j))
    L = np.sqrt(2)*(omega+xi*np.sqrt(norm(j)**2+3*b))/a
    E = np.hypot(L, (xj+L)/abs(y@z))
    diff = ms.copy()
    diff[0] -= j
    assert norm(diff[0]) <= E+1e-11
    assert norm(diff)**2 <= 3*(b+d)+4*norm(j)*E+1e-11
    u, s, vh = np.linalg.svd(j)
    eta = abs(np.diag(u.T@diff[0]@vh.T))
    assert norm(diff)**2 <= 3*(b+d)+4*s@eta+1e-11
print("600 noisy two-end and singular-axis checks on proposed links of ranks 1 to 3.")
print("Synthetic tests only. No measured physical data.")
