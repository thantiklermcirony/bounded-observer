"""R166. Numerical checks of the finite-error dimension bounds. Synthetic cases."""
from itertools import combinations
from math import prod, sqrt
import os

if __name__ == "__main__":
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
import numpy as np

rng = np.random.default_rng(1667)
tol = 2e-8
I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])


def close(x, y):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0)


def le(x, y):
    assert x <= y+tol, (x, y)


def tau(a):
    return np.trace(a)/len(a)


def sq(a):
    return np.vdot(a, a).real


def norm(a):
    return sqrt(sq(a)/len(a))


def random_unitary(d):
    a = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
    u, r = np.linalg.qr(a)
    return u*np.sign(np.real(np.diag(r)))


def arbitrary_axes(m, d):
    axes = []
    for _ in range(m):
        u = random_unitary(d)
        axes.append((u*rng.choice([-1, 1], d)) @ u.conj().T)
    return axes


def binary_rank(signs):
    # Exact elimination over F_2.
    a = (signs < 0).astype(int)
    rank = 0
    for j in range(len(a)):
        rows = np.flatnonzero(a[rank:, j])
        if len(rows):
            k = rank + rows[0]
            a[[k, rank]] = a[[rank, k]]
            for i in range(rank+1, len(a)):
                if a[i, j]:
                    a[i] ^= a[rank]
            rank += 1
    assert rank % 2 == 0
    return rank


def bounds(delta):
    rows = []
    for i, row in enumerate(delta):
        x = row[:i]
        a = np.sum(x*x)/4
        h = a + np.sum(x)**2/4
        g = 4*a/(1+a)**2 if a <= 1 else 1
        rows.append((min(h, 4*a/(1+a)), min(h, g)))
    return rows


def gamma(delta):
    return sum(b for _, b in bounds(delta))/2


def defects(axes, signs):
    return np.array([[norm(a@b-s*b@a) for b, s in zip(axes, row)]
                     for a, row in zip(axes, signs)])


def dilation(axes, signs, budget=None):
    """Build V and P explicitly. Use signed permutations for L_i."""
    m, D = len(axes), len(axes[0])
    n = 2**m
    d = 2**(binary_rank(signs)//2)
    assert signs.shape == (m, m)
    close(signs, signs.T)
    close(np.diag(signs), 1)
    for t in axes:
        close(t, t.conj().T)
        close(t@t, np.eye(D))
    delta = defects(axes, signs)
    if budget is None:
        budget = delta
    le(np.max(delta-budget), 0)
    V = []
    for x in range(n):
        u = np.eye(D)
        for j, t in enumerate(axes):
            if (x >> j) & 1:
                u = u@t
        V.append(u.conj().T)
    V = np.vstack(V)/sqrt(n)
    close(V.conj().T @ V, np.eye(D))
    P = V @ V.conj().T
    close(P, P.conj().T)
    close(P@P, P)
    close(np.trace(P), D)
    E = P.copy()
    actions = []
    total = 0.
    for i, (err, lost) in enumerate(bounds(budget)):
        rows = np.arange(n*D)
        perm = ((rows//D) ^ (1 << i))*D + rows%D
        signs_i = np.repeat([prod(signs[i, j] for j in range(i) if x & (1 << j))
                             for x in range(n)], D)
        close(perm[perm], rows)
        close(signs_i*signs_i[perm], 1)
        for j, (p, s) in enumerate(actions):
            close(p[perm], perm[p])
            close(signs_i*s[perm], signs[i, j]*s*signs_i[p])
        actions.append((perm, signs_i))
        LV = signs_i[:, None]*V[perm]
        W = V.conj().T @ LV
        direct = axes[i]
        for j in reversed(range(i)):
            direct = (direct+signs[i, j]*axes[j]@direct@axes[j])/2
        close(W, direct)
        close(W, W.conj().T)
        le(sq(LV-V@axes[i])/D, err)
        loss = 1-sq(W)/D
        le(loss, lost)
        close(sq(LV-V@W)/D, loss)
        total += D*loss/2
        E = (E+signs_i[:, None]*E[np.ix_(perm, perm)]*signs_i[None, :])/2
    for perm, s in actions:
        close(s[:, None]*E[np.ix_(perm, perm)]*s[None, :], E)
    values = np.linalg.eigvalsh(E)
    le(-values[0], 0)
    le(values[-1], 1)
    close(values.sum(), D)
    # Every eigenspace of the averaged projection has dimension divisible by d.
    close(np.ptp(values.reshape(-1, d), axis=1), 0)
    remainder = (values*(1-values)).sum()
    close(remainder, sq(P-E))
    ell = D % d
    le(ell*(d-ell)/d, remainder)
    le(remainder, total)
    le(total, D*gamma(budget))
    return remainder


def pairing(m, pairs):
    s = np.ones((m, m), int)
    for i in range(pairs):
        s[2*i, 2*i+1] = s[2*i+1, 2*i] = -1
    return s


def general_cases():
    hist = {}
    for mask in range(64):
        s = np.ones((4, 4), int)
        for k, (i, j) in enumerate(combinations(range(4), 2)):
            if mask >> k & 1:
                s[i, j] = s[j, i] = -1
        r = binary_rank(s)
        hist[r] = hist.get(r, 0)+1
        for dim in (1, 3, 6):
            dilation(arbitrary_axes(4, dim), s)
    assert hist == {0: 1, 2: 35, 4: 28}
    print("All 64 alternating forms on four controls at three dimensions. Ranks 0, 2 and 4.")
    for m, pairs in ((5, 2), (6, 3)):
        s = pairing(m, pairs)
        for dim in (5, 7, 8, 9):
            dilation(arbitrary_axes(m, dim), s)
    print("Eight additional dilations with five or six controls, including binary rank six.")


def sign_matrix(a):
    vals, vectors = np.linalg.eigh(a)
    return (vectors*np.where(vals < 0, -1, 1)) @ vectors.conj().T


def q(U):
    return sqrt(max(0., 2*(1-abs(tau(U)))))


def round_first(B):
    B = B*np.exp(-1j*np.angle(tau(B)))
    H = sign_matrix((B-B.conj().T)/(2j))
    eps = sqrt((4+2*sqrt(2))*max(0., 1+abs(tau(B@B))/2-sqrt(2)*tau(B).real))
    c = 1/sqrt(2)
    approx = norm(B-c*(np.eye(len(B))+1j*H))
    le(approx, eps)
    t = tau(B).real
    close(approx**2, (t-c)**2 + norm(B-t*np.eye(len(B))-1j*c*H)**2)
    return H, eps


def round_second(B):
    B2 = B@B
    a = tau(B2@B2)
    M = np.exp(-.5j*np.angle(a))*B2
    T = sign_matrix((M+M.conj().T)/2)
    z = sqrt(max(0., 1-abs(a)))
    le(norm(T-M), z)
    return T, z


def check_pulses(pulses, signs, dilate=False):
    m = len(pulses)
    Xs, eps = zip(*(round_first(b) for b in pulses))
    Ts, z = zip(*(round_second(b) for b in pulses))
    first, second = np.zeros((m, m)), np.zeros((m, m))
    accepted = 0
    for i, j in combinations(range(m), 2):
        B, C = pulses[i], pulses[j]
        t = abs(tau(B))
        B2, C2 = B@B, C@C
        rho = .25*norm(Xs[i]@Xs[j]-Xs[j]@Xs[i])**2
        margin = 2*eps[i]+4*eps[j]
        plus = B@C2@B@C2
        minus = B@C2@B.conj().T@C2
        le(abs(rho-abs(tau(plus))), margin)
        le(abs(1-rho-abs(tau(minus))), margin)
        Delta = q(B2@C2@B2@C2)+2*z[i]+2*z[j]
        u = Ts[i]@Ts[j]
        le(min(norm(u-u.conj().T), norm(u+u.conj().T)), Delta)
        for s, word in ((-1, plus), (1, minus)):
            delta = norm(Xs[i]@Xs[j]-s*Xs[j]@Xs[i])
            low = abs(tau(plus)) if s == 1 else 1-abs(tau(plus))
            le(delta**2, 4*(low+margin))
            bound = sqrt(2)*(q(word)+margin)
            le(delta, bound)
            if signs[i, j] == s:
                first[i, j] = first[j, i] = min(2., bound)
            if t <= 1e-12:
                continue
            cutoff = 4*(t-(1+abs(tau(B2)))/2) if s == -1 else 2.
            e = q(word)+2*z[j]
            # Leave the equality case undecided even in floating arithmetic.
            if 2*z[i]+Delta+2*(1+1/t)*e < cutoff-tol:
                le(norm(u-s*u.conj().T), Delta)
                if s == signs[i, j]:
                    second[i, j] = second[j, i] = min(2., Delta)
                    accepted += 1
            if s == 1:
                substitute = B@C2@(B2@B)@C2
                le(delta, sqrt(2)*(q(substitute)+4*eps[i]+4*eps[j]))
                e = q(substitute)+2*z[j]+q(B2@B2)
                if 2*z[i]+Delta+2*(1+1/t)*e < cutoff-tol:
                    le(norm(u-u.conj().T), Delta)
    if dilate:
        dilation(Xs, signs, first)
        if accepted == m*(m-1)//2:
            dilation(Ts, signs, second)
    return accepted


def pulse_cases():
    s = pairing(4, 2)
    ideal = [np.kron(a, b) for a, b in ((X, I), (Z, I), (I, X), (I, Z))]
    count = 0
    for amplitude in (.0001, .001, .003):
        for _ in range(4):
            pulses = []
            for t in ideal:
                u = random_unitary(4)
                err = (u*np.exp(1j*amplitude*rng.normal(size=4)))@u.conj().T
                phase = np.exp(1j*rng.uniform(-np.pi, np.pi))
                pulses.append(phase*err@(np.eye(4)+1j*t)/sqrt(2))
            assert check_pulses(pulses, s, True) == 6
            count += 1
    print(count, "imperfect four-pulse families. Both rounding routes and all six signs.")
    for copies in (1, 2, 3):
        D = 4*copies+1
        axes = []
        for a in ideal:
            t = np.eye(D)
            t[:-1, :-1] = np.kron(np.eye(copies), a)
            axes.append(t)
        pulses = [(np.eye(D)+1j*t)/sqrt(2) for t in axes]
        for b in pulses:
            b[-1, -1] = 1
        check_pulses(pulses, s, True)
        result = dilation(axes, s)
        close(result, .75)
        for i in (0, 2):
            close(abs(tau(pulses[i]@pulses[i]))**2, 1/D**2)
            c2 = pulses[i+1]@pulses[i+1]
            close(abs(tau(pulses[i]@c2@pulses[i]@c2)), 1-2/D)
    print("Scalar spoilers at dimensions 5, 9 and 13 attain the remainder 3/4.")
    # A thousand identical four-dimensional blocks and one scalar level.
    # Evaluate all 24 words by the exact block formula, avoiding large matrices.
    D = 4001
    def prob(w):
        return abs(((D-1)*tau(w)+1)/D)**2
    b = [(np.eye(4)+1j*t)/sqrt(2) for t in ideal]
    for a in b:
        assert prob(a) >= .49 and prob(a@a) <= .01 and prob(a@a@a@a) >= .999
    for i, j in combinations(range(4), 2):
        a, c = b[i], b[j]
        y = a@a@c@c
        other = a if s[i, j] < 0 else a.conj().T
        assert prob(y@y) >= .999 and prob(a@c@c@other@c@c) >= .999
    print("Dimension 4001 passes all 24 probability thresholds while leaving remainder one.")
    for D in (1, 2, 3, 5, 7):
        for _ in range(8):
            check_pulses([random_unitary(D) for _ in range(4)], s)
    print("Forty unrelated unitary families checked without assuming ideal pulse spectra.")


def example():
    z = sqrt(1-sqrt(.999))
    Q = sqrt(2)*z
    delta = Q+4*z
    e = Q+2*z
    lhs = 2*z+delta+2*(1+1/.7)*e
    assert lhs < .54 < 4*(.7-(1+.1)/2) < 2
    assert lhs+2*(1+1/.7)*Q < .70
    assert z < .02237 and Q < .03163 and delta < .122
    ceiling = sum(k*(k+1)*.122**2 for k in range(4))/8
    close(ceiling, .03721)
    assert gamma(.122*(np.ones((4, 4))-np.eye(4))) < ceiling
    assert 20*ceiling < .75
    permitted = []
    for D in range(1, 21):
        ell = D % 4
        if ell*(4-ell)/4 <= D*ceiling:
            permitted.append(D)
    assert permitted == [4, 8, 12, 16, 20]
    assert 2*8*np.exp(-2*640000*(.005/2)**2)+16*(1-.001/2)**16000 < .05
    print("Finite-error example. The permitted dimensions through 20 are 4, 8, 12, 16 and 20.")
    print("Eight two-sided and sixteen all-positive sample bounds have total risk below 5 percent.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    general_cases()
    pulse_cases()
    example()
    print("PASS. Matrix tolerance 2e-8. Synthetic cases only.")
