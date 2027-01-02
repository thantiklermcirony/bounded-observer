"""R578 coherent stability. Python 3 and NumPy, assertions enabled."""
from math import gamma, pi
import numpy as np

if not __debug__:
    raise RuntimeError('Enable assertions')
rng = np.random.default_rng(57841)
I = np.eye(2, dtype=complex)
Id = np.eye(4, dtype=complex)
X, Y, Z = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
P, Q = Id[:, :2], Id[:, 2:]
T = np.kron(Z, I)


def adj(m):
    return m.conj().T


def err(m):
    return np.linalg.norm(m, 'fro') / np.sqrt(2)


def near(a, b):
    assert np.max(abs(a-b)) < 2e-12, (a, b)


def walk(k):
    x, y, z = [np.cos(t)*I + 1j*np.sin(t)*s for t, s in zip(k, [X, Y, Z])]
    A = (x@y@z+z@y@x)/2
    B = (z@y@x-x@y@z)/2
    return np.block([[A, B], [-B, -A]])


def coupling(k):
    p, q, r = np.sin(k)**2
    return p*q+p*r+q*r-2*p*q*r


# Check the weighted column inequality including unconstrained competitors.
for _ in range(500):
    k = rng.uniform(-pi, pi, 3)
    h = coupling(k)
    U = walk(k)
    V = np.linalg.qr(rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4)))[0]
    L = V-U
    e1, e2 = err(L@P), err((V@V-U@U)@P)
    near(adj(P)@adj(U)@Q@adj(Q)@U@P, h*I)
    assert np.sqrt(h)*err(L@Q) <= (1+np.sqrt(1-h))*e1+e2+1e-13
print('500 weighted-column checks passed.')

# Test the interpolating extremizers including both endpoints.
for _ in range(400):
    k = rng.uniform(-0.5, 0.5, 3) + pi*rng.integers(2, size=3)
    h = coupling(k)
    U = walk(k)
    K = (U+adj(U))/2
    a = np.prod(np.cos(k))
    c = -np.prod(np.sin(k))
    for s in (0., 1., rng.random()):
        rho = np.sqrt(a*a+s*s*(h-c*c))
        G = np.sign(a)*((1-s)*a*T+s*K)/rho
        near(G@G, Id)
        V = U@G
        near(err(V-U)**2, 4.)
        near(err((V-U)@P)**2, 2*(1-abs(a)/rho))
        near(err((V@V-U@U)@P)**2, 4*(1-s)**2*h*(a/rho)**2)
        frame = (Id-G)@Q / np.sqrt(2*(1+abs(a)/rho))
        near(adj(frame)@frame, I)
        eig, basis = np.linalg.eigh(frame@Z@adj(frame))
        near((basis*np.exp(1j*pi*eig))@adj(basis), G)
print('1200 interpolation, square and exponential checks passed.')

# Deterministic quadrature. Order the folded angles x >= y >= z.
# Integrate z analytically and stretch the two outer coordinates.
nodes, weights = np.polynomial.legendre.leggauss(288)
nodes, weights = (nodes+1)/2, weights/2


def volume(t):
    scale = t**.25
    split = np.arctan(np.arcsin(scale)/scale)
    end = np.arctan((pi/2)/scale)
    F, J = 0., 0.
    for lo, hi in ((0., split), (split, end)):
        u = lo + (hi-lo)*nodes[:, None]
        x = scale*np.tan(u)
        wx = weights[:, None]*(hi-lo)*scale/np.cos(u)**2
        p = np.sin(x)**2
        ymax = np.minimum(x, np.arcsin(np.minimum(1., np.sqrt(t/p))))
        y = ymax*nodes
        w = wx*ymax*weights
        q = np.sin(y)**2
        r = p+q-2*p*q
        z = np.minimum(y, np.arcsin(np.sqrt(np.clip((t-p*q)/r, 0., 1.))))
        F += np.sum(w*z)
        sin2int = np.where(z < .04,
                           z**3*(1/3-z**2/15+2*z**4/315-z**6/2835),
                           z/2-np.sin(2*z)/4)
        J += np.sum(w*(p*q*z + r*sin2int))
    norm = 6*(2/pi)**3
    return F*norm, J*norm


C = gamma(.25)**3/(2*pi**3*gamma(1.75))
print(f'C = {C:.9f}')
print('       t       F/(C*t^.75)  J/((3/7)*C*t^1.75)  sharp E^2 / asymptotic')
for t in [1e-4, 1e-8, 1e-12, 1e-16, 1e-20]:
    F, J = volume(t)
    assert F <= 4*t**.75-3*t
    a = F/(C*t**.75)
    b = J/((3/7)*C*t**1.75)
    ratio = 2*F/(2*C*(7*4*J/(12*C))**(3/7))
    print(f'{t:10.1e}      {a:11.7f}        {b:11.7f}             {ratio:11.7f}')
assert max(abs(a-1), abs(b-1), abs(ratio-1)) < .001

# Approximate a nonconstant angle times Z by exact unitary Laurent factors.
k = np.arange(400)*2*pi/400
gaps = []
phi = np.cos(k)
target = np.cos(phi)[:, None, None]*I + 1j*np.sin(phi)[:, None, None]*Z
for n in [2, 8, 32, 128]:
    def step(sign):
        r = phi[:, None, None]*Z + sign*np.sin(k)[:, None, None]*X
        return np.cos(.5/n)*I + 1j*np.sin(.5/n)*r
    D = np.linalg.matrix_power(step(1)@step(-1), n)
    gaps.append(float(np.max(np.linalg.norm(D-target, axis=(1, 2)))))
    assert np.max(abs(D.conj().transpose(0, 2, 1)@D-I)) < 2e-12
assert np.all(np.diff(gaps) < 0.) and gaps[-1] < .004
print('Finite product max sampled Frobenius errors for n = 2, 8, 32, 128')
print(' '.join(f'{x:.7f}' for x in gaps))
