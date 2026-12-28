"""R312. Fixed cubic lattice, periodic zero-flux photon sector. NumPy only.
Compare the analytic two-photon response to direct oscillator spectra.
The lengths are numbers of sites per side. Sources have unit mean square.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
from itertools import product
from math import pi, log
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def cross(n):
    x, y, z = n
    return np.array([[0., -z, y], [z, 0., -x], [-y, x, 0.]])


def small_sum(L, mode):
    k = 2*pi*np.array(mode)/L
    c = np.cos(k/2)
    E = np.diag(c)
    B = np.diag(np.roll(c, 1)*np.roll(c, -1))
    W = 1 - np.sum(E*E+B*B)/6
    R = e0 = 0.
    for idx in product(range(L), repeat=3):
        p = 2*pi*np.array(idx)/L
        a, b = 2*np.sin(p/2), 2*np.sin((k-p)/2)
        u, v = np.linalg.norm(a), np.linalg.norm(b)
        e0 += u
        if min(u, v) < 1e-12:
            continue
        n, m = a/u, b/v
        U, V = np.eye(3)-np.outer(n, n), np.eye(3)-np.outer(m, m)
        M = U@E@V + cross(n).T@B@cross(m)
        R += u*v/(u+v)*np.sum(M*M)
    return e0/L**3, W, R/(8*L**3)


def axis_sum(L):
    """First axial Fourier mode. Two polarization entries in the p,k plane
and normal to it. Opposite transverse momenta make cross terms vanish."""
    t = 2*np.sin(pi*np.arange(L)/L)
    perp = t[:, None]**2+t[None, :]**2
    R = e0 = 0.
    c = np.cos(pi/L)
    for j in range(L):
        a, b = t[j], 2*np.sin(pi*(1-j)/L)
        u, v = np.sqrt(a*a+perp), np.sqrt(b*b+perp)
        e0 += np.sum(u)
        uv = u*v
        inv = np.divide(1., uv, out=np.zeros_like(uv), where=uv > 0)
        z, r = a*b*inv, perp*inv
        R += np.sum(uv/(u+v)*((1-r+c*z)**2+(z+c*(1-r))**2))
    return e0/L**3, (1-c*c)/2, R/(8*L**3)


def curl_basis(L):
    """Real edge incidence to faces, then remove gradients and harmonics."""
    V = L**3
    C = np.zeros((3*V, 3*V))
    shifts = [np.roll(np.arange(V).reshape((L,)*3), -1, i).ravel()
              for i in range(3)]
    for i in range(3):
        j, k = (i+1)%3, (i+2)%3
        for x in range(V):
            C[i*V+x, k*V+shifts[j][x]] += 1
            C[i*V+x, k*V+x] -= 1
            C[i*V+x, j*V+shifts[k][x]] -= 1
            C[i*V+x, j*V+x] += 1
    _, s, vt = np.linalg.svd(C)
    S = vt[s > 1.e-8].T
    assert S.shape == (3*V, 2*(V-1))
    return S, C@S


def avg(a, directions):
    for i in directions:
        a = (a+np.roll(a, -1, axis=i))/2
    return a


def energy(S, CS, N, a, r, s):
    def coefficient(directions):
        lapse = avg(N*a**r, directions)/avg(a**r, directions)
        length = avg(a**s, directions)**(1/s)
        return (lapse/length).ravel()
    electric = np.concatenate([coefficient([i]) for i in range(3)])
    magnetic = np.concatenate([coefficient([(i+1)%3, (i+2)%3]) for i in range(3)])
    K = S.T @ (electric[:, None]*S)
    D = CS.T @ (magnetic[:, None]*CS)
    T = np.linalg.cholesky(K)
    frequencies = np.sqrt(np.linalg.eigvalsh(T.T@D@T))
    return .5*np.mean(frequencies)*len(frequencies)/N.size


def compare():
    checks = 0
    for L, mode in ((3, (1, 0, 0)), (4, (1, 1, 0)), (4, (1, -1, 1))):
        e0, W, R = small_sum(L, mode)
        S, CS = curl_basis(L)
        u = np.sqrt(2)*np.cos((2*pi/L)*np.einsum('i,ixyz->xyz', mode,
                                                          np.indices((L,)*3)))
        assert abs(np.mean(u*u)-1) < 1.e-12 and R > 0
        for r, s in ((-1, -1), (0, 1), (-3, 1), (1, -3)):
            for P, Q in ((1, 0), (0, 1), (1, 1), (1, -1)):
                def f(t):
                    return energy(S, CS, 1+t*P*u, 1-t*Q*u, r, s)
                def coef(t):
                    return (f(t)+f(-t)-2*e0)/(2*t*t)
                direct = (4*coef(.002)-coef(.004))/3
                predicted = (e0*(P*Q+Q*Q-W*((r+1)*P*Q+(s+1)*Q*Q/2))
                             - R*(P+Q)**2)
                assert abs(direct-predicted) < 2.e-8, (direct, predicted)
                checks += 1
    print(f"Direct finite oscillator spectra, {checks} comparisons, error < 2e-8.")


def main():
    compare()
    for L in (3, 4, 6, 8):
        np.testing.assert_allclose(axis_sum(L), small_sum(L, (1, 0, 0)),
                                   atol=1.e-13, rtol=0.)
    print("First axial mode k=2pi/L. Mixed slopes after uniform subtraction.")
    print("   L        e0         R/k^2       R/k^4    ratio first    r=-3,s=1     r=1,s=-3")
    values = []
    for L in (8, 16, 32, 64, 128, 256):
        e0, W, R = axis_sum(L)
        k = 2*pi/L
        vals = [(-2*R-e0*W*(r+1))/k**2 for r in (-1, -3, 1)]
        assert R > 0 and vals[1] > 0 > vals[2]
        print(f"{L:4d}  {e0:.7f}  {R/k**2:12.8f}  {R/k**4:10.7f}"
              + "".join(f"{x:13.8f}" for x in vals))
        values.append(R/k**4)
    slope = (values[-1]-values[-2])/log(2)
    theory = 1/(120*pi*pi)
    print(f"Last doubling log slope {slope:.9f}, predicted {theory:.9f}.")
    assert abs(slope/theory-1) < .02


if __name__ == "__main__":
    main()
