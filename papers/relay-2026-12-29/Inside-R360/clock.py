"""R360. Synthetic probability and phase tables, no experimental observations."""
import numpy as np
from math import cos, pi


def near(a, b):
    assert np.max(np.abs(np.asarray(a)-b)) < 3e-9


def degree_vector():
    # Start with a tetrahedron. Subdivide four triangular faces.
    faces = [(0,1,2), (0,2,3), (0,3,1), (1,3,2)]
    for i, target in enumerate([(0,1,2), (0,1,4), (1,4,5), (1,5,6)], 4):
        a,b,c = next(t for t in faces if set(t)==set(target))
        faces.remove((a,b,c))
        faces += [(a,b,i), (b,c,i), (c,a,i)]
    degree = np.bincount(np.array(faces).flatten()).astype(float)
    near(sum(6-degree), 12)
    return degree


def marked(K, v, log_bias, q):
    states = v[None, :] + q*np.eye(len(v))
    lw = log_bias - .5*np.sum((states@K)*states, axis=1)
    p = np.exp(lw-lw.max())
    return p/p.sum()


rng = np.random.default_rng(4360)
d = degree_vector()
n = len(d)
P = np.eye(n)-np.ones((n,n))/n
u = P@d
null = P-np.outer(u,u)/(u@u)
near(null@d, 0)
H, Q = .31, .6
for case in range(120):
    R = rng.normal(size=(n,n))
    K = P if case%2 == 0 else P@(R@R.T/n)@P
    i, j = np.argmax(K@d), np.argmin(K@d)
    e = rng.uniform(-.7, .5, size=n)
    s = (-.21, 0., .21, rng.uniform(-.35,.35))[case%4]
    ds = []
    for h in (0., H, 2*H):
        base = rng.uniform(-1, 1, size=n)
        control = 1.-e+h*d
        assert min(control)>0.
        v = e-s*d+control
        ell = []
        for q in (0., Q, 2*Q, 3*Q):
            p = marked(K, v, base, q)
            ell.append(np.log(p[i]/p[j]))
            # A degree-dependent energy offset can erase the change.
            near(marked(K, e+.42*d-(s+.42)*d+control, base, q), p)
            near(marked(null, v, base, q), marked(null, v+.42*d, base, q))
            # A bias changing with q can mimic the entire subtraction.
            near(marked(K, v+.42*d, base+.42*q*K@d, q), p)
        a,b,c,t = ell
        near(t-3*c+3*b-a, 0.)
        ds.append((3*a-4*b+c)/(2*Q))
    near(ds[2]-2*ds[1]+ds[0], 0.)
    estimate = -H*ds[0]/(ds[1]-ds[0])
    near(estimate, s)
print("Triangulated sphere degrees", *d.astype(int))
print("120 subtractions recovered, equal and unequal clock variances")
print("1440 tests each of null profile, compensating shift and probe-dependent bias")

for _ in range(500):
    y = rng.permutation(d)
    f,g = rng.normal(size=(2,n))@P
    s = rng.uniform(-3.,3.)
    phase = s*np.array([d,y])@np.array([f,g]).T
    phase += rng.normal(size=(2,1))+rng.normal(size=(1,2))
    psi = np.exp(1j*phase)/2
    phi = np.angle(np.exp(1j*s*((d-y)@(f-g))))
    near(np.exp(1j*(phase[0,0]-phase[0,1]-phase[1,0]+phase[1,1])), np.exp(1j*phi))
    near(np.linalg.svd(psi, compute_uv=False)[0], cos(abs(phi)/4))
    near(abs(psi)**2, .25)
    zz = np.outer([1,-1],[1,-1])
    residual = psi*np.exp(-1j*phi*zz/4)
    near(np.linalg.det(residual), 0.)
print("500 coherent comparisons. Equal label probabilities at all phases")
