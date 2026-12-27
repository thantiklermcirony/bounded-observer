"""R239 group rotor. NumPy only. The short FFT comparison has finite cutoffs."""
import os
for _name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[_name] = "1"
from math import pi, cos, sqrt, comb, exp
import numpy as np


def rotor(n):
    z = np.arange(-n, n + 1, dtype=float)
    a = .5 * np.sqrt((n - z[:-1]) * (n + z[:-1] + 1))
    freq, vec = np.linalg.eigh(np.diag(a, 1) + np.diag(a, -1))
    def twist(u):
        return (vec * np.exp(-.5j * u / n * freq**2)) @ vec.T
    return z, twist


def algebra(n):
    z, twist = rotor(n)
    u = twist(pi * n)
    eye = np.eye(2*n + 1)
    assert np.max(abs(u - ((1-1j)*eye + (1+1j)*(-1)**n*eye[::-1])/2)) < 2e-10
    x, weight = np.polynomial.legendre.leggauss(n + 2)
    for a in (-1, 1):
        pole = eye[a*n + n]
        p = (1 + a*x)/2
        for j in range(2*n + 1):
            density = (2*n + 1)*comb(2*n, j)*p**j*(1-p)**(2*n-j)/2
            assert abs(weight @ density - 1) < 1e-10
            mu = a*(j-n)/(n+1)
            assert abs(weight @ (x*density) - mu) < 1e-10
            assert abs(weight @ ((x-mu)**2*density) - (1-mu**2)/(2*n+3)) < 1e-10
        for v in (0., .1, -2., 7., .5*sqrt(n), 1.75*n, 5.9*n):
            tv = twist(v)
            pulled = tv.conj().T @ ((z/n)[:, None] * tv)
            bracket = pulled*(z[:, None]-z)/n
            assert np.linalg.norm(bracket, 2) <= (1+2*abs(v))/n + 1e-10
            w = tv @ pole
            moment = a*cos(v/(2*n))**(2*n-1)
            second = 1/(2*n) + (2*n-1)/(4*n)*(1+cos(v/n)**(2*n-2))
            assert abs(abs(w)**2 @ (z/n) - moment) < 1e-10
            assert abs(abs(w)**2 @ (z/n)**2 - second) < 1e-10
            assert np.linalg.norm((z/n-a)*w) <= sqrt(.5*v**2 + .25*v**4)/n + 1e-10
            for k in (-2, 0, 2):
                phased = (u @ pole)*np.exp(1j*pi*k*z/(4*n))
                out = twist(pi*n+v) @ phased
                got = abs(out)**2 @ (a*z/(n+1))
                target = (1 if k else -1)*a*moment*n/(n+1)
                assert abs(got - target) < 1e-10


def propagation(n, k, grid=256, steps=64, box=20, extent=8):
    """Co-moving frame y=chi-v, focused Gaussian, Strang splitting.
    Free propagation outside -extent <= v <= 1+extent. Joint evolution inside.
    The final envelope unitary drops out of the orientation probability.
    """
    z, twist = rotor(n)
    dt = 1/steps
    y = np.arange(grid) * (box/grid) - box/2
    w = np.fft.fftfreq(grid, d=box/grid)*2*pi
    q = 1-1j*extent/n
    f = np.exp(-y*y/(2*q))/np.sqrt(q)
    psi = twist(pi*n-extent)[:, -1, None]*(f/np.linalg.norm(f))
    def free(h):
        rot = twist(h)
        phase = np.exp(-.5j*h/n*w*w)
        def step(x):
            return rot @ np.fft.ifft(np.fft.fft(x)*phase)
        return step
    full, half = free(dt), free(dt/2)
    psi = half(psi)
    nsteps = (2*extent+1)*steps
    for j in range(nsteps):
        chi = y-extent+(j+.5)*dt
        g = 2*pi/3 * np.sin(pi*np.clip(chi, 0, 1))**4
        psi *= np.exp(1j*dt/n*(k*z[:, None]*g - .5*k*k*g*g))
        psi = (full if j+1 < nsteps else half)(psi)
    out = twist(pi*n-extent-1) @ psi
    weights = np.sum(abs(out)**2, axis=1)
    assert abs(np.sum(weights)-1) < 1e-9
    signal = weights @ z/(n+1)
    return .5*(1-(1 if k else -1)*signal)


for n in (1, 2, 3, 5, 8, 13, 32, 63):
    algebra(n)
print("Group rotor | both alignments, three sign sums, seven times, eight spins")
print("Twist, orientation integral, first and second moments, error bound passed")
print("Conditional orientation variance and free readout commutator bound passed")
print("Clock FFT | approximate wrong probability at u=2*pi*N | finite box and time cut")
print(" N       k=-2       k=0       k=+2    ideal")
for n in (8, 16, 32):
    row = [propagation(n, k) for k in (-2, 0, 2)]
    ideal = 1/(2*(n+1))
    assert abs(row[1]-ideal) < 1e-9
    assert max(row) < .5
    print(f"{n:2d}", *(f"{x:10.6f}" for x in row+[ideal]))
    if n == 8:
        fine = propagation(n, 2, 512, 128)
        coarse = row[2]
assert abs(fine-coarse) < 1e-4
print(f"N=8 k=+2 doubled grid and halved step {fine:.6f} (same box and time cut)")
wide = propagation(8, 2, 512, 64, box=40, extent=14)
print(f"N=8 k=+2 doubled box with -14 <= v <= 15 {wide:.6f} (original spacing and step)")
print("Ideal scaled timing offset v=sqrt(N) | contrast")
for n in (16, 256, 4096, 65536):
    c = n/(n+1)*cos(.5/sqrt(n))**(2*n-1)
    print(f"{n:6d} {c:.7f}")
print(f" limit {exp(-.25):.7f}")
