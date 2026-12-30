"""R413 Timing.md. Deterministic synthetic checks, Python 3.11 and NumPy."""
from math import asin, ceil, cos, exp, log, log1p, pi, sin, sqrt
import numpy as np


def close(x, y, tol=3.e-10):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0.)


def angle(z):
    return np.arccos(np.clip(1-np.abs(1-z), -1., 1.))


def cap(a):
    return 1-np.cos(np.minimum(pi, a))


def geometry(rng):
    # Choose overlap deficits, then choose the full allowable complex phase
    # of each deficit. The last side can attain the Cauchy-Schwarz disk edge.
    n = 100000
    u, v = rng.uniform(1e-5, pi-1e-5, (2, n))
    v *= (pi-u)/pi
    a, b = 1-np.cos(u), 1-np.cos(v)
    alpha = rng.uniform(-1, 1, n)*np.arccos(a/2)
    beta = rng.uniform(-1, 1, n)*np.arccos(b/2)
    p, q = 1-a*np.exp(1j*alpha), 1-b*np.exp(1j*beta)
    edge = np.abs(1-p*q)+np.sqrt(np.maximum(0, (1-abs(p)**2)*(1-abs(q)**2)))
    assert max(edge-cap(u+v)) < 1e-10
    close(np.abs(1-np.cos(u)*np.cos(v))+np.sin(u)*np.sin(v), cap(u+v))
    # Check the algebraic remainder away from vanishing denominators.
    ok = np.minimum(np.sin(u), np.sin(v)) > .01
    s, t = np.sin(u[ok]), np.sin(v[ok])
    A, a, b = (a+b-a*b)[ok], a[ok], b[ok]
    r = a*t/(b*s)
    X, Y = np.sqrt(1-np.cos(alpha[ok])), np.sqrt(1-np.cos(beta[ok]))
    left = a*t/s*X**2+b*s/t*Y**2-a*b/A*((b-1)*X**2+(a-1)*Y**2+2*X*Y)
    right = a*b/A*((np.sqrt(r)*X-Y/np.sqrt(r))**2+np.sin(u[ok]+v[ok])*(X**2/s+Y**2/t))
    close(left, right)
    # Two radial points on the ball with the complex hyperbolic normalization.
    w = p[:200]
    lam = 1-1e-10
    G = 2*np.arctanh(lam)-np.arccosh(abs(1-lam**2*w)/(1-lam**2))
    close(2*np.exp(-G), abs(1-w), 2e-9)
    print("100,000 complex triangle disks, real saturations and radial limit passed.")


def products(rng):
    n = 0
    for dim in (2, 3, 5):
        for count in (2, 3, 5, 9):
            for _ in range(50):
                word = np.eye(dim)
                total = 0.
                for i in range(count):
                    z = rng.normal(size=(dim, dim))+1j*rng.normal(size=(dim, dim))
                    V = np.linalg.qr(z)[0]
                    eig = (1-rng.uniform(0, .09, dim)/count)*np.exp(1j*rng.uniform(-1, 1, dim)/count)
                    T = (V*eig)@V.conj().T
                    if i % 2:
                        T = T@np.diag(np.linspace(1, .65, dim))
                    word = word@T
                    total += angle(T[0, 0])
                assert abs(1-word[0, 0]) <= cap(total)+2e-12
                n += 1
    print(f"{n} noncommuting contraction products passed.")


def ticks(rng):
    grids = (1, 2, 3, 4, 8, 17, 64, 125)
    for h in grids:
        theta = np.linspace(0, pi, 4097)
        p = np.sin(np.outer(theta, np.arange(1, h+1))/2)**2
        assert np.all(p.max(axis=1) <= 3*p.mean(axis=1)+1e-13)
    h = 100000
    small = np.sin(.0001*np.arange(1, h+1)/h)**2
    assert 2.9999 < small[-1]/small.mean() < 3
    n = 0
    for h in grids[:6]:
        for q in (1, 2, 5, 13):
            for _ in range(20):
                phases = rng.normal(size=5)*10**rng.uniform(-3, 1)/(q*h)
                m = np.exp(1j*np.outer(np.arange(1, h*q+1), phases))@rng.dirichlet(np.ones(5))
                p = (1-m[:h].real)/2
                mixed = ((q-1)*p[-1]+3*p.mean())/(q+2)
                for centered in (False, True):
                    eps = np.max(abs(1-(m.real if centered else m)))
                    target = sqrt(eps/2) if centered else eps/2
                    cutoff = sin(asin(min(1., target))/q)**2
                    assert mixed >= q*cutoff/(q+2)-1e-13
                    n += 1
    print(f"Discrete delay factor three on eight grids. Small-angle ratio {small[-1]/small.mean():.7f}.")
    print(f"{n} spectral mixtures passed the whole-prefix detection bound.")


def budget(p, miss=.01):
    n = ceil(log(miss)/log1p(-p))
    assert exp(n*log1p(-p)) <= miss < exp((n-1)*log1p(-p))
    return n


def kl(x, y):
    return x*log(x/y)+(1-x)*(log1p(-x)-log1p(-y))


def shots():
    q, h, eps = 32, 8, .1
    for centered in (False, True):
        beta = asin(sqrt(eps/2) if centered else eps/2)
        p = sin(beta/q)**2
        phases = np.arange(1, h*q+1)*2*beta/(q*h)
        m = np.cos(phases) if centered else np.exp(1j*phases)
        close(abs(1-m[-1]), eps)
        close((1-m[:h].real.min())/2, p)
        assert abs(1-m[-1]) >= np.max(abs(1-m))-1e-12
        # Same X probabilities for a single frequency and a balanced pair.
        close(np.exp(1j*phases).real, np.cos(phases))
        threshold = q*p/(q+2)
        n, all_n = budget(p), budget(threshold)
        noise = 1e-7
        c = threshold/2
        exponent = min(kl(c, noise), kl(c, threshold-noise))
        robust = ceil(log(100)/exponent)
        assert noise < c and exp(-robust*exponent) <= .01
        print(f"{'Centered' if centered else 'Unrestricted'}: endpoint rate {p:.10g}, "
              f"{n:,} launches, {n*h:,} phase calls.")
        print(f"  Whole prefix {all_n:,} launches. With 1e-7 bias, {robust:,} suffice.")
    close(np.exp(2j*pi*h/h), 1.)
    close(np.exp(2j*pi*(h//2)/h), -1.)


def held_clock(h, m):
    # x, a_1,b_1,...,a_K,b_K. Q marks the phase sector of the same step.
    K = h+m-1
    e = np.eye(2*K+1)
    x, a, b = e[0], e[1::2], e[2::2]
    plus, minus = (x+a[-1])/sqrt(2), (x-a[-1])/sqrt(2)
    Q = np.outer(minus, minus)+b[:h-1].T@b[:h-1]
    U = (np.outer(a[0], plus)+np.outer(b[0], minus)+np.outer(x, b[-1])
         +a[1:].T@a[:-1]+b[1:].T@b[:-1])
    close(U.T@U, e)
    close(Q@Q, Q)
    # Columns are independent pure histories at a grid of phases.
    z = np.exp(1j*pi*np.arange(2*h+1)/h)
    state = np.tile(x[:, None], (1, len(z))).astype(complex)
    busy, ready = [], []
    for t in range(K+1):
        if t < h:
            busy.append(state)
            close(state[2*h-1:], 0.)
        else:
            ready.append(state)
            close(state[:2*h-1], 0.)
            read = np.sum(abs((state[1::2]-state[2::2])/sqrt(2))**2, axis=0)
            close(read, (1-(z**h).real)/2)
        state = U@(state+(Q@state)*(z-1))
    assert np.linalg.matrix_rank(np.hstack(busy), tol=1e-9) == 2*h-1
    assert np.linalg.matrix_rank(np.hstack(ready), tol=1e-9) == 2*m


if __name__ == "__main__":
    rng = np.random.default_rng(41301)
    geometry(rng)
    products(rng)
    ticks(rng)
    shots()
    for h in (1, 2, 4, 8, 13):
        for m in (1, 3, 8, 19):
            held_clock(h, m)
    print("20 finite controllers met the timing, answer and dimension conditions.")
    print("Synthetic checks and prospective sample counts only.")
