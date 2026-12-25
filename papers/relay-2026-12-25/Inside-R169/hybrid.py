"""R169 Hybrid. Finite checks and compact three-dimensional mode transfer."""
from itertools import product
import numpy as np

assert __debug__
rng = np.random.default_rng(169)
p = np.pi
eye = np.eye(4, dtype=complex)
d = np.array([3, 1, -1, -3])
a = np.diag([np.sqrt(3), 2., np.sqrt(3)], 1)
# Twice the spin, with x diagonal and the other two axes cyclically ordered.
L = np.stack([np.diag(d), a+a.T, 1j*(a.T-a)])
bases = [np.linalg.eigh(M) for M in L]
theta = np.fliplr(eye) * [1, -1, 1, -1]


def close(x, y, tol=2e-10):
    np.testing.assert_allclose(x, y, rtol=0, atol=tol)


def D(j, k):
    lam, Q = bases[j]
    w = np.exp(-1j*np.asarray(k)[..., None]*lam)
    return (Q*w[..., None, :]) @ Q.T.conj()


def U(k):
    x, y, z = [D(j, r) for j, r in enumerate(k)]
    return x @ y @ z @ z @ y @ x


def bulk():
    close(theta @ theta.conj(), -eye)
    for i in range(3):
        close(theta @ L[i].conj() @ theta.T, -L[i])
        j = (i+1) % 3
        close(L[i]@L[j]-L[j]@L[i], 2j*L[(j+1) % 3])
    comm = np.vstack([np.kron(eye, M)-np.kron(M.T, eye) for M in L])
    assert np.linalg.matrix_rank(comm) == 15
    zplus = bases[2][1][:, -1]
    close(np.abs(zplus)**2, np.array([1, 3, 3, 1])/8)
    for k in rng.normal(size=(128, 3)):
        n = k / np.linalg.norm(k)
        H = 2*np.einsum("j,jab->ab", n, L)
        close(np.linalg.eigvalsh(H), 2*d[::-1])
        close((U(-1e-5*n)-U(1e-5*n))/(2e-5j), H, 1e-8)
        Z = U(k)
        close(Z.conj().T@Z, eye)
        close(theta @ U(-k).conj() @ theta.T, Z.conj().T)
        w = np.arccos(np.prod(np.cos(2*k)))
        close(np.poly(Z), np.poly(np.exp(-1j*w*d)))
    print("Commutator rank 15 of 16, fixed input weights (1,3,3,1)/8.")
    print("128 full-spin spectra, derivatives, unitarity and reversal tests passed.")


def gate(f, angle):
    # Arrays end in (spin, x). The slab is at x=-6,...,-1 mod nx.
    g = f.copy()
    for i, j, sign in [(0, 1, 1), (3, 2, -1)]:
        u = f[..., i, -6:].sum(axis=-1, keepdims=True)/np.sqrt(6)
        v = f[..., j, -2:].sum(axis=-1, keepdims=True)/np.sqrt(2)
        h = np.cos(angle)-1
        b = -1j*sign*np.sin(angle)
        g[..., i, -6:] += (h*u+b*v)/np.sqrt(6)
        g[..., j, -2:] += (h*v+b*u)/np.sqrt(2)
    return g


def shift(f):
    out = np.empty_like(f)
    for i, r in enumerate(d):
        out[..., i, :] = np.roll(f[..., i, :], r, axis=-1)
    return out


def propagate(f, B):
    return shift(B @ shift(f))


def reversal():
    # Arbitrary states on a finite torus, represented in transverse momentum.
    ny, nz, nx = 5, 7, 37
    gy = D(1, 2*p*np.fft.fftfreq(ny))[:, None]
    gz = D(2, 4*p*np.fft.fftfreq(nz))[None]
    B = gy @ gz @ gy
    def tick(f, angle):
        return gate(propagate(gate(f, angle/2), B), angle/2)
    def reverse(f):
        return theta @ np.roll(f[::-1, ::-1].conj(), (1, 1), axis=(0, 1))
    for angle in [0., .37, p/4, p/2]:
        f = rng.normal(size=(2, ny, nz, 4, nx))
        f = f[0]+1j*f[1]
        f /= np.linalg.norm(f)
        g = tick(f, angle)
        close(np.linalg.norm(g), 1)
        close(tick(reverse(g), angle), reverse(f))
    print("Static slab and bulk together obey time reversal on four torus tests.")


def sine_packet(x, width, k):
    f = np.where(abs(x) <= width, np.cos((p/2)*x/width)**2, 0)
    return f*np.exp(1j*k*x)/np.linalg.norm(f)


def experiment(t, length, radius, mu, cut, v, w, angle):
    # Exact periodic problem apart from roundoff. Uncomputed transverse
    # frequencies contribute at most the omitted input mass to the amplitude.
    nx = 2*(18*t+6*length+12)+1
    ny = 2*radius+12*t+1
    x = np.arange(-(nx//2), nx//2+1)
    y = np.arange(-(ny//2), ny//2+1)
    m = abs(np.fft.fft(sine_packet(y, radius, 0), norm="ortho"))**2
    j = np.arange(-cut, cut+1)
    close(m.sum(), 1)
    assert max(j)*2 < ny
    M = (m[j, None]*m[None, j]).ravel()
    ky, kz = 2*p*np.array(list(product(j, j))).T/ny
    gy = D(1, ky)
    B = gy @ D(2, 2*kz) @ gy
    f = np.zeros((4, nx), dtype=complex)
    i = list(2*d).index(v)
    o = list(2*d).index(w)
    f[i, x] = sine_packet(x+v*t, v*length, mu/v)
    g = np.zeros(nx, dtype=complex)
    g[x] = sine_packet(x-w*t, w*length, mu/w)
    assert t-length > 3
    amp = 0j
    for a in range(0, len(M), 12):
        s = slice(a, a+12)
        h = np.broadcast_to(f, (len(M[s]), 4, nx))
        for _ in range(2*t):
            h = propagate(gate(h, angle), B[s])
        close(np.sum(abs(h)**2, axis=(1, 2)), 1)
        amp += np.dot(M[s], h[:, o] @ g.conj())
    err = 1-M.sum()
    return amp, err


def compact():
    print("3D packet. First and second leg velocities, gate angle/pi, mode probability range.")
    terms = {}
    for v, w, ratio in [(6, 2, 0.), (6, 2, .5), (2, 6, .5),
                        (6, 6, .25), (2, 6, .25)]:
        amp, err = experiment(24, 12, 500, .4, 4, v, w, p*ratio)
        lo, hi = max(0., abs(amp)-err)**2, min(1., abs(amp)+err)**2
        if ratio == 0:
            assert hi < 2.e-9
        elif ratio == .5:
            assert lo > .948
        else:
            assert .46 < lo <= hi < .50
            terms[v] = amp
        print("%d %d %.2f %.9f %.9f" % (v, w, ratio, lo, hi))
    # Same transverse profile on both arms, so the error in the coherent
    # input amplitude is also bounded by the omitted mass, not by twice it.
    a, b = terms[6], terms[2]
    bright = (abs(a+1j*b)/np.sqrt(2)-err)**2
    dark = (abs(a-1j*b)/np.sqrt(2)+err)**2
    assert bright > .966 and dark < .00045
    print("Bright lower %.9f, dark upper %.9f. Omitted mass %.9f." %
          (bright, dark, err))
    print("Numerical estimates with transverse tail allowance, rounding not enclosed.")


if __name__ == "__main__":
    bulk()
    reversal()
    compact()
