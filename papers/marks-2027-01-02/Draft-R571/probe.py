"""R571. Conditional collective probe on finite synthetic doors. Run without -O."""
import os
import sys
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
places = [here.parents[1] / "relay-2027-01-02" / "Draft-R570", here, here.parent / "Draft-R570", here.parent / "R570",
          here.parents[1] / "outputs" / "Draft-R570"]
sys.path.insert(0, str(next(p for p in places if (p / "hand.py").exists())))
from hand import full, midpoint
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(571160)
eye = np.eye
dag = lambda m: m.conj().T
norm = lambda m: np.linalg.norm(m, 2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
b = .75
H = np.log(36 * (10 + b))
kappa = .5 * np.log((10 + b) / b)
g = -.8
settings = list(product([0, 1], [0, 1], [-1, 1]))
weights = np.array([(2*u-1) * (1-2*v) / 4 for u, v, s in settings])


def near(a, b, tol=2e-9):
    err = np.max(np.abs(a-b))
    assert err < tol, err


def block(N, site, spin, op):
    # Color fastest, then spin, site and hand, matching hand.py.
    p = np.zeros((4, 4))
    p[2*site+spin, 2*site+spin] = 1
    return np.kron(op, np.kron(p, eye(N)))


def pulse(N, both, u, v, s):
    d = eye(8*N, dtype=complex)
    for j in range(1 + int(both)):
        d += block(N, j, 0, (s * (1j*X if u else eye(2))) - eye(2))
    if v:
        d += block(N, 0, 1, 1j*X - eye(2))
    return d


def transfer_data(U, L):
    q = U.shape[1]
    N = q*q
    _, _, T = full(U)
    lam, r = np.linalg.eigh(T)
    h = (r * (-np.log(lam))) @ dag(r)
    assert norm(h) <= H
    Q, M, _ = midpoint(U, L)
    z = np.kron(eye(8), eye(q).reshape(-1, 1)/np.sqrt(q))
    c = .5*np.log(b*(10+b))
    hz = np.kron(np.diag([1., -1.]), np.kron(c * eye(2)-kappa*X, eye(2)))
    near(h @ z, z @ hz)
    near(Q @ z, z @ np.diag([0.]*4 + [1.]*4))
    near(Q @ Q, Q)
    return h, Q, M[0, 0].real, M[2, 2].real, z[:, [0, 2]]


def slater(U, L, t=.0125):
    N = U.shape[1]**2
    h, Q, a, d, z = transfer_data(U, L)
    assert d-a > .5
    XA, XB = (block(N, j, 1, X) for j in [0, 1])
    y = block(N, 0, 1, Y)
    P = block(N, 0, 1, np.diag([1., 0.]))
    # All-site preparation fixes both triggers and makes this test exact.
    # A-only corresponds to deleting the trigger hop, a comparison dynamics.
    arbitrary = rng.normal(size=h.shape) + 1j*rng.normal(size=h.shape)
    mix = np.linalg.qr(arbitrary)[0]
    signals = []
    for both in (False, True):
        trigger = XA+XB if both else XA
        drift = h if both else h + kappa*z @ X @ dag(z)
        ops = [expm(-1j * t * (drift + u*g*trigger)) for u in [0, 1]]
        ops_half = [expm(-.5j * t * (drift + u*g*trigger)) for u in [0, 1]]
        vals, half, null, uncal, var, terms = [], [], [], [], [], []
        for u, v, s in settings:
            D = pulse(N, both, u, v, s)
            R = D @ Q @ dag(D)
            terms.append(R)
            near(R @ z, z @ np.diag([u, u*int(both)]))
            def evolve(W):
                return W @ R @ dag(W)
            def measure(A):
                return np.trace(A @ y).real / N
            null.append(measure(evolve(ops[0])))
            uncal.append(measure(evolve(mix)))
            out = evolve(ops[u])
            vals.append(measure(out))
            half.append(measure(evolve(ops_half[u])))
            var.append(np.trace(out @ y @ (eye(len(h))-out) @ y).real/N**2)
        near(np.einsum("a,aij->ij", weights, terms), 0.)
        near(weights @ null, 0.)
        near(weights @ uncal, 0.)
        assert -.0000001 <= (weights**2 @ var)*N <= 1.0000001
        rate, rate_half = weights @ vals/t, weights @ half/(.5*t)
        assert abs(rate-2*g*(d-a)) <= 8*(H+abs(g))**2*t
        assert abs(2*rate_half-rate-2*g*(d-a)) < .005
        signals.append(rate)
    # Single setting for a larger fixed coupling.
    G = 8*np.pi*H
    tau = np.pi/(2*G)
    D = pulse(N, True, 1, 0, 1)
    W = [expm(-1j*tau*(h+alpha*(XA+XB))) @ D for alpha in [0., G]]
    p0, p1 = [np.trace(P @ R @ Q @ dag(R)).real/N for R in W]
    assert abs(a-p0) <= 2*H*tau and abs(d-p1) <= 2*H*tau
    assert p0 < 3/8 and p1 > 5/8
    print(f"{U.shape[1]:2} {L:2}  {d-a:.6f}  {2*g*(d-a): .6f}  "
          f"{signals[0]: .6f}  {signals[1]: .6f}  {p0:.6f}  {p1:.6f}")


def fock():
    # Exact full half-filled wedge at q=1. No Gaussian assumption here.
    h, _, _, _, z = transfer_data(np.ones((5, 1, 1), complex), 3)
    basis = list(combinations(range(8), 4))
    idx = {a:i for i, a in enumerate(basis)}
    def lift(A):
        m = np.zeros((len(basis), len(basis)), complex)
        for col, a in enumerate(basis):
            for j, old in enumerate(a):
                rest = a[:j] + a[j+1:]
                for new in set(range(8)).difference(rest):
                    row = tuple(sorted(rest+(new,)))
                    m[idx[row], col] += (-1)**(j+row.index(new)) * A[new, old]
        return m
    def wedge(D):
        cols = [4, 5, 6, 7]
        return np.array([np.linalg.det(D[np.ix_(r, cols)]) for r in basis])
    h0 = lift(h)
    hop = lift(-kappa * z @ X @ dag(z))
    y = lift(block(1, 0, 1, Y))
    xi = wedge(eye(8))
    near(norm(hop), kappa)
    near(h0 @ xi, (xi @ h0 @ xi)*xi)
    print("q=1 complete 70-dimensional four-particle sector, g=-0.8.")
    print("terms  pulses     t     exact C/t  frozen C/t  max setting difference / t^2")
    for active in (1, 2):
        V = np.zeros_like(h0)
        for j in range(active):
            n = lift(np.outer(z[:, j], z[:, j].conj()))
            V += g*n @ lift(block(1, j, 1, X))
        near(dag(V), V)
        near(norm(V), active*abs(g))
        near(V @ xi, 0.)
        for both in [False, True]:
            states = np.column_stack([wedge(pulse(1, both, *row)) for row in settings])
            near(np.sum(abs(states)**2, axis=0), 1.)
            for t in [.15, .03, .006]:
                def means(HH):
                    evolved = expm(-1j*t*HH) @ states
                    return np.diag(dag(evolved) @ y @ evolved).real
                free = means(h0)
                exact = means(h0+V)
                frozen = means(h0+V-hop)
                near(weights @ free, 0.)
                diff = np.max(np.abs(exact-frozen))/t**2
                assert diff <= 2*kappa**2
                if both:
                    near(exact, frozen)
                rate = weights @ exact/t
                assert abs(rate-2*g) <= (8*(H+abs(g))**2+4*kappa**2)*t
                if t == .006:
                    assert abs(rate-2*g)<.001
                print(f"{active:3}    {('AB' if both else 'A ')}      {t:.3f}  "
                      f"{rate: .6f}   {weights @ frozen/t: .6f}    {diff:.6f}")


if __name__ == "__main__":
    fock()
    print("Noncommuting synthetic doors. Two site terms. t=0.0125, g=-0.8.")
    print(" q  L   d-a       slope    A frozen/t  AB exact/t  free P    strong P")
    for q, L in ((2, 3), (3, 4), (4, 3), (5, 4)):
        def rand():
            return np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0]
        U = np.array([rand() for _ in range(4)]+[eye(q)])
        slater(U, L)
    print("The two P columns use a separate single-setting protocol with G=8*pi*H.")
    print("All checks passed. No physical or equilibrium sampling.")
