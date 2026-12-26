"""A contact, a delay and a passive spin. NumPy only. See Example.md."""
import numpy as np


def sensor(K, delay, length, times):
    """Physical sites and both spin states. No channel rotation in this run."""
    d = len(K)
    sites = [("L", rail, x) for x in range(-length, 0) for rail in (0, 1)]
    sites += [("R", rail, x) for x in range(1, length+1) for rail in (0, 1)]
    sites += [("core", i) for i in range(d)]
    sites += [("ref", i) for i in range(delay+1)]
    index = {v: i for i, v in enumerate(sites)}
    size = 2*len(sites)
    rows, cols, val = [], [], []

    def term(v, w, g, flip=False):
        for bit in (0, 1):
            rows.append(2*index[v]+bit)
            cols.append(2*index[w]+(bit ^ int(flip)))
            val.append(g/2)  # Matrix used below is H/2.

    def bond(v, w, g=-1, flip=False):
        term(v, w, g, flip)
        term(w, v, g, flip)

    for side, xs in (("L", range(-length, -1)), ("R", range(1, length))):
        for x in xs:
            for i in (0, 1):
                if x in (-3, 2):
                    for j in (0, 1):
                        bond((side, i, x), (side, j, x+1), -(-1)**(i*j)/np.sqrt(2))
                else:
                    bond((side, i, x), (side, i, x+1), flip=(x == 3 and i == 0))
    bond(("L", 0, -1), ("core", 0), -1/np.sqrt(2))
    bond(("R", 0, 1), ("core", 0), -1/np.sqrt(2))
    for i, j in zip(*np.nonzero(K)):
        term(("core", i), ("core", j), K[i, j])
    bond(("L", 1, -1), ("ref", 0))
    bond(("R", 1, 1), ("ref", delay))
    for i in range(delay):
        bond(("ref", i), ("ref", i+1))
    rows, cols, val = map(np.array, (rows, cols, val))

    def multiply(u):
        return np.bincount(rows, weights=u[cols]*val, minlength=size)

    # Independent Chebyshev propagation on this finite sparse graph.
    # Fourier coefficients of exp(-2 i t cos(theta)) give cosine coefficients.
    times = np.asarray(times, dtype=float)
    angles = 2*np.pi*np.arange(4096)/4096
    coeff = np.fft.fft(np.exp(-2j*times[:, None]*np.cos(angles)), axis=1)/4096
    u = np.zeros(size)
    u[2*index[("L", 0, -3)]] = 1
    out = coeff[:, 0, None]*u
    v = multiply(u)
    for n in range(1, int(3*max(times))+61):
        out += 2*coeff[:, n, None]*v
        u, v = v, 2*multiply(v)-u
    assert np.max(np.abs(np.sum(abs(out)**2, axis=1)-1)) < 1e-11
    # Every occupied vertex has the spin indicated by the side of the cut.
    expected = np.array([v[0:2] == ("R", 0) and v[2] >= 4 for v in sites])
    assert np.max(abs(out[:, 2*np.arange(len(sites))+(~expected).astype(int)])) < 1e-13
    return np.sum(abs(out[:, 1::2])**2, axis=1)


def response(K, z):
    """T on the circle, from core equations with two identical contacts."""
    d = len(K)
    c = np.eye(d)[0]
    A = np.eye(d) + z[:, None, None]*K
    A += z[:, None, None]**2*(np.eye(d)-np.outer(c, c))
    return .5*(1-z*z)*np.linalg.inv(A)[:, 0, 0]


def integral(z, T, delay, times):
    """Outgoing wave on x >= 4. Half-grid shift changes phases, not moduli."""
    u = np.exp(2j*np.asarray(times)[:, None]*z.real)*(T+z**delay)/2
    out = np.fft.ifft(u, axis=1)
    return np.sum(abs(out[:, 7:len(z)//2])**2, axis=1)


def solve_from_clicks(probs):
    """Truncated series recovered solely from the measured settings."""
    t = 4*(np.r_[5/16, probs]-3/16)
    n = len(t)
    # F = 2T/(1 - z^2 + 2 z^2 T)
    den = np.r_[1., 0., 2*t[:-2]]
    if n > 2:
        den[2] -= 1
    f = np.zeros(n)
    for i in range(n):
        f[i] = 2*t[i]-den[1:i+1]@f[:i][::-1]
    # F = sum of mu_m (-z)^m/(1+z^2)^(m+1)
    from math import comb
    mu = np.zeros(n)
    for i in range(n):
        mu[i] = (-1)**i*f[i]
        for j in range(1, i//2+1):
            mu[i] -= (-1)**j*comb(i-j, j)*mu[i-2*j]
    d = n//2
    a = np.arange(d)
    h = a[:, None]+a
    W = np.linalg.inv(np.linalg.cholesky(mu[h]))
    poles = np.linalg.eigvalsh(W@mu[h+1]@W.T)
    weights = np.linalg.solve(poles[None, :]**a[:, None], mu[:d])
    return poles, weights


times = (3, 40, 120)
z = np.exp(2j*np.pi*(np.arange(16384)+.5)/16384)
print("One-site delay. Spin probability from finite physical graph, then limit.")
print(" K_cc   dim      t=3        t=40       t=120      limit")
bare = [np.array([[q]]) for q in (-1., -.5, 0., .5, 1.)]
side = np.array([[.5, -.28, 0.], [-.28, -.2, -.31], [0., -.31, .1]])
cases = bare + [side]
count = 0
for K in cases:
    assert np.max(abs(np.linalg.eigvalsh(K))) <= 1
    T = response(K, z)
    assert np.max(abs(T.real-abs(T)**2)) < 2e-12
    q = K[0, 0]
    for delay in (0, 1):
        p = sensor(K, delay, 520, times)
        b = integral(z, T, delay, times)
        assert np.max(abs(p-b)) < 2e-11
        count += len(times)
        limit = np.mean(abs(T+z**delay)**2)/8
        assert abs(limit-(5/16 if delay == 0 else 3/16-q/8)) < 2e-12
        if delay:
            print("%5.2f   %3d  " % (q, len(K)) + " ".join("%10.7f" % x for x in [*p, limit]))
        elif len(K) == 1:
            assert np.max(abs(sensor(-K, 0, 520, times)-p)) < 1e-12
print(count, "finite graph vs integral comparisons passed. Equal-arm sign blindness checked.")

T = response(side, z)
probs = [np.mean(abs(T+z**r)**2)/8 for r in range(1, 6)]
print("Five limiting probabilities:", " ".join("%.8f" % x for x in probs))
vals, weights = solve_from_clicks(probs)
e, V = np.linalg.eigh(side)
assert np.max(abs(vals-e)) < 1e-10 and np.max(abs(weights-V[0]**2)) < 1e-10
print("Recovered energy / contact weight")
for a, b in zip(vals, weights):
    print("% .9f   %.9f" % (a, b))
print("Reconstruction uses limiting probabilities, not the finite-time data above.")

# Test the winding identity and the probability inversion on further Jacobi chains.
rng = np.random.default_rng(208)
count = 0
for d in (1, 2, 3, 4):
    for trial in range(4):
        K = np.diag(rng.uniform(-.2, .2, d))
        B = np.diag(rng.uniform(.25, .36, d-1), 1)
        K += B+B.T
        assert np.linalg.norm(K, 2) < 1
        T = response(K, z)
        probs = [np.mean(abs(T+z**r)**2)/8 for r in range(1, 2*d)]
        vals, weights = solve_from_clicks(probs)
        e, V = np.linalg.eigh(K)
        assert np.max(abs(vals-e)) < 1e-8 and np.max(abs(weights-V[0]**2)) < 1e-8
        w = np.fft.fft(2*T-1)/len(T)
        assert abs(np.arange(len(w))@(abs(w)**2)-2*d) < 1e-8
        count += 1
print(count, "additional inversions and winding checks passed.")

# Last-site detuning is invisible to all preceding delays.
other = side.copy()
other[-1, -1] += .25
assert np.linalg.norm(other, 2) < 1
delta = response(other, z)-response(side, z)
dp = np.array([np.mean((delta*z**(-r)).real)/4 for r in range(1, 6)])
assert np.max(abs(dp[:-1])) < 1.e-13
assert abs(dp[-1]+.25*(.28*.31)**2/8) < 1.e-13
print("Last site shifted by 0.25: delays 1-4 blind, delay 5 change % .9f." % dp[-1])
