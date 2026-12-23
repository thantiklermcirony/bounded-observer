"""Independent numerical checks for intermediate hidden sectors. Needs NumPy only."""
from functools import reduce
from itertools import combinations
from math import comb, pi, sqrt

import numpy as np

G = 1 / (2 * sqrt(3))
X, Z, I = np.array([[0., 1.], [1., 0.]]), np.diag([1., -1.]), np.eye(2)
MIX = [(-1., .13), (-.82, .22), (.21, .25), (.73, .17), (1., .23)]


def kron(*args):
    return reduce(np.kron, args)


def q(d):
    return np.eye(d) - np.ones((d, d))/d


def grid(m, n):
    return G + np.arange(m)/(32*m), -G + np.arange(n)/(32*66*m*n)


def near(x, y, tol=1e-10):
    error = np.max(np.abs(np.asarray(x) - np.asarray(y)))
    assert error < tol, (x, y, error)


class Sector:
    def __init__(self, x, m=2, n=2):
        self.x, self.N = x, m*n
        self.a, self.b = grid(m, n)
        self.f = kron(q(m), q(n))
        self.first = kron(q(m), np.eye(n))
        self.second = kron(np.eye(m), q(n))
        v, w = sqrt((1+x)/8), sqrt((1-x)/8)
        self.M = np.asarray([
            [[0, v, w, 0], [v, -2*a, 0, w], [w, 0, -2*b, -v], [0, w, -v, -2*(a+b)]]
            for a in self.a for b in self.b
        ])
        self.e, rot = np.linalg.eigh(self.M)
        self.z = np.swapaxes(rot, 1, 2) * rot[:, 0, :, None]
        assert np.abs(self.e).max() < 1
        near(self.e[0], G*np.array([-3, -1, 1, 3]))
        if abs(x) < 1:
            assert np.all(self.z[:, :, 0] > 0)
            e = self.e.reshape(m, n, 4)
            assert np.max(np.diff(e, axis=0)) <= -(1+x)/(544*m) + 1e-12
            assert np.max(np.diff(e, axis=1)) <= -(1-x)/(35904*m*n) + 1e-12

    def evolved(self, t):
        return np.einsum("ak,akd->ad", np.exp(2j*pi*t*self.e), self.z)

    def flag(self, t):
        y = self.evolved(t)
        return y @ y.conj().T / self.N

    def probability(self, t, event=None):
        event = self.f if event is None else event
        return np.linalg.norm(event @ self.evolved(t))**2 / self.N

    def lines(self, event=None):
        event = self.f if event is None else event
        pieces = []
        for i, j in combinations(range(self.N), 2):
            f = abs(self.e[i, :, None] - self.e[j, None, :])
            c = 2*event[i, j]*(self.z[i] @ self.z[j].T)/self.N
            pieces.extend(zip(f.ravel(), c.ravel()))
        return np.array(pieces)

    def mean(self, event, start=0, length=None):
        f, c = self.lines(event).T
        factor = (f < 1e-12) if length is None else (
            np.cos(2*pi*f*(start+length/2)) * np.sinc(f*length)
        )
        return np.trace(event)/self.N + c @ factor

    def edge(self):
        a, b = self.a[-1], self.b[-1]
        A = a*a + b*b + .25
        C = (a*b)**2 + (a*a*(1-self.x) + b*b*(1+self.x))/8
        frequency = 3*G + a + b + sqrt(A + 2*sqrt(C))
        return frequency, 2*(self.z[0, 3] @ self.z[-1, 0])/self.N**2

    def short(self):
        h = np.array([a*b*(a-b) for a in self.a for b in self.b])
        j2 = np.linalg.norm(self.f @ h)**2 / self.N
        theta = 1e-3
        # Start at order five to avoid cancellation of order-one terms.
        term = np.broadcast_to([1., 0., 0., 0.], (self.N, 4))
        amp = np.zeros_like(term, dtype=complex)
        for k in range(1, 18):
            term = np.einsum("aij,aj->ai", self.M, term) * (1j*theta/k)
            if k >= 5:
                amp += self.f @ term
        normalized = np.linalg.norm(amp)**2/self.N * 3600 / (j2*theta**10)
        near(normalized, 1-self.x**2, 1e-6)


def physical():
    rng = np.random.default_rng(4401)
    h, ref = 8, 3
    S, T = np.zeros((h, h)), np.zeros((h, h))
    psi = np.zeros((h, ref), dtype=complex)
    start = 0
    sectors = []
    for x, mass in MIX:
        sectors.append((Sector(x), mass))
        d = 2 if abs(x) < 1 else 1
        sl = slice(start, start+d)
        S[sl, sl] = Z if d == 2 else 1
        T[sl, sl] = x*Z + sqrt(1-x*x)*X if d == 2 else x
        b = rng.normal(size=(d, ref)) + 1j*rng.normal(size=(d, ref))
        psi[sl] = sqrt(mass)*b/np.linalg.norm(b)
        start += d
    assert start == h
    rot = np.linalg.qr(rng.normal(size=(h, h)) + 1j*rng.normal(size=(h, h)))[0]
    S, T, psi = rot@S@rot.conj().T, rot@T@rot.conj().T, rot@psi
    near(S@S, np.eye(h))
    near(T@T, np.eye(h))
    mu = np.linalg.norm((S@T-T@S) @ psi)**2 / 4
    near(mu, sum(mass*(1-x*x) for x, mass in MIX))
    a, b = grid(2, 2)
    H = kron((kron(Z, I, S+T) + kron(I, Z, S-T))/4, np.eye(4))
    H += kron(X-I, I, np.eye(h), np.diag(a), I) + kron(I, X-I, np.eye(h), I, np.diag(b))
    init = kron(np.ones((4, 1))/2, np.eye(h), np.ones((4, 1))/2)
    e, V = np.linalg.eigh(H)
    raw = V.conj().T @ init

    def evolve(t):
        return (V @ (np.exp(2j*pi*t*e[:, None])*raw)).reshape(4, h, 4, h)

    for t in (0, .3, .91, 4.1, 91, 247.2, 1360):
        y = np.einsum("difj,jr->difr", evolve(t), psi)
        flag = np.einsum("difr,digr->fg", y, y.conj())
        near(flag, sum(p*s.flag(t) for s, p in sectors))
    # Apply each projected channel to unnormalized hidden memory without a reset.
    rho = psi@psi.conj().T
    posterior = np.array([mass for _, mass in sectors])
    for t, alert in [(898.5, True), (137.2, False), (2728, True)]:
        F = kron(q(2), q(2))
        if not alert:
            F = np.eye(4) - F
        kraus = np.einsum("fg,digj->dfij", F, evolve(t)).reshape(-1, h, h)
        rho = np.sum((kraus@rho) @ kraus.conj().transpose(0, 2, 1), axis=0)
        posterior *= [s.probability(t, F) for s, _ in sectors]
        near(np.trace(rho), posterior.sum())
    assert posterior.sum() > 1e-9
    print(f"128-dimensional physical matrix with reference passed. mu={mu:.6f}, r=0.640000.")
    print(f"Three-record probability with the same hidden memory = {posterior.sum():.9f}.")


def merge(lines, tolerance=1e-10):
    # Resolved positive frequencies only. Small summation errors are discarded.
    merged = []
    for freq, weight in sorted(lines, key=lambda pair: pair[0]):
        if freq < tolerance:
            continue
        if merged and abs(merged[-1][0] - freq) < tolerance:
            merged[-1][1] += weight
        else:
            merged.append([freq, weight])
    return [pair for pair in merged if abs(pair[1]) > 1e-11]


def recover():
    raw, marginal = [], 0.
    for x, p in MIX:
        s = Sector(x)
        raw.extend((f, p*c) for f, c in s.lines())
        marginal += p*s.probability(.25, s.first)
    lines = merge(raw)
    # Check quarter-step samples against the direct evolution. Reconstruction
    # below uses resolved coefficients, not an ill-conditioned noisy line fit.
    f, c = np.asarray(lines).T
    B = 16*(8//2)*comb(4, 2)
    assert len(f) <= B
    sectors = [(Sector(x), p) for x, p in MIX]
    for j in range(2*B+1):
        trace = (np.cos(pi*f*j/2)-1) @ c
        near(trace, sum(p*s.probability(j/4) for s, p in sectors))
    recovered = []
    a, b = [arr[-1] for arr in grid(2, 2)]
    while lines:
        assert len(recovered) < 4
        freq, coeff = lines[-1]
        y = freq - 3*G - a - b
        x = (8*(a*b)**2 + a*a + b*b - 2*(y*y-a*a-b*b-.25)**2)/(a*a-b*b)
        s = Sector(x)
        p = coeff/s.edge()[1]
        recovered.append((x, p))
        marginal -= p*s.probability(.25, s.first)
        lines = merge(lines + [(f, -p*c) for f, c in s.lines()])
    positive = Sector(1)
    plus_mass = marginal/positive.probability(.25, positive.first)
    recovered += [(1., plus_mass), (-1., 1-plus_mass-sum(p for x, p in recovered))]
    near(sorted(recovered), MIX, 1e-8)
    print(f"All {2*B+1} quarter-step samples agree with the line expansion.")
    print("Recovered (x, mass) from resolved lines and one marginal:")
    print(" ".join(f"({x:.2f},{p:.2f})" for x, p in sorted(recovered)))


def checks():
    count = 0
    for m, n in [(2, 2), (2, 3), (3, 2), (3, 5)]:
        previous = 2.
        for x in np.linspace(-.999, .999, 31):
            s = Sector(x, m, n)
            lines = s.lines()
            edge = s.edge()
            near(lines[np.argmax(lines[:, 0])], edge)
            assert edge[0] < previous and edge[1] < 0
            previous = edge[0]
            s.short()
            near(s.mean(s.first), 1-1/m)
            near(s.mean(s.second), 1-1/n)
            late = s.mean(s.f)
            assert (1-1/m)*(1-1/n) - 1e-11 <= late <= min(1-1/m, 1-1/n) + 1e-11
            for t in [.01, .1, .2, .75, 1.5, 8, 50, 370.4, 1756]:
                h = 2*pi*t
                bound = (1-x*x)*min(h*h/8, h**4/64, h**8*s.a.var()*s.b.var()/4)
                assert sqrt(s.probability(t)) <= sqrt(bound) + 1e-13
                count += 1
            L = 1e8
            for event, norm, const in [
                (s.first, 1-1/m, 544*m/(1+x)), (s.second, 1-1/n, 35904*m*n/(1-x))
            ]:
                err = abs(s.mean(event, 327., L)/norm - 1)
                assert err <= 4*const/(pi*L)+1e-12
    print(f"Edge sign, short-time coefficient, late marginals and {count} one-time bounds passed.")


def resonance():
    def difference(x):
        e = Sector(x).e
        return e[2, 1] - e[1, 1]
    lo, hi = -1., 1.
    assert difference(lo) > 0 and difference(hi) < 0
    for _ in range(55):
        x = (lo+hi)/2
        if difference(x) > 0:
            lo = x
        else:
            hi = x
    s = Sector(x)
    near(difference(x), 0.)
    late = s.mean(s.f)
    assert late > .25 + 1e-7
    r = 2*s.mean(s.first) + 2*s.mean(s.second) - 1
    near(r, 1.)
    print(f"Resonance x={x:.10f}, limiting AND={late:.9f} exceeds 0.25, marginals give r={r:.6f}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    physical()
    checks()
    recover()
    resonance()
