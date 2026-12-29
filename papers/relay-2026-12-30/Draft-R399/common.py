"""R399. Check return spectra, clearance, clock ratios and the centered pair law."""
from math import comb, cos, pi, sin, sqrt

import numpy as np


def near(x, y):
    np.testing.assert_allclose(x, y, atol=3e-10, rtol=0)


def distances(h, labels):
    """Use only nonzero off-diagonal blocks of H."""
    count = len(labels)
    d = np.full((count, count), count, dtype=int)
    for i, a in enumerate(labels):
        for j, b in enumerate(labels):
            if np.linalg.norm(h[b, a]) > 1e-9:
                d[j, i] = 1
    np.fill_diagonal(d, 0)
    for k in range(count):
        d = np.minimum(d, d[:, k, None] + d[None, k, :])
    assert d.max() < count
    return d


def evolve(e, q, t):
    return (q * np.exp(-1j*t*e)) @ q.conj().T


def infer(e, q, a, rate):
    """Fourier coefficients of a local return in the station's time units.

    In the eigenbasis G is the station projection. The weights of ordered
    pairs of levels are |G_ij|^2 / rank. Include degenerate levels.
    """
    r = a.stop - a.start
    g = q[a].conj().T @ q[a]
    weights = np.abs(g)**2/r
    gaps = np.round((e[:, None]-e[None, :])*rate, 9)
    freqs = sorted(set(gaps[(weights > 1e-11) & (gaps > 0)]))
    m = len(freqs)
    assert m > 0
    # Recover the unrounded lowest frequency from the lines at this gap.
    i, j = np.argwhere(gaps == freqs[0])[0]
    delta = (e[i]-e[j])*rate
    near(np.array(freqs), np.round(delta*np.arange(1, m+1), 9))
    for k, omega in enumerate([0, *freqs]):
        near(weights[gaps == omega].sum(), comb(2*m, m+k)/4**m)
    # These coefficients give cos^(2m), whose first zero is pi/delta.
    for reading in (.07, .53, 1.27):
        u = evolve(e, q, reading*rate)
        near(np.linalg.norm(u[a, a])**2/r, cos(delta*reading/2)**(2*m))
    return m, pi/delta


def audit(h, rank, expected, width, clears=True):
    near(h, h.conj().T)
    labels = [slice(i, i+rank) for i in range(0, len(h), rank)]
    d = distances(h, labels)
    e, q = np.linalg.eigh(h)
    rates = (np.arange(len(labels))+2)/3
    local_widths = []
    for x, a in enumerate(labels):
        m, first = infer(e, q, a, rates[x])
        assert m == expected[x]
        local_widths.append(pi*m/first)
        for odd in (1, 3):
            u = evolve(e, q, odd*first*rates[x])
            p = np.array([np.linalg.norm(u[b, a])**2/rank for b in labels])
            near(p.sum(), 1)
            near(p[d[:, x] < m].sum(), 0 if clears else 1)
            if not clears:
                near(p[d[:, x] == 1].sum(), 1)
    local_widths = np.array(local_widths)
    near(local_widths, rates*width)
    near(local_widths/local_widths[0], rates/rates[0])
    return labels, d


def cube():
    h = np.zeros((8, 8))
    for x in range(8):
        for bit in (1, 2, 4):
            h[x, x ^ bit] = 1
    return h


def twisted_cube():
    # Two energy sectors coupled only by changes of local basis.
    twist = np.zeros((16, 16), complex)
    for i in range(8):
        a = slice(2*i, 2*i+2)
        c, s = cos((i+1)/7), sin((i+1)/7)
        twist[a, a] = np.array([[c, s], [-s, c]]) @ np.diag([1, np.exp(1j*i/3)])
    near(twist.conj().T @ twist, np.eye(16))
    a = twist.conj().T @ np.kron(cube(), np.eye(2)) @ twist
    offset = twist.conj().T @ np.kron(np.eye(8), np.diag([-13, 24])) @ twist
    h = a+offset
    near(h @ offset, offset @ h)
    near(np.ptp(np.linalg.eigvalsh(h)), 43)
    labels, d = audit(h, 2, [3]*8, 6)
    e, q = np.linalg.eigh(a)
    top = q[:, e > 2]
    assert top.shape == (16, 2)
    k = 8 * top @ top.conj().T
    for x, src in enumerate(labels):
        shells = np.zeros((4, 2, 2), complex)
        for y, dst in enumerate(labels):
            block = k[dst, src]
            shells[d[y, x]] += block.conj().T @ block
        for j in range(4):
            near(shells[j], comb(3, j)*np.eye(2))
    eh, qh = np.linalg.eigh(h)
    for t in (.21, .79, 1.31):
        u, full = evolve(e, q, t), evolve(eh, qh, t)
        for x, src in enumerate(labels):
            for y, dst in enumerate(labels):
                j = d[y, x]
                near(u[dst, src], k[dst, src]*(-1j*sin(t))**j*cos(t)**(3-j))
                near(np.linalg.norm(full[dst, src]), np.linalg.norm(u[dst, src]))
    print("Twisted rank-2 cube: full width 43, observable W=6, m=3 at 8 stations.")
    print("Local clock ratios, all centered pair blocks and all shell matrices agree.")


def mixed(b):
    # A deterministic dense complex unitary, with no requirement of flat moduli.
    i, j = np.indices((b, b))
    v, _ = np.linalg.qr(np.exp(1j*(i+1)*(j+2)) + (.3+.4j)*np.eye(b))
    near(v.conj().T @ v, np.eye(b))
    assert np.min(np.abs(v)) > .001
    rect = np.hstack((v, v))/sqrt(2)
    jmat = np.zeros((3*b, 3*b), complex)
    jmat[:b, b:] = rect
    jmat[b:, :b] = rect.conj().T
    square = jmat @ jmat
    near(square @ jmat, jmat)
    near(np.diag(square), [1]*b + [.5]*(2*b))
    near(square[:b, b:], 0)
    _, d = audit(1.5*jmat, 1, [1]*b + [2]*(2*b), 3)
    near((d == 1).sum(axis=0), [2*b]*b + [b]*(2*b))


def scrambled():
    # Swap the energies assigned to the constant and first Walsh characters.
    f = np.array([[1.]])
    for _ in range(3):
        f = np.kron(f, np.array([[1, 1], [1, -1]])/sqrt(2))
    energies = np.array([3-2*i.bit_count() for i in range(8)])
    near((f*energies) @ f.T, cube())
    energies[[0, 1]] = energies[[1, 0]]
    h = (f*energies) @ f.T
    _, d = audit(h, 1, [3]*8, 6, clears=False)
    assert d.max() == 2
    near((d == 1).sum(axis=0), 6)
    print("Walsh swap: same cos^6(t) returns, degree 6, diameter 2.")
    print("Clearance fails: at the first return zero all mass is one step away.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    twisted_cube()
    for b in range(1, 5):
        mixed(b)
    print("Dense K(b,2b), b=1..4: m=1 and 2, first zeros pi/3 and 2pi/3, W=3.")
    scrambled()
