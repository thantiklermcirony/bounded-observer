"""R397. Spin clock, synthetic Hamiltonians. Python 3, NumPy and SciPy.
No diagonalization of the unknown drift is used to specify the clock.
"""
import os
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"
from math import pi, cos, sin, sqrt, ceil
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.sparse import block_diag, csr_matrix, diags, eye, kron
from scipy.sparse.linalg import expm_multiply
from scipy.stats import binom

I = np.eye(2, dtype=complex)
X, Y, Z = I[::-1], np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])
norm = lambda a: np.linalg.norm(a, 2)


def angle(e):
    x, v = np.linalg.eigh(e)
    return (v*np.arccos(np.sqrt(np.clip(x, 0, 1)))) @ v.conj().T


def clock(n, length):
    # Site k+1, k entry is positive imaginary.
    k = np.arange(1, n+1)
    hop = .5j*pi/length*np.sqrt(k*(n+1-k))
    return diags((hop, hop.conj()), (-1, 1), shape=(n+1, n+1), format="csr")


def compile_clock(n, drift, stages):
    # stages = (duration, programmed addition, is a contact).
    ends = np.cumsum([w for w, _, _ in stages])
    length = ends[-1]
    switch = np.sin(pi*ends[:-1]/(2*length))**2
    index = np.searchsorted(switch, np.arange(n+1)/n, side="right")
    blocks = block_diag([csr_matrix(stages[j][1]) for j in index], format="csr")
    total = (kron(clock(n, length), eye(len(drift)), format="csr")
             + kron(eye(n+1), csr_matrix(drift), format="csr") + blocks)
    assert np.max(np.abs((total-total.getH()).data), initial=0.) < 1e-13
    return total, length


def compare(n, drift, stages):
    total, length = compile_clock(n, drift, stages)
    d = len(drift)
    # Columns are source basis inputs. Tape and clock both begin at zero.
    blank = np.eye(d, dtype=complex)[:, [0, d//2]]
    start = np.zeros(((n+1)*d, 2), dtype=complex)
    start[:d] = blank
    timed, ideal = blank, blank
    cost, var = 0., 0.
    for j, (w, b, contact) in enumerate(stages[:-1]):
        timed = expm(-1j*w*(drift+b)) @ timed
        ideal = expm(-1j*w*(b if contact else drift+b)) @ ideal
        cost += w*norm(drift) if contact else 0.
        var += norm(b-stages[j+1][1])
    assert norm(timed-ideal) <= cost + 1e-10
    spread = sqrt(8/pi)*length*var/sqrt(n)
    finish = length-stages[-1][0]
    samples = np.linspace(finish, length, 7)
    # Evolve to the read window separately. The nonzero-start interval
    # routine on this SciPy build failed the isometry check for large offsets.
    at_finish = expm_multiply(-1j*finish*total, start, traceA=0.)
    evolved = expm_multiply(-1j*total, at_finish, start=0., stop=length-finish,
                            num=len(samples), traceA=0.)
    if n == 24:
        assert norm(evolved[-1]-expm(-1j*length*total.toarray()) @ start) < 1e-10
    clock_max, full_max, tv_max = 0., 0., 0.
    def distribution(columns):
        psi = columns @ np.array([1., 1j])/sqrt(2)
        return np.sum(abs(psi.reshape(-1, d//2))**2, axis=0)
    for t, actual in zip(samples, evolved):
        assert norm(actual.conj().T @ actual-I) < 1e-9
        free = np.sqrt(binom.pmf(np.arange(n+1), n, sin(pi*t/(2*length))**2))
        tail = expm(-1j*(t-finish)*drift)
        expected = np.kron(free[:, None], tail @ timed)
        perfect = np.kron(free[:, None], tail @ ideal)
        clock_max = max(clock_max, norm(actual-expected))
        full_max = max(full_max, norm(actual-perfect))
        tv_max = max(tv_max, .5*np.sum(abs(distribution(actual)-distribution(ideal))))
    assert clock_max <= spread+1e-9 and tv_max <= full_max+1e-9
    assert full_max <= spread+cost+1e-9
    print("%4d  %.6f  %.6f  %.6f  %.6f" % (n, clock_max, full_max, tv_max, spread+cost))


def examples():
    print("Seven read times. Max isometry errors vs timed and instantaneous operations")
    print("N    clock     full      sample TV  uniform bound")
    print("One sharp Z read, unknown drift 0.03 X")
    stages = [(1., np.kron(pi*(I-Z)/4, Y), True), (.2, np.zeros((4,4)), False)]
    for n in (24, 96, 384):
        compare(n, np.kron(.03*X, I), stages)

    print("Two reads, sharp Z then unsharp X. Signed controls on a continuing source")
    w = .28
    b = np.kron(.35*Y, np.eye(4))
    stages = [(.17, b, False),
              (w, np.kron(pi*(I-Z)/4, np.kron(Y, I))/w, True),
              (.42, -b, False),
              (w, np.kron(angle(.5*I+.34*X), np.kron(I, Y))/w, True),
              (.22, np.zeros((8,8)), False)]
    for idx, h in enumerate((.23*X+.31*Z, -.31*Y+.17*Z), 1):
        print("Drift %d" % idx)
        for n in (24, 96, 384):
            compare(n, np.kron(h, np.eye(4)), stages)
    length = sum(x[0] for x in stages)
    var = sum(norm(a[1]-b[1]) for a, b in zip(stages, stages[1:]))
    target = .05
    n = ceil(8*length**2*var**2/(pi*target**2))
    print("For clock error <= 0.05 at these nominal widths, sufficient N = %d" % n)
    print("This count excludes the separate finite-duration drift error.")
    w = target/(2*2*.4)
    length, var = .59+2*w+.22, 4*.35+2*pi/w
    n = ceil(32*length**2*var**2/(pi*target**2))
    assert 2*.4*w+sqrt(8/pi)*length*var/sqrt(n) <= target
    print("For full error <= 0.05 at w = %.5f, drift norm <= 0.4, N = %d" % (w, n))


def pulse_synthesis():
    # Unknown-effect spectral variable. Compare the primitive rotation
    # circuit with the exact Lueders angle on each of 257 sample points.
    x = np.linspace(0., 1., 257)
    f = np.arccos(np.sqrt(x))
    target = np.cos(f)[:, None, None]*I-1j*np.sin(f)[:, None, None]*Y
    print("Linear-only contacts. Fejer order, rounds, max error, analytic bound")
    for m, r in ((8, 4), (32, 4), (128, 8)):
        approx = pi/4*np.ones_like(x)
        result = np.broadcast_to((I-1j*Y)/sqrt(2), target.shape)
        split_error = 0.
        for k in range(1, m, 2):  # Even coefficients vanish by reflection.
            def integrand(t):
                return (pi/2-t)*sin(2*t)*cos(k*pi*sin(t)**2)
            a = 2*(1-k/m)*quad(integrand, 0, pi/2, limit=300, epsabs=1e-12)[0]
            approx += a*np.cos(pi*k*x)
            split_error += a*a/(4*r)
            z = k*pi*x[:, None, None]/2
            u = np.cos(z)*I-1j*np.sin(z)*Z
            step = cos(a/(2*r))*I-1j*sin(a/(2*r))*Y
            pair = (u @ step @ u.conj()) @ (u.conj() @ step @ u)
            result = np.linalg.matrix_power(pair, r) @ result
        bound = 4*pi/(3*sqrt(m))
        ideal = np.cos(approx)[:, None, None]*I-1j*np.sin(approx)[:, None, None]*Y
        assert np.max(abs(f-approx)) <= bound
        assert np.max(np.linalg.norm(result-ideal, 2, axis=(1,2))) <= split_error+1e-10
        err = np.max(np.linalg.norm(result-target, 2, axis=(1,2)))
        assert err <= bound+split_error+1e-10
        print("%3d  %d  %.7f  %.7f" % (m, r, err, bound+split_error))


if __name__ == "__main__":
    examples()
    pulse_synthesis()
