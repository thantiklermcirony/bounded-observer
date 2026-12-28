"""Independent finite oscillator calculation for R317. Run with python -B."""
import os

for setting in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[setting] = "1"

import numpy as np


def check(actual, expected, tol=3e-11):
    np.testing.assert_allclose(actual, expected, atol=tol, rtol=0)


def outer(a, b):
    return a[..., :, None] * b[..., None, :]


def project(weights, basis):
    return basis.T @ (weights[:, None] * basis)


def quadratic(freq, t1, k1, t2diag, k2diag, volume):
    """Coefficient of amplitude squared by differentiating sqrt(T K)."""
    s1 = (t1 * freq[None, :]**2 + k1) / (freq[:, None] + freq[None, :])
    diag = t2diag * freq**2 + k2diag
    diag += np.einsum("ij,ji->i", t1, k1) - np.einsum("ij,ji->i", s1, s1)
    return (diag / freq).sum() / (4 * volume)


def spectrum(t, k):
    root = np.linalg.cholesky(t)
    eig = np.linalg.eigvalsh(root.T @ k @ root)
    assert eig[0] > 0
    return np.sqrt(eig)


class Cube:
    def __init__(self, length):
        self.L = length
        v = self.v = length**3
        sites = np.arange(v).reshape((length,)*3)
        self.profile = np.sqrt(2) * np.cos(2*np.pi*np.indices(sites.shape)[0].ravel()/length)
        check(self.profile.mean(), 0)
        check(np.mean(self.profile**2), 1)
        forward = [np.roll(sites, -1, axis=i).ravel() for i in range(3)]
        self.axes = np.repeat(np.arange(3), v)
        self.links = np.vstack([np.column_stack((sites.ravel(), step)) for step in forward])
        faces = []
        for i in range(3):
            j, k = forward[(i+1) % 3], forward[(i+2) % 3]
            faces.append(np.column_stack((sites.ravel(), j, k, j[k])))
        self.faces = np.vstack(faces)
        unit = np.eye(v)
        dx, dy, dz = [unit[step] - unit for step in forward]
        z = np.zeros_like(unit)
        curl = np.block([[z, -dz, dy], [dz, z, -dx], [-dy, dx, z]])
        _, sig, vt = np.linalg.svd(curl)
        n = self.n = 2*(v-1)
        self.freq = sig[:n]
        self.w = vt[:n].T
        self.b = curl @ self.w
        self.aux = n + np.arange(9*v).reshape(-1, 3)
        self.omega = np.linalg.norm(2*np.sin(np.pi*np.indices(sites.shape)/length),
                                    axis=0).ravel()
        check(sig[n:], 0)
        check(np.sort(self.freq), np.repeat(np.sort(self.omega)[1:], 2))
        check(self.b.T @ self.b, np.diag(self.freq**2))

    def matrices(self, te, kb, length, d, m, gap):
        """Combine dense transverse and all face blocks in canonical variables."""
        n = self.n
        t = np.zeros((n+9*self.v,)*2)
        k = np.zeros_like(t)
        t[:n, :n], k[:n, :n] = te, kb
        idx = self.aux[:, :, None], self.aux[:, None, :]
        t[idx] = m
        k[idx] = gap**2 * m
        cross = gap * np.sqrt(length)[:, None] * d
        k[n:, :n] = (cross[:, :, None] * self.b[:, None, :]).reshape(-1, n)
        k[:n, n:] = k[n:, :n].T
        return t, k

    def modes(self, direction, f, gap, amplitude):
        """Actual positive weights and normal modes at a finite source."""
        p, *q = np.asarray(direction, dtype=float)
        lapse = 1 + amplitude*p*f
        side = 1 - amplitude*f[:, None]*q
        assert side.min() > 0 and lapse.min() > 0
        inv = 1 / np.prod(side, axis=1)

        def cells(vertices):
            a = side[vertices].mean(axis=1)
            length = a[np.arange(len(a)), self.axes]**2 / a.prod(axis=1)
            prob = inv[vertices]
            prob /= prob.sum(axis=1, keepdims=True)
            return length, prob, np.sum(prob*lapse[vertices], axis=1)

        le, _, me = cells(self.links)
        lb, probs, mb = cells(self.faces)
        u = np.sqrt(probs) - np.eye(4)[0]
        o = np.eye(4) - 2*outer(u, u)/np.sum(u*u, axis=1)[:, None, None]
        check(o[:, :, 0], np.sqrt(probs))
        check(o.transpose(0, 2, 1) @ o, np.broadcast_to(np.eye(4), o.shape))
        a = o.transpose(0, 2, 1) @ (lapse[self.faces][:, :, None]*o)
        check(a[:, 0, 0], mb)
        m, d = a[:, 1:, 1:], a[:, 1:, 0]
        eliminated = np.sum(d*np.linalg.solve(m, d[:, :, None])[:, :, 0], axis=1)
        check(mb - eliminated, 1/np.sum(probs/lapse[self.faces], axis=1))
        te = project(le*me, self.w)
        kb = project(lb*mb, self.b)
        t, k = self.matrices(te, kb, lb, d, m, gap)
        return spectrum(te, kb), spectrum(t, k)

    def coefficients(self, direction, f, gap):
        """Exact Taylor rules, evaluated in floating point without a source step."""
        p, *q = np.asarray(direction, dtype=float)
        q = np.array(q)
        total = q.sum()
        qi = q[self.axes]

        def jets(vertices, basis):
            fv = f[vertices]
            avg = fv.mean(axis=1)
            ell1 = (total-2*qi)*avg
            ell2 = ((total**2+q@q)/2 - 2*qi*total + qi**2)*avg**2
            weight1 = ell1 + p*avg
            weight2 = ell2 + p*avg*ell1 + p*total*fv.var(axis=1)
            return project(weight1, basis), weight2 @ (basis**2)

        te, te2 = jets(self.links, self.w)
        kb, kb2 = jets(self.faces, self.b)
        bare = quadratic(self.freq, te, kb, te2, kb2, self.v)
        fv = f[self.faces]
        u = np.full(4, 0.5) - np.eye(4)[0]
        du = total*(fv-fv.mean(axis=1, keepdims=True))/4
        o = np.eye(4) - 2*outer(u, u)
        do = -2*(outer(u, du) + outer(du, u) - 2*(du@u)[:, None, None]*outer(u, u))
        lo = (p*fv)[:, :, None]*o
        a1 = o.T @ lo
        pair = do.transpose(0, 2, 1) @ lo
        a2 = pair + pair.transpose(0, 2, 1)
        check(a2[:, 0, 0], p*total*fv.var(axis=1))
        d = a1[:, 1:, 0]
        m = a1[:, 1:, 1:]
        m2diag = np.diagonal(a2[:, 1:, 1:], axis1=1, axis2=2).ravel()
        t1, k1 = self.matrices(te, kb, np.ones(3*self.v), d, m, gap)
        freq = np.r_[self.freq, np.full(9*self.v, gap)]
        full = quadratic(freq, t1, k1, np.r_[te2, m2diag],
                         np.r_[kb2, gap**2*m2diag], self.v)
        return np.array([bare, full])

    def direct(self, direction, f, gap):
        """Compare with independent finite-amplitude energy fits."""
        def energy(h):
            return np.array([a.sum() for a in self.modes(direction, f, gap, h)])/(2*self.v)

        h = 1/128
        center = np.array([self.omega.mean(), self.omega.mean() + 4.5*gap])
        hi = energy(h)
        coarse = (hi + energy(-h) - 2*center)/(2*h*h)
        fine = (energy(h/2) + energy(-h/2) - 2*center)/(h*h/2)
        return hi, (4*fine-coarse)/3


def run(cube, gap):
    v, length = cube.v, cube.L
    f, flat = cube.profile, np.ones(v)
    modes = cube.modes((1, 0, 0, 0), f, gap, 0)
    check(modes[0], np.sort(cube.freq))
    check(modes[1], np.sort(np.r_[cube.freq, np.full(9*v, gap)]))
    e0 = np.array([a.sum() for a in modes])/(2*v)
    check(e0, [cube.omega.mean(), cube.omega.mean()+4.5*gap])
    print(f"L {length}  Omega {gap:g}  dimensions {cube.n} {cube.n+9*v}")
    print(f"flat E/vertex {e0[0]:.9f} {e0[1]:.9f}  gaps {modes[0][0]:.9f} {modes[1][0]:.9f}")
    # Form every diagonal and mixed coefficient by independent evaluations.
    unit = np.eye(4)
    keys = "Pxyz"
    rows = {keys[i]+"2": unit[i] for i in range(4)}
    rows.update({keys[i]+keys[j]: unit[i]+unit[j] for i in range(4) for j in range(i+1, 4)})
    rows.update(iso=(0, 1, 1, 1), shear=(0, 0, 1, -1), Piso=(1, 1, 1, 1),
                mix=(0.75, -0.5, 0.25, 0.875))
    data = {}
    for key, direction in rows.items():
        wave = cube.coefficients(direction, f, gap)
        uniform = cube.coefficients(direction, flat, gap)
        check(uniform[0], uniform[1])
        data[key] = wave-uniform
    check(data["iso"], data["Piso"]-sum(data["P"+i]-data["P2"]-data[i+"2"]
                                       for i in "xyz")-data["P2"])
    # Only now compare to the proposed correction.
    g = np.sin(np.pi/length)**2
    factor = np.mean(cube.omega*gap/(cube.omega+gap))/3
    print("control     bare Delta2    full Delta2    difference     predicted")
    for key, direction in rows.items():
        p, x, y, z = direction
        estimate = data[key].copy()
        expect = -g*(gap*p*(x+y+z) + p*p*factor)
        if len(key) == 2 and key[1] in keys:
            estimate -= data[key[0]+"2"] + data[key[1]+"2"]
            expect = -g*gap if key[0] == "P" else 0.
        if key == "Piso":
            estimate -= data["P2"] + data["iso"]
            expect = -3*g*gap
        diff = estimate[1]-estimate[0]
        check(diff, expect)
        if key in ("P2", "Px", "Piso", "x2", "shear", "yz", "mix"):
            print(f"{key:8s} {estimate[0]:13.8f} {estimate[1]:14.8f} {diff:z13.8f} {expect:z13.8f}")
    print("direct at +1/128       bare E/vertex  full E/vertex     fit Delta2 pair")
    for key in ("P2", "mix", "shear", "Piso"):
        high, fit = cube.direct(rows[key], f, gap)
        _, fit_flat = cube.direct(rows[key], flat, gap)
        check(fit_flat, cube.coefficients(rows[key], flat, gap), 5e-8)
        check(fit, cube.coefficients(rows[key], f, gap), 5e-8)
        delta = fit-fit_flat
        check(delta, data[key], 5e-8)
        label = "P+iso" if key == "Piso" else key
        print(f"{label:20s} {high[0]:14.9f} {high[1]:14.9f}   {delta[0]:11.7f} {delta[1]:11.7f}")
    print()


if __name__ == "__main__":
    for size in (3, 4):
        lattice = Cube(size)
        for resonance in (0.5, 2.0):
            run(lattice, resonance)
    print("All checks passed. Absolute tolerances 3e-11 for coefficients and 5e-8 for fits.")
