"""Pinned hopping qubits and a free curl. Run with python -B soft.py."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import product
import numpy as np


def close(x, y, atol=2e-10):
    np.testing.assert_allclose(x, y, atol=atol, rtol=0)


def momentum(L):
    """Unpinned mixed loss divided by g^2, and bounds on one pin's effect."""
    d = 4*np.sin(np.pi*np.arange(L)/L)**2
    radial = d[:, None]+d[None, :]
    total = np.zeros(5)
    for j in range(L):
        square = radial+d[j]
        omega = np.sqrt(square)
        ok = square > 0
        safe = np.where(ok, omega, 1.)
        p1 = radial / safe**2
        p2 = ok - d[:, None] / safe**2
        # A single normalized cosine shifts the spin momentum by +1 and -1.
        ratio = .5*omega*(1/(omega+radial+d[(j+1) % L])
                          + 1/(omega+radial+d[j-1]))
        total += [np.sum(2*p1*ratio), np.sum(2*p2*ratio),
                  np.sum(4*p1/safe)/L**3, np.sum(4*p2/safe)/L**3,
                  np.sum((4/3)/(1+omega))]
    return total/L**3


def dense(L):
    v = L**3
    k = 2*np.pi/L
    g = np.sin(k/2)**2
    lam = 4*g
    site = np.arange(v).reshape((L,)*3)
    j = np.indices(site.shape)[0].ravel()
    eye = np.eye(v)
    nxt = [np.roll(site, -1, axis=a).ravel() for a in range(3)]
    d = [eye[u]-eye for u in nxt]
    x, y, z = d
    zero = np.zeros_like(x)
    curl = np.block([[zero, -z, y], [z, zero, -x], [-y, x, zero]])
    div = np.hstack(d)
    close(div @ curl, 0)
    u, omega, _ = np.linalg.svd(curl)
    n = 2*(v-1)
    close(omega[n:], 0)
    u, omega = u[:, :n], omega[:n]
    harmonic = np.repeat(np.eye(3), v, axis=0)
    close(div @ harmonic, 0)
    h0 = sum(a.T@a for a in d)
    h = h0.copy()
    h[0, 0] += 1
    energy, spin = np.linalg.eigh(h)
    assert energy[0] > 0
    for node in (False, True):
        f = np.sqrt(2)*(np.sin(k*j) if node else np.cos(k*j))
        close(np.mean(f*f), 1)
        close(f.mean(), 0)
        t = (x@f)/(2*np.sqrt(g))
        w = x.T@t
        close(w, 2*np.sqrt(g)*f)
        close(np.mean(t*t), 1)
        response = np.linalg.solve(h, w)
        close(response, (w-w[0])/lam)
        mu = (spin.T@w)**2/(v*energy)
        close(mu.sum(), 1)
        close(mu@energy, lam)
        close(mu@(energy-lam)**2, lam*f[0]**2/v)

        def step(time):
            return 4*(mu @ np.sin(.5*time*energy)**2)

        for tau in (0.5, 1., np.pi/2, np.pi, 2*np.pi):
            err = abs(step(tau/lam) - 2*(1-np.cos(tau)))
            assert err <= 2*tau*abs(f[0])/np.sqrt(v*lam) + 1e-10
        if node:
            close(step(np.pi/(2*lam)), 2)
            close(step(np.pi/lam), 4)
        else:
            clock = (2*mu.sum(), step(1.), step(np.pi/(2*lam)))
            assert clock[1] <= lam**2 + lam*f[0]**2/v + 1e-10

        def evaluate(channels):
            # Each matrix takes the original face values to a spin source.
            flux = np.zeros((3, 3))
            loss = 0.
            for op in channels:
                drive = spin.T@(op@harmonic)
                flux -= (2/v)*drive.T@(drive/energy[:, None])
                mix = spin.T@(op@u)
                loss += np.sum(mix**2*omega/(energy[:, None]+omega))/(2*v)
            ratio = loss/g**2
            assert 0 < ratio < (4/3)*(1-1/v)
            return flux, ratio

        # The shifted gradient is applied before any use of div curl = 0.
        shift = eye[nxt[0]]
        grad = np.vstack([-a.T@shift for a in d])
        close(grad.T@curl, 0)
        coeff = np.sqrt(g)*grad.T*np.tile(t, 3)
        close(coeff@u, 2*g*f[:, None]*u[:v])
        first, left = evaluate([coeff])
        close(first, np.diag([-2*g, 0, 0]))

        # Twelve independent qubit species. The common spin index is the
        # actual corner vertex, so the pin is v=0 for every copy.
        def corners():
            for axis in range(3):
                tangents = [i for i in range(3) if i != axis]
                c = sum(d[i].T@(d[i]@f) for i in tangents)/(4*np.sqrt(2))
                for a, b in product((0, 1), repeat=2):
                    source = np.roll(site, shift=(a, b), axis=tangents).ravel()
                    op = np.zeros((v, 3*v))
                    op[np.arange(v), axis*v+source] = c
                    yield op

        second, right = evaluate(corners())
        close(second, np.diag([0, -g, -g]))
        defect = np.diag([0, g, g])
        close(np.trace(defect+first), 0)
        close(defect+second, 0)
        if not node:
            free_l, free_r, err_l, err_r, _ = momentum(L)
            for free, loss, err in ((free_l, left, err_l), (free_r, right, err_r)):
                assert -1e-11 <= free-loss <= err+1e-11
            losses = (left, right)
    print(f"{L:2d}  {g:.7f}  {energy.min():.7f}  "
          + "  ".join(f"{a:.7f}" for a in clock+losses))


if __name__ == "__main__":
    print("Fixed origin pin, cosine source, dense finite systems")
    print(" L      g       spin gap   static     step(1)    step(pi/8g)  loss/g^2 gradient, corners")
    for length in (3, 4, 5, 6):
        dense(length)
    print("Also checked sine source with every pin at a node.")
    print("Quadratic magnetic excess / g after static response")
    print("arithmetic   0   1   1")
    print("gradient    -2   1   1")
    print("corners      0   0   0")
    print()
    print("Cosine mixed loss / g^2 from momentum sums. Pin lowers by at most each bound.")
    print("  L   gradient    corners     bound G     bound C     common limit integrand mean")
    for length in (8, 16, 32, 64, 128):
        print(f"{length:3d}   " + "   ".join(f"{a:.8f}" for a in momentum(length)))
    print("Checks passed. Floating-point comparisons only.")
