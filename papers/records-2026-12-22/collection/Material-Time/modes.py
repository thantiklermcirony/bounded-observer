"""Numerical shell sums for Modes.md. Python 3 with NumPy and SciPy."""
from math import factorial, pi, sqrt, prod

import numpy as np
from scipy.fft import irfft, next_fast_len, rfft

SIDE, R, N = 48, 3/32, 3072
UNIT = 2*pi/SIDE
J = 32
RADII = (0, 32, 64, 128, 192, 256, 320, 384, 512, 768, 1024,
         1536, 2048, 2560, N)


def shell_counts(n):
    """Counts for all shells |index|^2 <= n^2. Zero-pad the entire cube."""
    size = next_fast_len(3*n*n + 1, real=True)
    theta = np.zeros(size)
    theta[np.arange(1, n+1)**2] = 2
    theta[0] = 1
    spectrum = rfft(theta, overwrite_x=True)
    del theta
    spectrum **= 3
    raw = irfft(spectrum, n=size, overwrite_x=True)
    del spectrum
    counts = np.rint(raw).astype(np.int32)
    residue = np.max(abs(raw - counts))
    del raw
    assert residue < 1e-4 and counts.min() >= 0
    assert counts.sum(dtype=np.int64) == (2*n+1)**3
    assert counts[0] == 1 and not np.any(counts[1:] % 2)
    assert not np.any(counts[3*n*n+1:])
    # Independent integer convolution up to radius 256.
    m = min(256, n)
    poly = np.zeros(m*m+1, dtype=np.int64)
    poly[0] = 1
    for _ in range(3):
        nxt = poly.copy()
        for i in range(1, m+1):
            nxt[i*i:] += 2*poly[:-i*i]
        poly = nxt
    assert np.array_equal(counts[:m*m+1], poly)
    print(f"FFT length {size}, maximum distance to nearest integer {residue:.3g}")
    print(f"Integer convolution through radius {m} agrees. Cube total {(2*n+1)**3}.")
    return counts[:n*n+1].copy()


def factor(t):
    """Product of the unit interval and 3-ball transforms."""
    u = np.sin(t)/t
    if np.max(t) < 0.025:
        z = t*t
        return u*(1+z*(-1/10+z*(1/280-z/15120)))
    # B(t) = 3(sin(t)-t cos(t))/t^3. Use the power series near 0.
    out = np.empty_like(t)
    small = t < .5
    if np.any(small):
        z = t[small]**2
        poly = 0.
        for j in range(8, -1, -1):
            poly = 3*(-1)**j/((2*j+3)*factorial(2*j+1)) + z*poly
        out[small] = poly
    big = ~small
    out[big] = 3*(u[big]-np.cos(t[big]))/t[big]**2
    return u*out


def sums(counts):
    tables = {j: np.zeros((len(RADII), 2)) for j in (8, 16, J)}
    for table in tables.values():
        table[0, 1] = (.5 + 9*7**2/8)/SIDE**3
    for row, (lo, hi) in enumerate(zip(RADII, RADII[1:]), 1):
        for start in range(lo*lo+1, hi*hi+1, 131072):
            end = min(start+131072, hi*hi+1)
            multiplicities = counts[start:end]
            shells = np.flatnonzero(multiplicities)
            if not shells.size:
                continue
            k = UNIT*np.sqrt(shells+start)
            omega = np.sqrt(1+k*k)
            weight = multiplicities[shells]/SIDE**3
            s2 = np.sin(7*k)**2
            c = weight*k*k*s2/(16*omega)
            v = weight*(np.cos(7*k)**2/(2*omega)+9*omega*s2/(8*k*k))
            t = R*k/2
            amp = np.ones_like(t)
            for j in range(1, J+1):
                amp *= factor(t)
                if j in tables:
                    tables[j][row] += ((c*amp**2).sum(), (v*amp**2).sum())
                t *= .5
    return tables


def tails():
    """Analytic majorants evaluated numerically. These exclude roundoff."""
    t = R*UNIT*N/2
    assert t/8 > 1.2
    w = prod((4/(t/2**j)**3)**2 for j in range(4))
    d = sqrt(3)/2

    def lattice(p):
        return 4*pi*(N-d)**3*((N+d)/(N-d))**p/(p-3)

    print("Analytic estimates for the exact sums, evaluated in binary64")
    print("Omitted product relative to partial weight <= %.5g" %
          ((32/45)*t*t*4.**(-J)))
    print("Omitted lattice contribution <= %.5g   %.5g" %
          (w*UNIT*N*lattice(23)/(16*SIDE**3), w*2*lattice(25)/(UNIT*N*SIDE**3)))


def main():
    print(f"Side {SIDE}, radii {R}, pulse centre 7, shell cutoff {N}")
    tables = sums(shell_counts(N))
    print("Product length    C                         V_corr")
    for j, table in tables.items():
        print(f"{j:14}   {table[:,0].sum():22.13f}  {table[:,1].sum():22.13f}")
    table = tables[J]
    total = table.sum(axis=0)
    print("Bands in integer radius (lo,hi], except the first row at 0")
    print("  lo   hi   kappa_max     C increment     V increment    cum C %   cum V %")
    for i, (hi, row, acc) in enumerate(zip(RADII, table, table.cumsum(axis=0))):
        lo = RADII[max(0, i-1)]
        print(f"{lo:4} {hi:4}  {UNIT*hi:10.4f}   {row[0]:13.6g}   {row[1]:13.6g}"
              f"  {100*acc[0]/total[0]:9.5f} {100*acc[1]/total[1]:9.5f}")
    print("Cumulative sums at selected radial cutoffs")
    for hi in (512, 1024, 1536, 2048, 2560, N):
        c, v = table[:RADII.index(hi)+1].sum(axis=0)
        print(f"{hi:4}  {c:21.12f}  {v:21.12f}")
    print("Square roots %.10f   %.10f" % tuple(np.sqrt(total)))
    print("Half-visibility coefficients %.10f   %.10f" %
          tuple(np.sqrt(np.log(2)/(2*total))))
    tails()


if __name__ == "__main__":
    main()
