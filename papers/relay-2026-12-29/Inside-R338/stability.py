"""R338. Finite interacting storage check. Python 3 and NumPy."""
from math import isqrt, pi, sin, sqrt
import numpy as np

def lattice_limits():
    # Prove |(sqrt(m)+sqrt(n))/(r sqrt(3))-sqrt(2)| > 1/40
    # with integer lower and upper bounds on the square roots.
    def norm(a, b):
        return a*a + a*b + b*b
    unit = 10**9
    def root(n):
        return isqrt(n*unit*unit)
    for r in (1, 2):
        count, best = 0, (10.,)
        for a in range(-7, 8):
            for b in range(-7, 8):
                m, n = norm(a, b), norm(1-a, -b)
                # Compare |sqrt(m)+sqrt(n) - r sqrt(6)| to r sqrt(3)/40.
                below = r*root(6) - (root(m) + root(n) + 2)
                above = root(m) + root(n) - r*(root(6)+1)
                assert 40*max(below, above) > r*(root(3)+1)
                best = min(best, (abs((sqrt(m)+sqrt(n))/(r*sqrt(3))-sqrt(2)), a, b))
                count += 1
        print(f"r={r}  {count} integer interval checks passed. Minimum about {best[0]:.9f} at {best[1:]}")

def face(x, y):
    z = 1 + np.exp(1j*x) + np.exp(-1j*y)
    u = np.abs(z)
    t = 4*(np.sin(x/2)**2 + np.sin(y/2)**2 + np.sin((x+y)/2)**2)
    w, W = np.sqrt(t/(3+u)), np.sqrt(3+u)
    # Overlaps of the marked face difference (1,-exp(-iy)) with
    # the acoustic and optical site eigenvectors, including both signs.
    phase = z/np.where(u > 1.e-12, u, 1.)
    a = np.where(u > 1.e-12, np.abs(phase-np.exp(-1j*y))**2/2, 1.)
    a = np.clip(a, 0, 2)
    return ((w, a/2), (-w, a/2), (W, 1-a/2), (-W, 1-a/2))

def channel(n, j, simulate=False):
    h = 2*pi*j/n
    dx = 2*sin(h/2)
    E = sqrt(2)*dx
    p = np.arange(n)*(2*pi/n)
    x, y = p[:, None], p[None, :]
    p1, p2 = face(x, y), face(h-x, -y)
    resonant = np.zeros((n, n), bool)
    nearest, weight, total = 100., 0., 0.
    energies, couplings = [], []
    for a, A in p1:
        for b, B in p2:
            energy, sq = a+b, A*B*(dx/n)**2
            delta = np.abs(energy-E)/h
            nearest = min(nearest, np.min(delta))
            resonant |= delta <= .2
            weight += sq[delta <= .2].sum()
            total += sq.sum()
            if simulate:
                energies.extend(energy.ravel())
                couplings.extend(np.sqrt(sq.ravel()))
    assert abs(total - 4*dx*dx) < 1.e-11
    if h <= .1:
        assert resonant.sum() <= 5*(47*j)**2
        assert sqrt(weight) <= 34*h*h
    if simulate:
        # Keep all 16 signed band pairs at every p. Uncoupled zero
        # weight leaves can be left in without affecting any amplitude.
        g = .01
        K = np.diag([0., 0.] + energies)
        K[0, 1] = K[1, 0] = E
        K[0, 2:] = K[2:, 0] = g*np.array(couplings)
        lam, U = np.linalg.eigh(K)
        coeff = (U[0, :] + U[1, :])**2/2
        assert abs(coeff.sum()-1) < 1.e-12
        envelope = max(0., 2*max(coeff)-1)**2
        survival = abs(np.exp(-1j*np.linspace(0, 500, 1001)[:, None]*lam)@coeff)**2
        assert min(survival) >= envelope-1.e-11
        print(f"n={n}  dimension={len(K)}  g={g}  spectral lower estimate={envelope:.10f}  sampled min={min(survival):.10f}")
    else:
        print(f"{n:4d}  {j:3d}   {h:.6f}   {nearest:.9f}     {resonant.sum():6d}       {sqrt(weight)/h**2:.7f}")

if __name__ == "__main__":
    print("Limiting gaps on the fundamental mode. Only this first check uses exact arithmetic.")
    lattice_limits()
    print("\nFree pair spectrum, including optical and negative branches")
    print("   n    j       h       min gap/h    near momenta   ||near T||/h^2")
    for size in (72, 144, 288, 576):
        channel(size, 1)
    for mult in (2, 4, 8):
        channel(72*mult, mult)
    print("\nFull coupled momentum block. Small grids outside the h <= 0.1 estimate.")
    for size in (3, 6):
        channel(size, 1, True)
