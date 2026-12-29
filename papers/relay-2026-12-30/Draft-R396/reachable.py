"""R396 reachable support from a geometric prefix. Python 3 and NumPy.
Synthetic matrices. Each of the 2(m+1)+m settings is equally probable.
"""
from math import pi, sqrt
import numpy as np

X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
TIMES = (pi/8, sqrt(3)*pi/8)
ALPHA = .5
TOL = 2e-10
rng = np.random.default_rng(39691)


def evolve(h, t):
    vals, u = np.linalg.eigh(h)
    return (u*np.exp(-1j*t*vals)) @ u.conj().T


def roots(e):
    eye = np.eye(len(e))
    if np.linalg.norm(e @ e - e) < 2e-14:
        return (e, eye-e)
    vals, u = np.linalg.eigh(e)
    assert vals.min() >= -TOL and vals.max() <= 1+TOL
    vals = np.clip(vals, 0, 1)
    return [(u*np.sqrt(w)) @ u.conj().T for w in (vals, 1-vals)]


def channel(drift, kicks, effects, times=TIMES):
    # One Lueders setting has two Kraus operators sharing the same weight.
    ops = [evolve(h, t) for h in [drift]+[drift+a for a in kicks] for t in times]
    settings = len(ops) + len(effects)
    for e in effects:
        ops.extend(roots(e))
    ops = [k/sqrt(settings) for k in ops]
    eye = np.eye(len(drift))
    assert np.linalg.norm(sum(k.conj().T @ k for k in ops)-eye) < TOL
    return ops


def span(columns):
    u, s, _ = np.linalg.svd(columns, full_matrices=False)
    return u[:, s > 1e-10]


def closure(initial, ops):
    # Compute the span of all words of length <= j without forming tiny
    # probabilities. Stop by d-1 and verify one more step is invariant.
    u = span(initial)
    ranks = [u.shape[1]]
    for _ in range(len(initial)-1):
        u = span(np.hstack([u]+[k @ u for k in ops]))
        ranks.append(u.shape[1])
    p = u @ u.conj().T
    assert max(np.linalg.norm(k @ p-p @ k @ p) for k in ops) < TOL
    return u, ranks


def resolvent(rho, ops):
    # Row-major vectorization of K rho K^*. Independent direct Kraus replay.
    d = len(rho)
    phi = sum(np.kron(k, k.conj()) for k in ops)
    ans = np.linalg.solve(np.eye(d*d)-ALPHA*phi, (1-ALPHA)*rho.ravel()).reshape(d,d)
    assert abs(ans.trace()-1) < TOL and np.linalg.norm(ans-ans.conj().T) < TOL
    tail = rho.copy()
    series = np.zeros_like(ans)
    for _ in range(48):
        series += (1-ALPHA)*tail
        tail = ALPHA*sum(k @ tail @ k.conj().T for k in ops)
    assert np.linalg.norm(ans-series) < 5e-13
    return ans


def case(name, drift, kicks, effects, rho, rank, times=TIMES):
    ops = channel(drift, kicks, effects, times)
    u, ranks = closure(rho, ops)
    v, _ = closure(rho, [drift]+kicks+effects)
    p = u @ u.conj().T
    difference = np.linalg.norm(p-v @ v.conj().T)
    if times == TIMES:
        assert difference < TOL
    else:
        assert difference > .9
    assert ranks[-1] == rank
    state = resolvent(rho, ops)
    assert np.linalg.norm(state-p @ state @ p) < TOL
    smallest = np.linalg.eigvalsh(u.conj().T @ state @ u)[0]
    assert smallest > 1e-10
    # Explicitly check the d-1 truncation on these small examples.
    term, short = rho, rho.copy()
    for _ in range(len(rho)-1):
        term = sum(k @ term @ k.conj().T for k in ops)
        short = short+term
    assert np.linalg.matrix_rank(short, tol=1e-10) == rank
    print("%-21s %-15s %d      %.8f" %
          (name, ",".join(map(str, ranks)), v.shape[1], smallest))
    return state


def examples():
    print("alpha = 1/2. Pure starts. Prefix ranks through d-1, generator rank,")
    print("and smallest geometric-state eigenvalue on prefix support")
    a = [np.kron(x, y) for x,y in [(X,np.eye(2)), (Z,np.eye(2)),
                                    (np.eye(2),X), (np.eye(2),Z)]]
    e = [(np.eye(4)+a[j ^ 1])/2 for j in range(4)]
    rho = np.diag([1., 0, 0, 0])
    drift = np.zeros((4,4), complex)
    state = case("two sign pairs", drift, a, e, rho, 4)
    # A bad direct summand has no population and cannot be reached.
    def extend(h, last):
        b = np.zeros((5,5), complex)
        b[:4,:4], b[4,4] = h, last
        return b
    hidden = case("plus inert sector", extend(drift, 1.7),
                  [extend(h, 0) for h in a], [extend(h, 1) for h in e],
                  extend(rho, 0), 4)
    assert np.linalg.norm(hidden-extend(state, 0)) < TOL
    # Both fields give -I at pi/8. The extra time breaks the alias.
    z0 = np.diag([1., 0])
    pair = (8*X, [8*(Y-X)], [z0], z0)
    case("alias first time", *pair, 1, times=TIMES[:1])
    case("alias both times", *pair, 2)
    # A single nonselective unsharp measurement can enlarge the support.
    zero = np.zeros((3,3))
    case("unsharp alone", zero, [zero], [np.diag([.05, .48, .93])],
         np.ones((3,3))/3, 3)
    for d in (3, 4, 5, 6):
        def random_h():
            b = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            return (b+b.conj().T)/sqrt(2*d)
        def unsharp():
            v = evolve(random_h(), 1.)
            return (v*rng.uniform(.08,.92,d)) @ v.conj().T
        case("dense unsharp d=%d" % d, random_h(), [random_h(), random_h()],
             [unsharp(), unsharp()], np.diag([1.]+[0.]*(d-1)), d)


def chain():
    # Two sharp questions swap alternate nearest neighbours. Their channels
    # are half identity and half conjugation by the swap permutation.
    # Six of the eight settings are idle (D = A1 = A2 = 0).
    p = 1/16
    print("Sharp chain. d, first depth reaching final site, geometric final mass")
    for d in (3, 5, 8, 12, 24):
        zero, eye = np.zeros((d,d)), np.eye(d)
        effects = []
        for start in (0,1):
            perm = list(range(d))
            for j in range(start,d-1,2):
                perm[j], perm[j+1] = j+1, j
            effects.append((eye+eye[perm])/2)
        ops = channel(zero, [zero, zero], effects)
        rho = np.diag([1.]+[0.]*(d-1))
        _, ranks = closure(rho, ops)
        assert ranks == list(range(1,d+1))
        # The diagonal evolves as I-pL for the path Laplacian L.
        walk = sum(abs(k)**2 for k in ops)
        lap = np.diff(eye, axis=0)
        lap = lap.T @ lap
        assert np.max(abs(walk-(eye-p*lap))) < TOL
        mass = np.linalg.solve(eye+p*lap, rho[:,0])
        assert np.all(mass > 0) and abs(mass.sum()-1) < TOL
        # The tridiagonal inverse has endpoint entry p^(d-1)/det(I+pL).
        endpoint = p**(d-1)/np.linalg.det(eye+p*lap)
        assert abs(mass[-1]/endpoint-1) < TOL
        if d <= 12:
            state = resolvent(rho, ops)
            assert np.linalg.norm(state-np.diag(mass)) < TOL
            assert abs(state[-1,-1]/endpoint-1) < TOL
        print("%2d     %2d      %.8e" % (d, ranks.index(d), endpoint))
    print("Rank exhaustion and restricted positivity checks passed.")


if __name__ == "__main__":
    examples()
    chain()
