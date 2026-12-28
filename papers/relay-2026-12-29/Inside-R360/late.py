"""Run with Python 3 and NumPy. All examples here use constructed states."""
from fractions import Fraction as Q
from math import acos, asin, sin, cos, sqrt, exp, pi
import numpy as np

rng = np.random.default_rng(360)
sv = lambda a: np.linalg.svd(a, compute_uv=False)
norm = np.linalg.norm


def near(a, b, tol=2e-10):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b))) < tol, (a, b)


def interval(C, h):
    if h <= 0 or abs(C).max() > h:
        return None
    a, b = C/h
    d = np.sqrt(np.maximum(0, (1-a*a)*(1-b*b)))
    lo, hi = (a*b-d).max(), (a*b+d).min()
    return (lo+hi)/2 if lo <= hi else None


def factors(C):
    """Two unit row vectors and shortest compatible column list."""
    lo, hi = 0., norm(C, axis=0).max()+1e-13
    if not np.any(C):
        return 0., np.eye(2), np.zeros((C.shape[1], 2))
    for _ in range(65):
        mid = (lo+hi)/2
        if interval(C, mid) is None:
            lo = mid
        else:
            hi = mid
    e = interval(C, hi)
    s = sqrt(max(0, 1-e*e))
    U = np.array([[1, 0], [e, s]])
    V = np.column_stack([C[0], (C[1]-e*C[0])/s if s else np.zeros(C.shape[1])])
    near(U@V.T, C)
    near(norm(V, axis=1).max(), hi, 2e-8)
    return hi, U, V


X = np.array([[0., 1], [1, 0]])
Y = np.array([[0., -1j], [1j, 0]])


def build(C):
    h, U, V = factors(C)
    if h == 0 or h > 1 + 1e-12:
        return h
    angle = asin(min(h, 1))/2
    psi = np.array([cos(angle), 0., 0., sin(angle)])
    for i, (x, y) in enumerate(U):
        A = x*X+y*Y
        for j, (z, t) in enumerate(V/h):
            B = z*X-t*Y
            assert max(sv(A)[0], sv(B)[0]) < 1+2e-8
            for a in (-1, 1):
                for b in (-1, 1):
                    test = psi@np.kron(np.eye(2)+a*A, np.eye(2)+b*B)@psi/4
                    near(test, (1+a*b*C[i, j])/4)
    return h

for _ in range(500):
    P = rng.dirichlet(np.ones(4)).reshape(2, 2)
    T = np.sqrt(P)
    alpha = acos(min(1, sv(T)[0]))
    near(alpha, asin(min(1, 2*abs(np.linalg.det(T))))/2)
    assert sin(2*alpha)+1e-10 >= 4*abs(np.linalg.det(P))
p = 1/(8*sqrt(3))
replaced = np.array([[5/16-p, 3/16], [3/16, 5/16+p]])
near(np.linalg.det(replaced), 11/192)
print("500 early tables. R359 table alone %.9f rad" % acos(sv(np.sqrt(replaced))[0]))

signs = np.array([[1., 1], [1, -1]])
for q in np.linspace(0, 1, 51):
    near(build(q*signs), q*sqrt(2))
    near(build(q*np.ones((2, 4))), q)
    near(build(q*np.array([[1., -1], [-1, 1]])), q)
for _ in range(80):
    build(rng.uniform(-.68, .68, size=(2, 5)))
near(build(signs/sqrt(2)), 1)
print("234 two-row cases. Threshold costs %.9f and %.9f" % (pi/8, pi/4))

for d in (2, 3, 4, 6, 8, 12):
    for _ in range(100):
        angle = rng.uniform(0, pi/4)
        s = np.sqrt(rng.dirichlet(np.ones(d-1))) * sin(angle)
        s = np.r_[cos(angle), s]
        k = sin(2*angle)
        G = []
        for i in range(4):
            U = np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            A = (U*rng.choice([-1, 1], d)) @ U.conj().T
            if i >= 2:
                A = A.T
            m = np.real(np.diag(A)@(s*s))
            F = s@(abs(A)**2)@s
            assert F-m*m <= k-k*m*m/(1+k)+2e-12
            G.append(np.sqrt(np.outer(s, s))*(A-m*np.eye(d)))
        C = np.array([[np.trace(a@b).real for b in G[2:]] for a in G[:2]])
        assert abs(np.sum(C*signs)) <= 2*sqrt(2)*k+2e-12
print("2400 biased Gram bounds and 600 covariance CHSH tests")
assert 24*exp(-9)<.003
print("80000 proposed launches, union bound %.9f" % (24*exp(-9)))

q = Q(7, 10)
c0, t0 = Q(12, 13), Q(5, 13)
k0, g = 2*c0*t0, c0*c0-t0*t0
L = 1-q*q/k0
assert 0 < L < g
r0 = c0*(g-L)/(g+L)
delta = t0*t0-r0*r0
assert 0 < delta < min(g, r0*r0)
P = 2*c0*r0*(1-(delta/g)**2)*(1-delta/(r0*r0))
assert P > Q(5635, 10000) and 0 < 3*(k0-P) < Q(44, 100) < q
print("Rational check r0 %.9f P %.9f residual %.9f" % (r0, P, 3*(k0-P)))
q = float(q)
r = sqrt((1+q-sqrt(1+2*q-3*q*q))/8)
c = sqrt(1-3*r*r)
shifts = [np.eye(4)[np.arange(4)^j] for j in range(1,4)]
psi = np.diag([c, r, r, r]).flatten()
for i, A in enumerate(shifts):
    near(A@A, np.eye(4))
    near(psi@np.kron(A, np.eye(4))@psi, 0.)
    for j, B in enumerate(shifts):
        near(psi@np.kron(A, B)@psi, (i==j)*q)
print("Two rows %.9f. Initial exclusion %.9f. Four levels %.9f" % (asin(q)/2, acos(c0), acos(c)))

# Full three-level reflections in addition to qutrit.py's rational bounds.
c = 2221/2500
sm, gap = sqrt(17/40), sqrt(17/40-4*7/120)
A, B = (sm+gap)/2, (sm-gap)/2
a, b = 7/20, 9/25
for _ in range(60):
    s = (a+b)/2
    r = sqrt(1-c*c-s*s)
    w = B/s
    z = (A-r*(1-w))/(c-r)
    v = 1-z-w
    if c*c*z+r*r*v+s*s*w > .5:
        a = s
    else:
        b = s
assert min(z,v,w)>0
psi = np.diag([c,r,s]).flatten()
R = []
for j in range(3):
    u = np.array([sqrt(z),sqrt(v),sqrt(w)*np.exp(2j*np.pi*j/3)])
    J = np.eye(3)-2*np.outer(u,u.conj())
    near(J@J, np.eye(3))
    near(psi@np.kron(J,np.eye(3))@psi, 0.)
    near(psi@np.kron(np.eye(3),J.conj())@psi, 0.)
    R.append(J)
for i, J in enumerate(R):
    for j, T in enumerate(R):
        for m in [-1,1]:
            for n in [-1,1]:
                p = psi@np.kron(np.eye(3)+m*J,np.eye(3)+n*T.conj())@psi/4
                near(p, (1+m*n*.7*(i==j))/4)
print("All 36 qutrit probabilities checked. Angle %.10f, lower exclusion %.10f" %
      (acos(c), acos(sqrt(30/37))))
