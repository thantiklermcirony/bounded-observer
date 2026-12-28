"""Long-wave Bloch slopes and same-channel signal. Run with python -B bands.py."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np


def check(x, y, tol=3.e-13):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0)


def root(x):
    e, q = np.linalg.eigh(x)
    assert e.min() > 0
    return (q*np.sqrt(e)) @ q.T


def mixed(n):
    def at(r):
        return np.outer([1., 2*r], [1., 2*r])
    v = sum(w*np.roll(n, -r)[:, None, None]*at(r)
            for r, w in [(-1, .125), (0, .75), (1, .125)])
    h = sum(.5*np.roll(n, -j)[:, None, None]*at(j-.5) for j in (0, 1))
    return v, h


def harmonic(m):
    return np.linalg.inv(np.linalg.inv(m).mean(axis=0))


def check_identity(n):
    v, h = mixed(n)
    inv = 1/n
    l, r = np.roll(inv, 1), np.roll(inv, -1)
    u = (np.sqrt(3)/8)*np.array([l-2*inv+r, 2*(r-l)]).T
    a = (3*l+2*inv+3*r)/8
    defect = (u.T/a) @ u/len(n)
    ideal = np.eye(2)*inv.mean()
    check(np.linalg.inv(h).mean(axis=0), ideal)
    check(np.linalg.inv(v).mean(axis=0), ideal-defect)
    return harmonic(v)


def effective(v, h, axis):
    ev, eh = harmonic(v), harmonic(h)
    if axis == 0:
        w = root(ev)
        return np.sort(np.repeat(np.linalg.eigvalsh(w @ eh @ w), 2))
    return np.sort(np.r_[np.linalg.eigvalsh(ev)*v.mean(axis=0)[0, 0],
                         np.linalg.eigvalsh(eh)*h.mean(axis=0)[0, 0]])


def bloch(v, h, axis, k, probe=1):
    """Full curl. Axis and electric probe polarization are zero-based."""
    L, d = v.shape[:2]
    check(v.mean(axis=0), h.mean(axis=0))
    check(v.mean(axis=0), v.mean(axis=0)[0, 0]*np.eye(d))
    def block(*arrays):
        return np.einsum("ij,iab->iajb", np.eye(3*L),
                         np.concatenate(arrays)).reshape(3*L*d, 3*L*d)
    e, b = root(block(h, v, v)), root(block(v, h, h))
    w = np.exp(1j*k*np.eye(3)[axis])
    eye = np.eye(L)
    x = w[0]*np.roll(eye, -1, axis=0)-eye
    y, z = (w[1]-1)*eye, (w[2]-1)*eye
    o = np.zeros_like(eye)
    curl = np.kron(np.block([[o, -z, y], [z, o, -x], [-y, x, o]]), np.eye(d))
    _, s, vh = np.linalg.svd(b @ curl @ e)
    j = 2*L*d
    assert s[j-1] > k/4 and s[j] < 1.e-12
    if L > 1:
        assert s[j-2*d-1] > 10*k
    ix = np.arange(j-1, j-2*d-1, -1)
    r = np.zeros((3, L, d))
    r[probe, :, 0] = 1/np.sqrt(L)
    amp = vh[ix] @ np.linalg.solve(e, r.ravel())
    return (s[ix]/k)**2, np.abs(amp)**2


def direct(n, k, show=False):
    v, h = mixed(n)
    t = check_identity(n)
    a, q = np.linalg.eigh(t)
    assert a[1]-a[0] > 1.e-7 and a[0] > 1/(1/n).mean()+1.e-7
    expected = q[0]**2/a
    err = 0.
    for axis in range(3):
        z, b = bloch(v, h, axis, k, 1 if axis != 1 else 2)
        err = max(err, abs(z-effective(v, h, axis)).max())
        if axis == 0:
            obs = b.reshape(2, 2).sum(axis=1)
        else:
            obs = b[2:]
            check(b[:2], 0., 5.e-7)
            _, bn = bloch(v, h, axis, k, 0)
            check(bn[:2].sum(), 1., 5.e-7)
            check(bn[2:], 0., 5.e-7)
        check(obs, expected, 5.e-6)
        if show and axis < 2:
            print("  axis", axis+1, "squared slopes", fmt(z),
                  "tangential first-channel weights", fmt(obs/obs.sum()))
    assert err < 2.e-8
    return err


def fmt(z):
    return " ".join(f"{u:.7f}" for u in z)


def odd():
    r = (9-np.sqrt(95))/2
    a = np.sqrt(2.5/(1+r*r))
    f = a*np.array([0., 1., r, -r, -1.])
    x, _ = mixed(f)
    check((x @ x).mean(axis=0), (7/12)*np.eye(2))
    gamma = 9*a**3*(r*r+r-1)/640
    check((x @ x @ x).mean(axis=0), gamma*np.array([[0., 1.], [1., 0.]]))
    print(f"Odd five-layer profile, limiting gap / P^3 = {2*abs(gamma):.7f}")
    for p in (.2, .1, .05, .025, .0125):
        n = 1+p*f
        a, q = np.linalg.eigh(check_identity(n))
        z = q[0]**2/a
        print(f"  P={p:.4f} split/P^3={(a[1]-a[0])/p**3:.7f}",
              "weights", fmt(z/z.sum()))
        if p == .2:
            direct(n, 1.e-5, True)
    check((a[1]-a[0])/p**3, 2*abs(gamma), .00005)
    check(z/z.sum(), [.5, .5], .002)


def other_tests():
    # Noncommuting effective matrices, and both polarization products.
    f = np.sqrt(2)*np.cos(2*np.pi*np.arange(5)/5)
    n = 1+.5*f
    a = np.array([[.4, .3], [.3, .4]])
    b = np.diag([.55, .95])
    v, h = [n[:, None, None]*m+np.roll(n, -1)[:, None, None]*(np.eye(2)-m)
            for m in (a, b)]
    x, y = harmonic(v), harmonic(h)
    comm = np.linalg.norm(x @ y-y @ x)
    assert comm > 1.e-5
    for axis in range(3):
        z, mass = bloch(v, h, axis, 1.e-5, 2 if axis == 1 else 1)
        check(z, effective(v, h, axis), 2.e-8)
        curvature = mass @ z/mass.sum()
        predicted = (y[0, 0] if axis == 0 else 1)/np.linalg.inv(x)[0, 0]
        check(curvature, predicted, 2.e-8)
        if axis == 0:
            print(f"Noncommuting pair, commutator norm {comm:.7f}, axis 1", fmt(z))
            print(f"  first-channel curvature from summed lines {curvature:.7f}")
    for p in (.1, .3, .5):
        check(check_identity(np.array([1+p, 1-p])), np.diag([1-p*p/4, 1-p*p]))
        def gap(w):
            f = np.sqrt(2*w)*np.array([1, 0, -1, 0])+np.sqrt(1-w)*np.array([1, -1, 1, -1])
            n = 1+p*f
            t = check_identity(n)
            check(t[0, 1], 0.)
            return t[0, 0]-t[1, 1]
        lo, hi = 0., 1.
        assert gap(lo) > 0 > gap(hi)
        for _ in range(45):
            mid = (lo+hi)/2
            if gap(mid) > 0:
                lo = mid
            else:
                hi = mid
        check(gap(mid), 0.)
        print(f"Four-layer exact crossing, P={p:.1f}, numerical w={mid:.9f}")


def main():
    print("Centered wave, L=7, P=.4")
    err = 0.
    for L in (3, 4, 5, 7, 10, 16):
        for phase in (0., .37):
            f = np.sqrt(2)*np.cos(2*np.pi*np.arange(L)/L+phase)
            x, y = mixed(f)
            s = np.sin(np.pi/L)**2
            check(np.eye(2)-(x @ x).mean(axis=0), np.diag([.75*s*s, 3*s*(1-s)]))
            check((y @ y).mean(axis=0), np.eye(2))
            n = 1+.4*f
            a = check_identity(n)
            assert a[0, 0] < a[1, 1]
            if phase == 0.:
                check(a[0, 1], 0.)
            err = max(err, direct(n, 1.e-5, L == 7 and phase == 0.))
    print("L=3,4,5,7,10,16 two phases, all axes, kappa=1e-5, max error < 2e-8")
    assert err < 2.e-8
    odd()
    other_tests()
    print("All checks passed.")


if __name__ == "__main__":
    main()
