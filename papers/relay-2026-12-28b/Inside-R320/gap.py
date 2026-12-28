"""One massless channel and a fixed transverse mass. Run with python -B gap.py."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

from math import comb
import numpy as np


def check(x, y, tol=5e-10):
    np.testing.assert_allclose(x, y, rtol=0, atol=tol)


def validate(integer, half):
    for filt in (integer, half):
        n = filt[0][1].shape[0]
        check(sum(q for r, q in filt), np.eye(n))
        assert min(np.linalg.eigvalsh(q).min() for r, q in filt) >= -2e-12
    check(moment(integer), moment(half))
    return integer, half


def moment(filt, power=1):
    return sum(q*r**power for r, q in filt)


def parity(d):
    grids = [[], []]
    for i in range(2*d+1):
        x = (i-d)/2
        weight = comb(2*d, i)/2**(2*d-1)
        v = [sum((-1)**a*comb(i, a)*comb(2*d-i, j-a) for a in range(j+1))
             / np.sqrt(comb(2*d, j)) for j in range(d)]
        grids[(i-d) % 2].append((x, weight*np.outer(v, v)))
    return validate(*grids)


def asymmetric(R):
    tail = 3/(32*R*(R+1)*(R-.25))
    right = .25+R*tail
    var = 3/16+R*(R+1)*tail
    law = [(-R, tail), (0, 1-right-tail), (1, right)]
    grids = []
    for sign in (1, -1):
        terms = []
        for x, p in law:
            z = sign*(x-.25)
            col = [1., z/np.sqrt(var)]
            terms.append((.25+z, p*np.outer(col, col)))
        grids.append(terms)
    return validate(*grids)


def coefficient(filters):
    v, h = filters
    d = moment(v)
    return (moment(v, 2)+moment(h, 2)-d@d)[0, 0]-d[0, 0]**2


def symbols(filters, k):
    return [sum(q*np.exp(1j*k*r) for r, q in filt) for filt in filters]


def weak(filters, L, mass):
    k = 2*np.pi/L
    v, h = symbols(filters, k)
    direct = 2-np.sum(abs(v[:, 0])**2)-np.sum(abs(h[:, 0])**2)
    extra = mass**2/(mass**2+4*np.sin(k/2)**2)*np.sum(abs(h[1:, 0])**2)
    return direct+extra


def sample(filters, L, P):
    n = 1+P*np.sqrt(2)*np.cos(2*np.pi*np.arange(L)/L)
    assert min(n) > 0
    def cells(filt, center):
        return sum(np.roll(n, -int(r+center))[:, None, None]*q for r, q in filt)
    return cells(filters[0], 0.), cells(filters[1], .5), 1/np.mean(1/n)


def speed(filters, L, P, mass, bloch=False):
    """Independent cell minimization and positive-frequency Bloch fit."""
    v, h, ref = sample(filters, L, P)
    d = v.shape[1]
    pin = np.eye(d)
    pin[0, 0] = 0
    center = np.tile(np.eye(d)[0], L)
    idx = np.arange(L*d).reshape(L, d)
    def blocks(a):
        mat = np.zeros((L*d, L*d))
        mat[idx[:, :, None], idx[:, None, :]] = a
        return mat
    weight = blocks(h)
    gap = mass**2*blocks(pin@v@pin)
    shift = np.roll(np.eye(L*d), -d, axis=0)
    eye = np.eye(L*d)
    diff = shift-eye
    force = diff.T@(weight@center)
    stiffness = diff.T@weight@diff+gap
    fix = np.outer(center, center)/L
    corrector = -np.linalg.solve(stiffness+fix, force)
    gradient = center+diff@corrector
    sigma = (gradient@weight@gradient+corrector@gap@corrector)/L
    inertia = np.linalg.inv(v)[:, 0, 0].mean()
    result = sigma/inertia
    if bloch:
        root = np.linalg.cholesky(blocks(v))
        def slope(kappa):
            derivative = np.exp(1j*kappa)*shift-eye
            potential = derivative.conj().T@weight@derivative+gap
            eig = np.linalg.eigvalsh(root.T@potential@root)
            assert eig[0] > 0
            return eig[0]/kappa**2
        fit = (4*slope(1/512)-slope(1/256))/3
        check(result, fit, 3e-8)
    return result, ref


def vacuum_pair(L, mass):
    """Axial sum for the two-channel parity family. Both polarizations."""
    V, H = symbols(parity(2), 2*np.pi/L)
    x = np.arange(L//2+1)
    count = np.where((x == 0) | (x == L/2), 1, 2)
    wt = count[:, None]*count
    s = 4*np.sin(np.pi*x/L)**2
    radial = s[:, None]+s
    out = np.zeros((2, 2))
    for i in range(L):
        a, b = 2*np.sin(np.pi*np.array([i, i-1])/L)
        u, v = np.sqrt(a*a+radial), np.sqrt(b*b+radial)
        good = (u*v) > 0
        inv = np.divide(1., u*v, out=np.zeros_like(u), where=good)
        for j, up in enumerate((u, np.sqrt(u*u+mass**2))):
            for l, vp in enumerate((v, np.sqrt(v*v+mass**2))):
                energy = up*vp
                r = np.divide(1., energy, out=np.zeros_like(u), where=good)
                electric = 1-mass**2*j*l*r
                magnetic = u*v*r
                w, h = V[j, l], H[j, l]
                first = electric*w-magnetic*inv*(radial*w+a*b*h)
                second = magnetic*h-electric*inv*(radial*h+a*b*w)
                out[j, l] += np.sum(wt*good*energy/(up+vp)*(abs(first)**2+abs(second)**2))
    return out/(8*L**3)


def vacuum_direct(L, mass):
    """Full real-space oscillator Hessian. No momentum-resolved couplings."""
    v = L**3
    site = np.arange(v).reshape((L,)*3)
    eye = np.eye(v)
    x, y, z = [eye[np.roll(site, -1, axis=i).ravel()]-eye for i in range(3)]
    zero = np.zeros_like(x)
    curl = np.block([[zero, -z, y], [z, zero, -x], [-y, x, zero]])
    _, freq, vt = np.linalg.svd(curl)
    size = 2*(v-1)
    freq = freq[:size]
    w = vt[:size].T
    field = curl@w
    flat = np.r_[freq, np.sqrt(freq**2+mass**2)]
    vi, hi, _ = sample(parity(2), L, 1/2)
    vi, hi = [np.repeat(2*(q-np.eye(2)), L*L, axis=0) for q in (vi, hi)]
    def project(base, coeff):
        return np.block([[base.T@(coeff[:, i, j, None]*base) for j in range(2)]
                         for i in range(2)])
    t1 = project(w, np.vstack((hi, vi, vi)))
    k1 = project(field, np.vstack((vi, hi, hi)))
    k1[size:, size:] += mass**2*t1[size:, size:]
    s1 = (t1*flat[None, :]**2+k1)/(flat[:, None]+flat[None, :])
    diag = np.einsum("ij,ji->i", t1, k1)-np.einsum("ij,ji->i", s1, s1)
    return -np.sum(diag/flat)/(4*v)


def vacuum_limit(mass):
    """Midpoint integral for the mixed loss divided by k squared."""
    x = 4*np.sin(np.pi*(np.arange(192)+.5)/384)**2
    radial = x[:, None]+x
    total = 0.
    for a in x:
        u = np.sqrt(a+radial)
        v = np.sqrt(u*u+mass**2)
        total += np.sum(u*v/(u+v)*(1-u/v)**2)
    return total/(8*len(x)**3)


if __name__ == "__main__":
    for d in (2, 3, 4):
        filters = parity(d)
        check(coefficient(filters), d/8)
        for L in (7, 10):
            for m in (.125, .5, 1.):
                speed(filters, L, .35, m, True)
                def estimate(h):
                    plus = speed(filters, L, h, m)[0]
                    minus = speed(filters, L, -h, m)[0]
                    return (plus+minus-2)/(2*h*h)+2
                fit = (4*estimate(1/128)-estimate(1/64))/3
                check(fit, weak(filters, L, m), 1e-7)
    print("18 Bloch and weak-source checks passed. d=2,3,4 and gaps 1/8,1/2,1.")
    print("d=2 parity. Weak-source squared-speed excess divided by k^2")
    print(" L      zero-gap reading   M=k^2       M=k          M=1/2")
    filters = parity(2)
    for L in (8, 16, 32, 64, 128, 256, 512, 1024):
        k = 2*np.pi/L
        g = np.sin(k/2)**2
        row = []
        for m in (0., k*k, k, .5):
            delta = weak(filters, L, m)
            check(delta, .75*g*g+g*m*m/(m*m+4*g))
            row.append(delta/k**2)
        print(f"{L:4d}   "+"  ".join(f"{v:.9f}" for v in row))
    print("Fixed P=0.4, M=1/2. (speed^2 - harmonic mean^2)/(P k)^2")
    print("rule        L=32         L=64         L=128        L=256        limit")
    for name, f in (("d=2", filters), ("d=3", parity(3)), ("tail4", asymmetric(4)),
                    ("tail20", asymmetric(20))):
        vals = []
        for L in (32, 64, 128, 256):
            value, ref = speed(f, L, .4, .5)
            vals.append((value-ref**2)/(.4*2*np.pi/L)**2)
        print(f"{name:8s} "+"  ".join(f"{v:.9f}" for v in vals+[coefficient(f)]))
        check(vals[-1], coefficient(f), .004)
    print()
    print("3D vacuum, d=2. Direct Hessian and momentum sum, positive loss")
    for L in (3, 4):
        for m in (.5, 1.):
            direct = vacuum_direct(L, m)
            pair = vacuum_pair(L, m).sum()
            check(direct, pair)
            print(f"L={L} M={m:.1f}  {direct:.10f}  {pair:.10f}")
    m = .5
    coeff = vacuum_limit(m)
    print(f"M=1/2. Predicted mixed coefficient {coeff:.10f}")
    print(" L      mixed/k^2    heavy/k^4   light/k^4   total remainder/k^4")
    for L in (8, 16, 32, 64, 128, 192):
        k = 2*np.pi/L
        pair = vacuum_pair(L, m)
        mixed = pair[0, 1]+pair[1, 0]
        row = (mixed/k**2, pair[1, 1]/k**4, pair[0, 0]/k**4,
               (pair.sum()-coeff*k**2)/k**4)
        print(f"{L:3d}    "+"  ".join(f"{v:.9f}" for v in row))
    check(row[0], coeff, 1e-5)
    print("All checks passed. Floating-point calculations.")
