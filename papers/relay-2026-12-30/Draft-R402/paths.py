"""R402. Signed return tables and shortest contact tests. Synthetic models."""
from itertools import product
from math import comb, prod, sqrt
import numpy as np
from scipy.linalg import eigh


def near(a, b, atol=2e-10):
    np.testing.assert_allclose(a, b, rtol=0, atol=atol)


def tensor(seq):
    ans = np.ones((1, 1))
    for x in seq:
        ans = np.kron(ans, x)
    return ans


def local(d):
    """Normalized trace basis, qubit order I, X, Y, Z."""
    e = np.eye(d, dtype=complex)
    basis = [e]
    for i in range(d):
        for j in range(i+1, d):
            a = np.outer(e[i], e[j])
            basis.extend([sqrt(d/2)*(a+a.T), -1j*sqrt(d/2)*(a-a.T)])
    for i in range(1, d):
        basis.append(np.diag([1]*i+[-i]+[0]*(d-1-i))*sqrt(d/(i*(i+1))))
    return basis


def mask(v):
    return sum(1 << i for i, s in enumerate(v) if s)


def subsets(s):
    return [1 << i for i in range(s.bit_length()) if (1 << i) & s]


class Table:
    def __init__(self, dims, terms):
        self.m = len(dims)
        self.D = prod(dims)
        self.ns = 1 << self.m
        labels = list(product(*(range(d*d) for d in dims)))
        self.labels = labels
        self.support = np.array([mask(p) for p in labels])
        self.n = np.bincount(self.support)
        self.lam = np.array([2*(1-(-1)**s.bit_count()/n)
                             for s, n in enumerate(self.n)])
        self.blocks = self.support[:, None]*self.ns+self.support[None, :]
        basis = np.array([tensor(b) for b in product(*(local(d) for d in dims))])
        self.mat = basis.reshape(len(basis), -1)/sqrt(self.D)
        near(self.mat @ self.mat.conj().T, np.eye(self.D**2))
        coeff = np.array([terms.get(p, 0.) for p in labels])
        self.w = np.bincount(self.support, weights=coeff**2)
        self.contacts = [s for s, w in enumerate(self.w) if s.bit_count() >= 2 and w]
        h = np.einsum("a,aij->ij", coeff, basis)
        self.e, self.v = eigh(h)
        self.width = np.ptp(self.e)
        # Frobenius calculation independent of the support-chain expression.
        action = -1j*(np.kron(h, np.eye(self.D))-np.kron(np.eye(self.D), h.T))
        l = self.real_action(action)
        near(l, -l.T)
        self.G = self.compress(l*l+np.diag((l*l).sum(0)))

    def real_action(self, op):
        a = self.mat.conj() @ op @ self.mat.T
        near(a.imag, 0.)
        return a.real

    def rotation(self, t):
        u = (self.v*np.exp(-1j*t*self.e)) @ self.v.conj().T
        return self.real_action(np.kron(u, u.conj()))

    def compress(self, mat):
        z = np.bincount(self.blocks.ravel(), weights=mat.ravel())
        return z.reshape(self.ns, self.ns)/self.n[None, :]

    def propagator(self, t, jitter=False):
        if jitter:
            # Independent 0.6t or 1.4t for each forward wait on both legs.
            a = (self.rotation(.6*t)+self.rotation(1.4*t))/2
        else:
            a = self.rotation(t)
        return self.compress(a*a.T)

    def rate(self, b):
        return self.lam[b]*sum(self.w[s] for s in self.contacts if s & b)

    def chains(self, b, a):
        paths = [([], b, self.lam[b])]
        for d in range(1, self.m):
            following = []
            total = 0.
            for prev, end, weight in paths:
                for s in self.contacts:
                    if s in prev or not end & s:
                        continue
                    v = weight*self.w[s]*(self.lam[end & s] if prev else 1)
                    if s & a:
                        total += v
                    else:
                        following.append((prev+[s], s, v))
            if total:
                return d, total/self.rate(b)**d
            paths = following
        return None, 0.

    def coefficient(self, mat, b, a, k):
        return np.linalg.matrix_power(mat, k)[np.arange(self.ns) & a != 0, b].sum()

    def check_generator(self):
        pairs = 0
        for b in subsets(self.ns-1):
            r = self.rate(b)
            near(self.G[:, b].sum()-self.G[b, b], r)
            for s in range(1, self.ns):
                if not s & b or s == b:
                    continue
                expected = self.lam[b]*sum(self.w[u] for u in self.contacts if s & u == s)
                near(self.G[np.arange(self.ns) & (s ^ b) == (s ^ b), b].sum(), expected)
            if not r:
                continue
            for a in subsets(self.ns-1-b):
                d, v = self.chains(b, a)
                for k in range(1, d or self.m):
                    near(self.coefficient(self.G/r, b, a, k), 0.)
                if d:
                    near(self.coefficient(self.G/r, b, a, d), v)
                    d2, rev = self.chains(a, b)
                    assert d2 == d
                    near((v*self.lam[a]/(rev*self.lam[b]))**(1/d), self.rate(a)/r)
                pairs += 1
        return pairs

    def finite(self, b, a, t, jitter=False):
        d, v = self.chains(b, a)
        k = self.propagator(t, jitter)
        c = -np.delete(k[:, b], b).sum()
        assert c > 0
        ans = self.coefficient((np.eye(self.ns)-k)/c, b, a, d)
        raw = sum((-1)**i*comb(d, i)*self.coefficient(k, b, a, i)
                  for i in range(d+1))/c**d
        near(ans, raw, 1e-8)
        if not jitter:
            B = self.width**2/self.rate(b)
            mu = 2*B*(self.width*t)**2/3
            assert mu < 1
            bound = d*(2*B/(1-mu))**(d-1)*mu*(1+2*B)/(1-mu)
            assert abs(ans-v) < bound
        return ans


def pulse_check():
    # Independent exact local rotations. The three cyclic permutations and
    # four even sign patterns average the 3x3 block to its scalar trace part.
    model = Table([2]*3, {(1, 1, 0): .9, (0, 1, 2): .6, (0, 3, 0): .23,
                          (2, 3, 3): -.3})
    s = model.support
    b, a = 1, 4
    t = .37
    u = model.rotation(t)
    k = model.compress(u*u.T)
    clock = -(u @ (np.diag(np.logical_and(s != b, s != 0)) @ u))[s == b][:, s == b]
    near(np.trace(clock)/3, -np.delete(k[:, b], b).sum())
    rotations = []
    for j in range(3):
        for x, y in product([1, -1], repeat=2):
            r = np.eye(4)
            r[1:, 1:] = np.roll(np.diag([x, y, x*y]), j, 0)
            rotations.append(r)
    measured = 0.
    for pulse in product(rotations, repeat=3):
        r = tensor(pulse)
        out = u @ r @ u[:, s == b]
        out[s & a == 0] = 0.  # skip minus depolarize
        back = u @ r.T @ u @ out
        measured += np.trace(back[s == b])/3
    measured /= len(rotations)**3
    near(measured, model.coefficient(k, b, a, 2))
    print(f"1728 explicit forward pulse settings, F2 = {measured:.8f}, table matched.")


def examples():
    g = sqrt(3/8)
    # Qutrit first basis element after identity = sqrt(3/2) times a 0-1 swap.
    switch = Table([3, 2, 3], {(1, 1, 0): 2*g*sqrt(2/3),
                               (0, 1, 1): g*sqrt(2/3), (0, 3, 0): sqrt(5/8)})
    overlap = Table([2]*4, {(1, 1, 1, 0): 1., (0, 1, 1, 1): 1.})
    chain = Table([2]*4, {(1, 1, 0, 0): 1., (0, 1, 1, 0): 1., (0, 0, 1, 1): 1.})
    print("reader to intervention | d | limit | equal waits | independent jitter")
    for name, model, b, a, value in [
        ("B to A", switch, 4, 1, 128/27),
        ("A to B", switch, 1, 4, 8/27),
        ("double overlap", overlap, 1, 8, 2/3),
        ("commuting line", chain, 1, 8, 1.)]:
        d, target = model.chains(b, a)
        near(target, value)
        fixed = model.finite(b, a, .002)
        noisy = model.finite(b, a, .002, True)
        near(fixed, target, .0006)
        near(noisy, target, .0006)
        print(f"{name:18} {d} {target:.7f} {fixed:.7f} {noisy:.7f}")
    models = [switch, overlap, chain]
    rng = np.random.default_rng(402)
    for _ in range(10):
        terms = {}
        for s in (1, 2, 4, 8, 3, 5, 6, 7, 10, 12, 14):
            for repeat in range(2):
                p = tuple(int(rng.integers(1, 4)) if 1 << i & s else 0 for i in range(4))
                terms[p] = rng.uniform(.5, 2)
        models.append(Table([2]*4, terms))
    models.append(Table([2]*4, {(1, 0, 1, 0): 1., (0, 2, 0, 3): 2.}))
    models.append(Table([2]*4, {(1, 0, 1, 0): 1., (0, 2, 0, 0): 2.}))
    count = sum(model.check_generator() for model in models)
    print(f"{count} ordered tests across {len(models)} models, including disconnected pairs.")
    print("Support sums, shortest coefficients, clock ratios and timing checks passed.")


if __name__ == "__main__":
    pulse_check()
    examples()
