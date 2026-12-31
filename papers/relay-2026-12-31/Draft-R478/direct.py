"""R478. Four exact steps and direct matrix checks. NumPy, no external inputs."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from fractions import Fraction as F
from functools import reduce
import numpy as np

def k(*ops):
    return reduce(np.kron, ops)

I = np.eye(2)
X = I[::-1]
Z = np.diag([1., -1.])
Y = 1j * X @ Z
zero, one = I
v = np.array([2, 1, 1, 1, 1]) / np.sqrt(8)
c, s = 2 / 3, np.sqrt(5) / 3

def physical(sigma):
    # Full register order [route, spin1, spin2, vertex, a, b].
    gamma = [k(Y, X), k(Y, Y), k(Z, I), k(Y, Z)]
    chirality = reduce(np.matmul, gamma)
    assert np.allclose(chirality, k(X, I))
    assert np.allclose(-1j*chirality @ gamma[3], k(Z, Z))
    i4, i8, i32, i160 = (np.eye(n) for n in (4, 8, 32, 160))
    T = [k(X, X, I), k(X, I, X), i8, k(np.diag([c+1j*s, c+1j*s*sigma]), I, I)]
    C = k(chirality, i8)
    S = np.zeros((160, 160), complex)
    S[:32, :32] = C
    for j, (g, t) in enumerate(zip(gamma, T), 1):
        d = (k(i4+g, t) + k(i4-g, t.conj().T))/2
        S[32*j:32*j+32, 32*j:32*j+32] = -C @ d
    R = k(2*np.outer(v, v)-np.eye(5), i32)
    W = (i160 - 1j*R) @ (i160 + 1j*S)/2
    assert np.max(abs(W.conj().T @ W - i160)) < 1.e-13
    return W

def short(source, r):
    # Route, spin1, vertex, a, b, sqrt(5) power, i power. Positive spin2.
    # Every coefficient is a Python integer. Normalization 4*24**tick.
    u = np.array([2, 1, 1, 1, 1], dtype=object)
    x = np.zeros((5, 2, 2, 2, 2, 2, 2), dtype=object)
    x[:, 0, 0, 0, 0, 0, 0] = u
    x[:, 1, 0, 0, 0, 0, 1] = r*u
    U = u.reshape(5, 1, 1, 1, 1, 1, 1)
    def imag(d):
        return np.stack([-d[..., 1], d[..., 0]], axis=-1)
    def root(d):
        return np.stack([5*d[..., 1, :], d[..., 0, :]], axis=-2)
    def dot(a, b):
        return np.array([(a[..., 0]*b[..., 0]+5*a[..., 1]*b[..., 1]).sum(),
                         (a[..., 0]*b[..., 1]+a[..., 1]*b[..., 0]).sum()], dtype=object)
    def events(d, t):
        # Each row stores the rational and sqrt(5) coefficients.
        den = 16*24**(2*t)
        re, im = d.reshape(-1, 4, 2, 2).transpose(3, 1, 0, 2)
        p = np.stack([dot(x, x)+dot(y, y) for x, y in zip(re, im)])
        assert tuple(p.sum(axis=0)) == (den, 0)
        def phase(i, j):
            return dot(im[i], re[j])-dot(re[i], im[j])
        assert tuple(phase(1, 2)) == (0, 0)
        xy = np.array([den//2, 0], dtype=object)-phase(0, 3)+phase(1, 2)
        return np.vstack((p, xy))/F(den)
    yield events(x, 0)
    for t in range(1, 5):
        # y = 3 S x
        y = -3*x[:, ::-1].copy()
        y[0] *= -1
        y[1] = -3*x[1, ::-1, ::-1, ::-1]
        y[2] = -3*x[2, ::-1, ::-1, :, ::-1]
        for z, label in enumerate((1, source)):
            for h in (0, 1):
                y[4, h, z] = -2*x[4, 1-h, z] + label*(-1)**h*root(x[4, h, z])
        y = 3*x + imag(y)
        x = 4*y - imag(U*(U*y).sum(axis=0)-4*y)
        yield events(x, t)


def parity_moments():
    # Sum over the two square-root signs exactly.
    def powers(x):
        den = (192-x)**2-256*x
        return [512*(192-x)/den, 8192*x/den, x*512*(192-x)/den]
    lead = [(0,0,F(5)),(1,0,F(-1,4)),(0,1,F(-1,4)),(1,1,F(-1,32))]
    a = xy = F(0)
    z = F(6)
    for x in (F(2,3), F(58,3)):
        l,m = powers(x), powers(z)
        w = 5/(4*96**2*x*z)
        a += w*((64+x)*l[0]-16*l[1]+(64+z)*m[0]-16*m[1])/2
        xy += w*(4*64+sum(c*d*l[i+k]*m[j+h] for i,j,c in lead for k,h,d in lead))
    x, z = F(2,3), F(58,3)
    l, m = powers(x), powers(z)
    zz = 5*((64+x)*l[0]-16*l[1]+(64+z)*m[0]-16*m[1])/(8*48**2*x*z)
    return a, xy, zz

def parity_check(ticks):
    def terms(lam):
        theta = np.arccos((8+lam)/16)
        return np.cos(theta*ticks), np.sin(theta*ticks)/np.sin(theta)
    a = xy = 0
    for h in [-1,1]:
        for l in [-1,1]:
            for n in [-1,1]:
                lam = l*np.sqrt(10 - 28*h/3)
                mu = n*np.sqrt(6)
                w = -h*np.sqrt(5)/(96*lam*mu)
                v, y = terms(lam)
                u, z = terms(mu)
                a += w*((mu-8)*v*z+(8-lam)*y*u)/2
                xy += w*(8*v*u+(5-(lam+mu)/4-lam*mu/32)*y*z)
    zz=0
    for l in [-1,1]:
        for n in [-1,1]:
            lam = l*np.sqrt(2/3)
            mu = n*np.sqrt(58/3)
            w = -np.sqrt(5)/(48*lam*mu)
            v, y = terms(lam)
            u, z = terms(mu)
            zz += w*((mu-8)*v*z+(8-lam)*y*u)/2
    return a, xy, zz

def early(source):
    runs = np.array([list(short(source, r)) for r in (1, -1)])
    d = runs[0]-runs[1]
    assert not d[:3].any() and not d[..., 0].any()
    if source == -1:
        assert not d.any()
        assert tuple(runs[0, 3, 0]) == (F(3539, 4096), 0)
    else:
        assert tuple(runs[0, 3, 0]) == (F(63737, 73728), F(-7, 9216))
        assert tuple(d[3, :, 1]) == (F(-7, 4608), F(7, 9216), F(7, 9216), 0, F(-7, 9216))
        assert tuple(d[4, :, 1]) == (0, 0, 0, 0, F(-5453, 1179648))
    for t in (3, 4):
        print(source, t, *d[t, :, 1])
    return runs.astype(float) @ np.array([1, np.sqrt(5)])

def direct(source, ticks, exact):
    W = physical(source)
    spin = [np.array([1, 1j*j])/np.sqrt(2) for j in (1, -1)]
    y = np.stack([k(v, q, s2, zero, zero, zero) for s2 in (zero, one) for q in spin], axis=1)
    out = np.empty((len(ticks), 4, 4, 4), complex)
    for t in ticks:
        # Four launched states, each state indexed by display and carrier.
        psi = y.reshape(40, 4, 4).transpose(2, 1, 0)
        out[t] = psi @ psi.conj().transpose(0, 2, 1)
        y = W @ y
    assert np.max(abs(out.trace(axis1=2, axis2=3)-1)) < 1.e-9
    assert np.max(abs(out[:, 2:] - out[:, 1::-1])) < 1.e-9
    xy = (np.eye(4)+k(X, Y))/2
    for j in (0, 1):
        for t in range(5):
            rho = out[t, j]
            p = np.r_[np.diag(rho), (xy @ rho).trace()]
            assert np.max(abs(p-exact[j, t])) < 1.e-13
    return out[:, 0]-out[:, 1]

def report():
    print("source tick exact contrasts / sqrt(5) for ++ +- -+ -- XY+")
    ticks = np.arange(8192)
    d = direct(1, ticks, early(1))
    negative = direct(-1, ticks, early(-1))
    assert np.max(abs(negative)) < 1.e-9
    a, xy, zz = parity_check(ticks)
    # Every entry of the exact sector formula tested against physical amplitudes.
    bell = np.array([[1,0,0,1], [1,0,0,-1], [0,1,1,0], [0,1,-1,0]])/np.sqrt(2)
    expected = np.zeros_like(d)
    expected[:, 0, 0] = zz
    expected[:, 2, 2] = -zz
    expected[:, 0, 1] = a+1j*xy
    expected[:, 1, 0] = a-1j*xy
    assert np.max(abs(bell @ d @ bell.T-expected)) < 1.e-9
    print("source +, limiting second moments and equal-prior pair accuracy")
    b, q, p = parity_moments()
    assert b+p/4 == F(61481285, 7623424416)
    assert q > b and 2*q > p
    r = 2*q/(4*q-p)
    assert F(1, 2) < r < 1
    print("rotated sin(theta)^2", r)
    h = float(r)
    N = np.sqrt(1-h)*X+np.sqrt(h)*Y
    A = (np.eye(4)+k(N, N))/2
    rotated = (d @ A).trace(axis1=1, axis2=2).real
    assert np.max(abs(rotated-(-h*zz+2*np.sqrt(h*(1-h))*xy))) < 1.e-9
    for title, moment in (("++", b+p/4), ("one", b), ("ZZ", p),
                          ("XY", q), ("rotated", 4*q*q/(4*q-p))):
        print(title, moment, "%.10f" % (F(1, 2)+moment/4))
    print("tick    D(++) D(one) D(ZZ) D(XY) D(rotated) for source +")
    for t in (3, 4, 10, 20, 75, 844, 1626, 2047, 3274, 5512):
        row = [d[t, 0, 0].real, a[t], zz[t], xy[t], rotated[t]]
        print("%5d" % t, *("% .8f" % (x if abs(x) > 1.e-12 else 0.) for x in row))
    print("Both physical spin sectors, direct display matrices, ticks 0..8191 pass at 1e-9")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    report()
