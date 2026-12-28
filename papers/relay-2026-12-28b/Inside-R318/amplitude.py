"""Exact product-state expectations in one dimension and a pinned-cube check.

Run with python -B amplitude.py. The variational search is numerical only.
"""

import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np


def check(x, y, atol=2e-12):
    np.testing.assert_allclose(x, y, atol=atol, rtol=0)


def search(fun):
    """Compare a small grid and refine the best bracket by golden section."""
    grid = np.linspace(0, .5, 17)
    values = [fun(x) for x in grid]
    pos = int(np.argmax(values))
    low, high = grid[max(pos-1, 0)], grid[min(pos+1, len(grid)-1)]
    frac = (np.sqrt(5)-1)/2
    x, y = high-frac*(high-low), low+frac*(high-low)
    fx, fy = fun(x), fun(y)
    for _ in range(36):
        if fx > fy:
            high, y, fy = y, x, fx
            x = high-frac*(high-low)
            fx = fun(x)
        else:
            low, x, fx = x, y, fy
            y = low+frac*(high-low)
            fy = fun(y)
    return max((fx, x), (fy, y), (values[pos], grid[pos]))


def trial(L, P, b):
    """Positive amounts are energy lowerings per vertex on just one copy."""
    assert L >= 6 and 0 < abs(P) <= 1/4 and b != 0
    g = np.sin(np.pi/L)**2
    s = g*abs(P*b)
    root = np.cbrt(s)
    scale = s*root
    assert root/2 <= 1/4
    f = np.sqrt(2)*np.cos(2*np.pi*np.arange(L)/L)
    ff = f*f
    n = 1+P*f
    n1 = np.roll(n, -1)
    a = (n+n1)/2
    ha = 1/np.mean(1/a)
    hn = 1/np.mean(1/n)
    # Avoid subtracting two nearly equal harmonic means at large L.
    excess = b*b*ha*hn*np.mean((n1-n)**2/(n*n1*a))/8
    if L <= 1024:
        check(excess, b*b*(ha-hn)/2)
    flux = b*ha/a
    check(np.mean(flux), b)
    quartic = np.mean(a*(ff**2+np.roll(ff**2, -1))+4*n*ff**2)
    check(quartic, 9)
    check(np.mean(ff*a), 1)
    check(np.mean(a*np.diff(f, append=f[0])**2), 4*g)
    factor = -np.sign(P*b)
    coeff = np.sqrt(2)*s*ha*ff/a
    pin = n[0]*ff[0]/L**3

    def gain(C):
        r = C*root
        c = np.sqrt(1-r*r*ff)
        coh = f*c
        diffuse = np.mean(a*(coh-np.roll(coh, -1))**2)
        spin = r*r*(diffuse+pin) + r**4*quartic
        coupling = -r*np.mean(coeff*c)
        if L <= 128:
            # Original two-qubit bond expectations and field expectation.
            one = factor*r*f
            number, flip = one**2, one*c
            along = number + np.roll(number, -1) - 2*flip*np.roll(flip, -1)
            across = 2*number-2*flip**2
            check(spin, np.mean(a*along+2*n*across)+n[0]*number[0]/L**3)
            check(coupling, P*g*np.mean(f*flux*2*flip)/np.sqrt(2))
        return -(spin+coupling)/scale

    weak = gain(1/32)
    strong = gain(1/8)
    if abs(P*b) >= np.sqrt(g):
        assert weak > 1/32 and strong > 1/16
    best, C = search(gain)
    assert best >= max(0., weak, strong)-1e-12
    return (s, g*P*P*b*b, excess, weak*scale, strong*scale, C, best*scale)


def neumann(R):
    """Check pin bounds using path cosine eigenvectors and direct diagonalization."""
    volume = R**3
    j = np.arange(R)
    q = np.sqrt(2/R)*np.cos(np.pi/R*np.outer(j+.5, j))
    q[:, 0] = 1/np.sqrt(R)
    eig = 4*np.sin(np.pi*j/(2*R))**2
    check(q.T@q, np.eye(R))
    eig3 = (eig[:, None, None]+eig[None, :, None]+eig[None, None, :]).ravel()
    basis = np.kron(q, np.kron(q, q))
    green = (basis[:, 1:]**2)@(1/eig3[1:])
    shell = np.sum(24+2/j[1:]**2)/(4*R)
    assert green.max() <= shell <= 6-5/R
    assert green.max()+1/(volume*eig[1]) < 6
    path = np.diff(np.eye(R), axis=0)
    lap = path.T@path
    eye = np.eye(R)
    h = (np.kron(lap, np.kron(eye, eye))+np.kron(eye, np.kron(lap, eye))
         + np.kron(eye, np.kron(eye, lap)))
    check(h@basis, basis*eig3)
    # Direct spectra for a corner pin only. The Green bound tests every vertex.
    hard = volume*np.linalg.eigvalsh(h[1:, 1:])[0]
    h[0, 0] += 1
    soft = volume*np.linalg.eigvalsh(h)[0]
    assert hard > 1/6 and soft > 1/7
    print(f"{R:2d}  {green.max():.7f}  {shell:.7f}  {hard:.7f}  {soft:.7f}")


if __name__ == "__main__":
    P, b = 0.2, 0.5
    print("One transverse corner copy, P=0.2, b=0.5, cosine, unit pin at vertex zero")
    print("s=g|Pb|, r=C s^(1/3), positive G is the energy lowering per vertex")
    print("Numeric search in 0 <= C <= 1/2. Each trial uses the exact product expectation.")
    print("     L    g P^2 b^2     excess       G(1/32)      G(1/8)        G(best)     C(best)   G(best)/s^(4/3)  G(best)/excess")
    for L in (8, 16, 32, 64, 128, 512, 2048, 8192, 32768, 131072, 524288):
        s, scale, exc, weak, strong, C, gain = trial(L, P, b)
        print(f"{L:6d}  {scale:.5e}  {exc:.5e}  {weak:.5e}  {strong:.5e}  "
              f"{gain:.5e}  {C:.6f}      {gain/s**(4/3):.7f}       {gain/exc:.7f}")
    h = np.sqrt(1-2*P*P)
    A = 2*np.sqrt(2)/(1+h)
    c = np.cbrt(A/36)
    print(f"Large-L predictions    C={c:.7f}    G(best)/s^(4/3)={.75*A*c:.7f}    "
          f"excess/(g P^2 b^2)={.5/h:.7f}")
    check(C, c, 0.001)
    check(gain/s**(4/3), .75*A*c, 0.001)
    check(exc/scale, .5/h, 1e-8)
    for L in (32, 64, 129):
        for P in (-.25, .125, .25):
            for b in (-1., np.sin(np.pi/L)/abs(P)):
                trial(L, P, b)
    print("Also checked signs, odd size and the |Pb|=sqrt(g) boundary.")
    print()
    print("Neumann cube. Gmax over all pin sites. Gaps for hard and unit soft corner pins.")
    print(" R  Gmax       shell      V*hard     V*soft")
    for side in (2, 3, 4, 5, 6, 8):
        neumann(side)
    print("All checks passed. Floating-point values, no certified interval optimization.")
