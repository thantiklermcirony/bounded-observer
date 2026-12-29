"""R391. Synthetic sign histories, bounded waits, zero and nonzero leakage."""
import numpy as np
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
from calibrate import I, X, Y, Z, pauli, mixed, table, kron, words, bracket, dot, project


def record(H, rho, F, t):
    R = expm(-1j*t*H)
    evolved = {q:R.conj().T @ a @ R for q,a in F.items()}
    K = np.array([[dot(rho, x, y) for y in evolved.values()] for x in F.values()])
    return K, evolved


def branch_sum(H, rho, F, p, q, t):
    state = rho.copy()
    R = expm(-1j*t*H)
    for stage, w in enumerate((p, q)):
        for i, c in enumerate(w):
            if c == 'I':
                continue
            S = F['I'*i+c+'I'*(len(w)-i-1)]
            state = project(state, S, 1)-project(state, S, -1)
        if stage == 0:  # evolve between the two readings only
            state = R @ state @ R.conj().T
    return np.trace(state).real


def window(H, rho, F, T, proposal):
    m = len(F)
    B, M = np.zeros((m,m)), np.zeros((m,m))
    score = mean_cost = 0.
    xs, weights = leggauss(72)
    for x, w in zip(xs, weights/2):
        t = (1+x)*T/2
        K, evolved = record(H, rho, F, t)
        B += w*K
        M += w*(1-x)*K
        O = expm(t*proposal)
        score += w*np.sum(O*K)/m
        # Direct norm as an independent check on the sign-table identity.
        for j, y in enumerate(evolved.values()):
            diff = y - sum(O[i,j]*z for i,z in enumerate(F.values()))
            mean_cost += w*dot(rho, diff, diff)/m
    assert abs(mean_cost - 2*(1-score)) < 2e-12
    return B, M, score


def gen(h):
    p = [pauli(s) for s in words(int(np.log2(len(h))))]
    return np.array([[np.trace(x @ bracket(h,y)).real/len(h) for y in p] for x in p])


def inverse(B, M, T):
    return np.linalg.solve(M, 2*(B-np.eye(len(B)))/T)


def one():
    F, rho, idle = table([I]), np.eye(4)/4, np.zeros((4,4))
    H, leak = np.pi*kron(Z,I), np.pi*kron(Z,Z)
    A = gen(np.pi*Z)
    for h in (H, leak):
        for t in range(8):
            assert np.max(np.abs(record(h, rho, F, t)[0]-np.eye(4))) < 1e-12
        assert abs(record(h, rho, F, .5)[0][1,1]+1) < 1e-12
    B, M, s = window(H, rho, F, 1., A)
    assert abs(s-1) < 1e-12 and np.linalg.matrix_rank(B,1e-10) == 2
    assert np.max(np.abs(inverse(B,M,1.)-A)) < 1e-11
    print("Single qubit. Integer waits silent, X flips at half a tick in both cases.")
    print("Closed. Uniform rank 2, triangular rank 4, inferred angular rate %.8f." %
          abs(inverse(B,M,1.)[1,2]))
    B, M, s = window(leak, rho, F, 1., idle)
    assert np.linalg.matrix_rank(M,1e-10) == 2 and abs(s-.5) < 1e-12
    print("Hidden coupling. Triangular rank 2, idle validation score %.6f." % s)
    # Fixed prespecified grid impostor. Fresh independently randomized waits.
    N = 4000
    rng = np.random.default_rng(1391)
    q = rng.integers(4, size=N)
    t = rng.random(N)
    mu = np.where((q==1)|(q==2), np.cos(2*np.pi*t), 1.)
    est = np.mean(np.where(rng.random(N) < (1+mu)/2, 1., -1.))
    # For the identity model b=1, the range is [-1,1].
    r = np.sqrt(2*np.log(2/.01)/N)
    assert est+r < 1
    print("Simulated idle test, N=4000. Mean %.5f, 99%% radius %.5f." % (est, r))


def two():
    # Nonstationary hidden state. A common unknown sign with a reversed axis.
    C = pauli('ZI')
    F = table([C,-C])
    rho = kron(np.eye(4)/4, mixed([1,2,4,9]))
    terms = {'XX':.75, 'ZI':-.4, 'YY':1.2, 'XY':.35, 'IY':-.2}
    h = sum(a*pauli(s) for s,a in terms.items())
    H = kron(np.eye(4),pauli('IX')) + sum(a*kron(pauli(s), C if s.count('Y')%2 == 0 else np.eye(4))
                                            for s,a in terms.items())
    assert np.linalg.norm(H@rho-rho@H) > .1
    flips = np.diag([1-2*(s[1]=='Y') for s in F])
    A = flips @ gen(h) @ flips
    t = .378
    data = record(H, rho, F, t)[0]
    raw = np.array([[branch_sum(H, rho, F, p, q, t) for q in F] for p in F])
    assert np.max(np.abs(data-raw)) < 1e-12
    for T in (.2, 1., 7.):
        B, M, score = window(H, rho, F, T, A)
        model = inverse(B,M,T)
        assert np.max(np.abs(A-model)) < 1e-10 and abs(score-1) < 1e-11
        print("Two qubits T=%.1f. All 256 entries recovered within 1e-10, score %.8f." %
              (T, score))
    # Keep the static algebra unchanged, disturb a hidden orientation dynamically.
    perturbed = H + .8*kron(np.eye(4),pauli('XI'))
    _, _, s = window(perturbed, rho, F, 1., A)
    assert 0 < s < .95
    print("Same settings with hidden orientation drift. Score %.8f." % s)


if __name__ == '__main__':
    one()
    two()
