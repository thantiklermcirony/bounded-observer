"""R587. Two rails per cell. Synthetic occupations and one-particle channels."""
from math import acos, expm1, factorial, pi, sqrt
import numpy as np


def hop(r):
    # J = 1. Equal magnitude for all four elementary hopping links.
    a = np.ones(2) / sqrt(2)
    b = r * a + sqrt(1 - r*r) * np.array([-1j, 1j]) / sqrt(2)
    return np.outer(a, b.conj())


def speed(r):
    """Return the positive critical parameter and the speed divided by J."""
    if r == 0 or r == 1:
        return r, 2*r
    lo, hi = 0., 1.
    for _ in range(60):
        x = (lo + hi) / 2
        if x + x*x - x**3 < r*r:
            lo = x
        else:
            hi = x
    return x, sqrt(x) * (1+x)


def fsq(A):
    return float(np.vdot(A, A).real)


def local(T, t):
    """Open 11-cell chain, implicit uniform mixture over input rails."""
    A = np.kron(np.eye(11, k=-1), T)
    H = A + A.conj().T
    start = np.eye(len(H))[:, 10:12]
    H1 = H @ start
    H2 = H @ H1
    H4 = H @ (H @ H2)
    S = fsq(H1[12:14])
    B = fsq(H2[14:16]) / 8
    C = fsq(H2[10:12]) / 8 + np.trace(H4[10:12]).real / 24
    assert abs(S*S + 10*B - 3*C - 2*abs(np.linalg.det(T))**2) < 1e-12
    E, V = np.linalg.eigh(H)
    out = V @ (np.exp(-1j*t*E)[:, None] * (V.conj().T @ start))
    return S, B, C, (abs(out.reshape(11, 2, 2))**2).sum(axis=(1, 2))/2


def bandcheck(T):
    """Independent maximization by diagonalizing on a dense momentum grid."""
    z = np.exp(-2j*pi*np.arange(2**15)/2**15)[:, None, None]
    H = z*T + z.conj()*T.conj().T
    dH = 1j*(z.conj()*T.conj().T - z*T)
    _, V = np.linalg.eigh(H)
    v = (V.conj()*(dH @ V)).sum(axis=1).real
    return np.max(v)


def inverse_interval(p, t, eps, Jmax):
    # Simultaneous absolute error eps on p1,p2. Requires rank one.
    def amplitude(d, sign):
        tail = (Jmax*t)**d / factorial(d) * expm1((Jmax*t)**2 / (d+1))
        return max(0., sqrt(max(0., p[5+d] + sign*eps)) + sign*tail)
    Jlo = sqrt(2)*amplitude(1, -1)/t
    Jhi = min(Jmax, sqrt(2)*amplitude(1, 1)/t)
    rlo = sqrt(8)*amplitude(2, -1)/(Jhi*t)**2
    rhi = min(1., sqrt(8)*amplitude(2, 1)/(Jlo*t)**2) if Jlo > 0 else 1.
    return Jlo, Jhi, rlo, rhi, Jlo*speed(rlo)[1], Jhi*speed(rhi)[1]


def projectors(T, r, x):
    k = -acos(x*sqrt(1-r*r)/(r*sqrt(1-x*x)))
    out = []
    for theta, band in [(k, 1), (-pi-k, 0)]:
        A = np.exp(-1j*theta)*T
        _, V = np.linalg.eigh(A + A.conj().T)
        v = V[:, band]
        out.append(np.outer(v, v.conj()))
        assert abs((v.conj() @ (1j*(A.conj().T - A)) @ v).real
                   - speed(r)[1]) < 1e-12
    assert abs(np.trace(out[0] @ out[1]).real - (x/r)**2) < 1e-12
    return out


def kernel(T, t):
    # Finite ring, with at least 16*t cells. Inverse FFT gives U[n,0].
    N = 1 << (16*t - 1).bit_length()
    z = np.exp(-2j*pi*np.arange(N)/N)[:, None, None]
    E, V = np.linalg.eigh(z*T + z.conj()*T.conj().T)
    U = (V * np.exp(-1j*t*E)[:, None, :]) @ V.conj().transpose(0, 2, 1)
    K = np.fft.ifft(U, axis=0)
    assert abs(fsq(K) - 2) < 2e-11
    return K


def hit(K, centre, width, g=None, d=None):
    # Largest squared singular value between the two windows.
    cells = np.arange(width)
    block = K[centre + cells[:, None] - cells]
    if g is None:
        A = block.transpose(0, 2, 1, 3).reshape(2*width, 2*width)
    else:
        A = (block @ g) @ d.conj()
    return np.linalg.svd(A, compute_uv=False)[0]**2


def main():
    print("J=1, t=0.2, each edge weight w=0.125")
    print("       r         p1         p2         B    speed    grid")
    ref = sqrt(5/8)
    for r in (0., .25, .5, ref, .95, 1.):
        T = hop(r)
        assert np.max(abs(abs(T)**2/2 - .125)) < 1e-14
        S, B, C, p = local(T, .2)
        assert abs(S - 1) < 1e-12 and abs(8*B - r*r) < 1e-12
        c = speed(r)[1]
        grid = bandcheck(T)
        assert abs(c - grid) < 1e-6
        print(f"{r:8.5f} {p[6]:10.7f} {p[7]:10.7f} {B:9.7f} {c:8.5f} {grid:8.5f}")
    assert local(hop(0.), 7.)[3][7:].sum() < 1e-25
    Tbad = np.array([[1., 1.], [1., -1.]])/2
    S, B, C, _ = local(Tbad, .2)
    reject = S*S + 10*B - 3*C
    assert abs(reject - .5) < 1e-12
    assert abs(bandcheck(Tbad) - sqrt(2)) < 1e-7
    print(f"rank-two control: defect={reject:.4f}  naive={speed(sqrt(8*B))[1]:.5f}"
          f"  grid={bandcheck(Tbad):.5f}")

    T = hop(ref)
    p = local(T, .2)[3]
    lo, hi, a, b, u, v = inverse_interval(p, .2, 1e-6, 1.05)
    x, c = speed(ref)
    assert lo < 1 < hi and a < ref < b and u < c < v
    print("rank one, r=sqrt(5/8), synthetic eps=1e-6, Jmax=1.05")
    print(f"J=[{lo:.6f},{hi:.6f}]  r=[{a:.6f},{b:.6f}]  c=[{u:.6f},{v:.6f}]")

    P, Q = projectors(T, ref, x)
    def low(A):
        return np.linalg.eigh(A)[1][:, 0]
    m, g, d = low(P+Q), low(P), low(Q)
    floor = ((1-x/ref)/2)**2
    assert abs(max(abs(m.conj() @ M @ m)**2 for M in (P, Q)) - floor) < 1e-12
    assert max(abs(d.conj() @ M @ g) for M in (P, Q)) < 1e-12
    print(f"right edge c={c:.7f}  matched floor={floor:.7f}  crossed limit=0")
    print("time  width  both rails   matched   crossed  one cell  crossed tail >0.9c")
    for t in (256, 2048, 16384):
        K = kernel(T, t)
        n, w = round(c*t), round(4*t**.4)
        full, matched, crossed = hit(K, n, w), hit(K, n, w, m, m), hit(K, n, w, g, d)
        one = hit(K, n, 1)
        tail = fsq((K[int(.9*c*t)+1:len(K)//2] @ g) @ d.conj())
        print(f"{t:5} {w:6} {full:11.7f} {matched:9.7f} {crossed:9.7f}"
              f" {one:9.7f} {tail:18.7f}")
    assert full > .99 and abs(matched - floor) < .01
    assert crossed < .005 and one < .005 and tail > 1e-5


if __name__ == "__main__":
    main()
