"""R201. Tests in null coordinates (x, w1, w2, y). All events synthetic."""
import numpy as np
from math import log

N = np.array([0., 0., 0., 2.])
I = np.eye(4)

def frame(s, d1=0., d2=0.):
    return np.array([[s, 0, 0, 0], [d1, 1, 0, 0], [d2, 0, 1, 0],
                     [(d1*d1+d2*d2)/s, 2*d1/s, 2*d2/s, 1/s]])

def square(u):
    return u[0]*u[-1] - u[1:3]@u[1:3]

def shell(u, b):
    if b == 1:
        return u[0]*u-log(u[0])*N
    return u[0]**b*(u+(b/(1-b))/u[0]*N)

def unit(q, w):
    return np.r_[q, w, (1+w@w)/q]

def split(p, axis):
    # Divide a timelike sum between two distinct rays.
    q = p[0]/2
    a = np.sqrt(square(p))/2*axis
    return np.stack([np.r_[q, w, (w@w)/q] for w in
                     [p[1:3]/2+a, p[1:3]/2-a]], axis=1)

def close(a, b):
    assert np.max(np.abs(a-b)) < 2.e-10, (a, b)

s = 1.7
L1, L2, D = frame(1, 1, 0), frame(1, 0, 1), frame(s)
rng = np.random.default_rng(201)
for b in [-.85, -.5, 0., .25, .85]:
    for _ in range(50):
        u, v = [unit(rng.uniform(.5, 2), rng.normal(size=2)) for j in range(2)]
        P = shell(u, b)+shell(v, b)
        a = rng.normal(size=2)
        rays = split(P, a/np.linalg.norm(a))
        close(rays.sum(axis=1), P)
        for k in rays.T:
            close(square(k), 0.)
        f = np.linalg.det(np.column_stack([rays, N, u]))
        assert abs(f) > 1.e-6
        # An offset must satisfy both translation constraints and one dilation.
        Q = I-rays@np.linalg.pinv(rays)
        tests = [Q@(np.linalg.inv(L)-L[0, 0]**b*I) for L in [L1,L2,D]]
        assert np.linalg.matrix_rank(np.vstack(tests[:2]), tol=1.e-9)==3
        assert np.linalg.matrix_rank(np.vstack(tests), tol=1.e-9)==4
        C = rng.normal(size=4)
        for L in (L1, L2, D):
            l = L[0, 0]
            got = (shell(L@u, b)+C)+(shell(L@v, b)-C)
            close(got, l**b*L@rays.sum(axis=1))
            close(Q@np.linalg.solve(L, got), np.zeros(4))
            close(shell(L@u, 1), l*L@shell(u, 1)-log(l)*N)
print("250 synthetic annihilations, 5 exponents, opposite offsets arbitrary.")
print("Offset-sum constraints: rank 3 after two translations, 4 with one dilation.")

u = unit(1., np.array([.5, 0.]))
v = unit(1., np.array([-.5, 0.]))
for b, c in [(.2,.6), (.5,.5001), (1.,1.)]:
    P = shell(u,b)+shell(v,c)
    R = split(P,np.array([0.,1.]))
    Q = I-R@np.linalg.pinv(R)
    got = Q@np.linalg.solve(D, shell(D@u,b)+shell(D@v,c))
    if b==c:
        close(got, -2*s*log(s)*Q@N)
    else:
        close(got[1], .5*(s**b-s**c))
    assert np.linalg.norm(got)>1.e-5
print("Mismatches 0.4 and 0.0001 detected. Endpoint logarithmic obstruction checked.")

# Degenerate annihilation. Both summands timelike in one photon plane.
u = unit(1., np.zeros(2))
for L in (I,L1,L2,D):
    pulled = np.linalg.solve(L, shell(L@u,-.2)+shell(L@u,.6))
    close(pulled[1:3], np.zeros(2))
    assert min(pulled[0], pulled[-1])>0
print("Degenerate photon plane admits unequal exponents -0.2 and 0.6.")

# A finite dilation test. False match of the first moment alone.
w = .37
a, c = -.36, .71
z = w*s**a+(1-w)*s**c
gap = w*s**(2*a)+(1-w)*s**(2*c)-z*z
close(gap, w*(1-w)*(s**a-s**c)**2)
assert gap>.01
print(f"Two products, one scale matches, second-moment residual {gap:.6f}.")

# Species e-, e+, p, pbar, H, Hbar
rows = np.array([[1,1,0,0,0,0], [1,1,-1,-1,0,0], [1,0,1,0,-1,0], [0,1,0,1,0,-1]])
basis = np.array([[1,-1,0,0,1,-1], [0,0,1,-1,1,-1]]).T
assert np.linalg.matrix_rank(rows)==4 and np.linalg.matrix_rank(basis)==2
assert not (rows@basis).any()
print("Six species, four independent rows, two free four-vectors.")

# The cone constraint is stronger than future time components alone.
values = []
for b in [-.75,0.,.75]:
    # Opposite small time shifts. Rest energy c/(1-b) > 0.1.
    assert 1/(1-b)>.1
    t = 14.
    X = shell(unit(np.exp(-t), np.zeros(2)), b)
    assert X[0]-.1 < 0
    values.append(X[0]-.1)
print("Downshifted null components:", *(f"{x:.6f}" for x in values))
print("PASS")
