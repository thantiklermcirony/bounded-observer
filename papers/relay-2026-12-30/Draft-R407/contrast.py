"""Contrast.md. Synthetic qubit channels, Python 3.11 with NumPy."""
from math import cos, pi, sin, sqrt
import numpy as np

rng = np.random.default_rng(40723)
I = np.eye(2, dtype=complex)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
BASIS = np.stack((I, X, Y, Z))
PAULI = BASIS[1:]


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=3e-11, atol=3e-11)


def adj(x):
    return x.conj().T


def sigma(v):
    return np.einsum("i,ijk->jk", v, PAULI)


def axes(n, offset=0.):
    a = offset+np.arange(n)*pi/n
    return np.array([np.cos(a), np.sin(a), np.zeros(n)]).T


def support(n, s):
    d = np.sin((np.arange(n)+.5)*pi/n)
    f = np.sqrt(1-(1-d*d)*s*s)
    return f.mean(), (s*(1-d*d)/f).mean()


def matrix_to_z(v):
    _, V = np.linalg.eigh(sigma(v))
    R = adj(V[:, ::-1])
    close(adj(R)@Z@R, sigma(v))
    return R


def test_analytic():
    # The recurrence uses b^k T_k(a/b), avoiding division at r=0.
    count = 0
    for n in range(1, 19):
        U = axes(n)
        optimal = 0. if n % 2 else pi/(2*n)
        c = 1/(n*sin(pi/(2*n)))
        close(support(n, 1.)[0], c)
        for r in (0., .25, .8, 1.):
            h, slope = support(n, r)
            for angle in [optimal, *rng.uniform(0., pi, size=16)]:
                v = np.array([cos(angle), sin(angle), 0.])
                z = 1-r*r+r*r*(U@v)**2
                if angle == optimal:
                    close(np.sqrt(z).mean(), h)
                assert np.sqrt(z).mean() <= h+2e-12
                t = rng.uniform(.01, 2.)
                b = r*r/2
                a = t+1-b
                prev, term = 1., a
                for _ in range(1, n):
                    prev, term = term, 2*a*term-b*b*prev
                formula = (term-(-b)**n*cos(2*n*angle))*2**(1-n)
                close(np.prod(t+z), formula)
                count += 1
            for u in np.linspace(0., 1., 21):
                assert support(n, u)[0]+slope*u <= h+slope*r+2e-12
            if n == 2:
                close(h, sqrt(1-r*r/2))
    print(count, "orientation and polynomial checks passed, n=1 through 18.")
    print("Endpoint and tangent tests passed, including the pure-reset endpoint.")


def tree(n, s, visibility_fraction):
    # Build the complete time sequence by multiplying the conditional gates.
    # A single auxiliary sign chosen at the first snapshot adjusts visibility.
    U = axes(n)
    axes_first = axes(n, 0. if n % 2 else pi/(2*n))
    channels = np.zeros((n+1, 4, 2, 2), complex)
    for v in axes_first:
        l = sqrt(1-s*s)
        L = l*np.eye(3)+(1-l)*np.outer(v, v)
        M = U@L
        M /= np.linalg.norm(M, axis=1)[:, None]
        rot = {sign: [matrix_to_z(sign*m) for m in M] for sign in (1, -1)}
        for eps in (1, -1):
            upper = (I+eps*sigma(v))/2
            F = (sqrt(1+s)*upper+sqrt(1-s)*(I-upper))/sqrt(2*n)
            close(adj(F)@F, (I+eps*s*sigma(v))/(2*n))
            first = matrix_to_z(eps*v)
            for sign in (1, -1):
                prob = (1+sign*visibility_fraction)/2
                if prob == 0.:
                    continue
                for phase in (I, Z):
                    prev = phase@first
                    K = sqrt(prob/2)*prev@F
                    channels[0] += K@BASIS@adj(K)
                    for j, R in enumerate(rot[sign]):
                        curr = phase@R
                        gate = curr@adj(prev)
                        close(adj(gate)@gate, I)
                        K = gate@K
                        channels[j+1] += K@BASIS@adj(K)
                        prev = curr
    # Agreement on the complete operator basis checks the entire channel.
    target = np.zeros_like(channels)
    target[0, 0] = I+s*Z
    target[1:, 0] = I
    target[1:, 1:] = visibility_fraction*support(n, s)[0]*U[:, :, None, None]*Z
    close(channels, target)


def random_instrument(labels):
    V = rng.normal(size=(2*labels, 2))+1j*rng.normal(size=(2*labels, 2))
    Q = np.linalg.qr(V)[0]
    return Q.reshape(labels, 2, 2)


def check_random_tree(n):
    roots = list(random_instrument(3))
    total = sum(K@adj(K) for K in roots)/2
    s = np.linalg.norm([np.trace(total@P).real for P in PAULI])
    mean_radius = 0.
    branches = []
    for K in roots:
        E = adj(K)@K
        p = np.trace(E).real/2
        vec = np.array([np.trace(E@P).real/(2*p) for P in PAULI])
        r = np.linalg.norm(vec)
        v = vec/r
        branches.append((p, r, v))
        mean_radius += p*r
        for u in axes(n):
            lhs = abs(np.linalg.eigvalsh(K@sigma(u)@adj(K))).sum()/2
            close(lhs, p*sqrt(1-r*r+r*r*(v@u)**2))
    assert s <= mean_radius+1e-12
    actual = []
    leaves = roots
    for u in axes(n):
        leaves = [G@K for K in leaves for G in random_instrument(2)]
        cell = sum(np.trace(Z@K@sigma(u)@adj(K)).real for K in leaves)/2
        limit = sum(p*sqrt(1-r*r+r*r*(v@u)**2) for p, r, v in branches)
        assert abs(cell) <= limit+1e-12
        actual.append(cell)
    close(sum(adj(K)@K for K in leaves), I)
    W = np.mean(actual)
    assert abs(W) <= support(n, mean_radius)[0]+1e-12 <= support(n, s)[0]+2e-12


if __name__ == "__main__":
    test_analytic()
    examples = 0
    for n in (1, 2, 3, 4, 5, 6, 9):
        for s in (0., .25, .8, .99, 1.):
            for visibility in (1., -.45):
                tree(n, s, visibility)
                examples += 1
    print(examples, "explicit classical trees passed all channel entries.")
    for n in range(1, 6):
        for _ in range(8):
            check_random_tree(n)
    print("40 branching trees passed the trace norm and common-record inequalities.")
    s, eta = .8, .85
    h, slope = support(2, s)
    old = 2*sqrt(1-eta**2)-s
    threshold = (h+slope*s)/(1+slope)
    mean = (eta+slope*s)/(1+slope)
    assert old > 0 and mean > threshold and eta > h
    print(f"n=2, s={s}, eta={eta}, h_2={h:.8f}, fidelity expression={old:.8f}.")
    print(f"Single-trial classical bound={threshold:.8f}, model mean={mean:.8f}.")
    for n in (2, 3, 5, 10, 20, 50):
        angle = pi/(2*n)
        c, slope = support(n, 1.)
        d = 1/((n-2)*sin(angle)+sin(2*angle))
        eta = (c+d)/2
        edge = (eta-c)/(eta+slope)
        close(eta*(1-edge), c+slope*edge)
        assert eta*(1-edge) > support(n, 1-edge)[0]
        print(f"n={n:2d}, first identity fraction below {edge:.10g} suffices by tangent.")
    print("Synthetic examples only.")
