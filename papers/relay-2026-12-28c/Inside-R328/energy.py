"""R328. An autonomous clock that writes thermal memory. NumPy."""
from math import log, pi, sqrt
import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-9, atol=2e-9)


def rel(p, r):
    k = p > 0
    return p[k] @ np.log(p[k] / r[k])


def audit(d, hold, energies, target, q, eta=None, beta=0.75, two_bits=False):
    """Write one target, or copy an unknown classical source if target=None."""
    e = np.asarray(energies, float)
    B, h = len(e), d + hold
    assert d >= 1 and hold >= 1 and 0 < q <= 1
    if target is None:
        assert np.ptp(e) == 0
    labels = [target] if target is not None else list(range(B))
    if two_bits:
        # Four joint memory-reader values 00,01,10,11. Write 00 or 11.
        assert B == 4 and target is None and q == 1
        labels = [0, 3]
    mem = np.exp(-beta*e)
    mem /= mem.sum()
    c = mem[labels[0]]
    m = d + hold/c
    if eta is None:
        eta = hold*q/(c*m)
    r = min(q*(1-eta)/d, eta*c/hold)
    # Clock Gibbs probabilities. Each on position stores the old memory value.
    weights = [r]*d + list(r*np.exp(-beta*(e-e[labels[0]])))*hold
    active_end = len(weights)
    extra_on = eta-hold*r/c
    extra_off = 1-eta-d*r
    if extra_on > 1e-12:
        weights.append(extra_on)
    on_end = len(weights)
    if extra_off > 1e-12:
        weights.append(extra_off)
    weights = np.asarray(weights)
    close(weights.sum(), 1)
    start = np.zeros_like(weights)
    start[0] = q
    if q < 1:
        assert extra_off > 1e-12
        start[-1] = 1-q
    clock_e = -np.log(weights)/beta
    states = [(x, k, v) for x in labels for k in range(len(weights)) for v in range(B)]
    idx = {z: i for i, z in enumerate(states)}
    N = len(states)
    H0 = np.array([clock_e[k]+e[v] for x, k, v in states])
    rho = np.array([start[k]*mem[v]/len(labels) for x, k, v in states])
    sigma = np.exp(-beta*H0)
    sigma /= sigma.sum()
    P = np.array([d <= k < on_end for x, k, v in states])
    G = np.array([p and v == x for p, (x, k, v) in zip(P, states)])
    close(sigma[P].sum(), eta)
    close(sigma[G].sum(), c*eta)
    # Fixed interaction. No change of Hamiltonian at the deadline.
    a = np.arange(h)
    theta = 2*pi*(a-(h-1)/2)/h
    F = np.exp(2j*pi*np.outer(a, a)/h)/sqrt(h)
    block = (F*theta) @ F.conj().T
    V = np.zeros((N, N), complex)
    for x in labels:
        for old in range(B):
            path = [idx[x, k, old] for k in range(d)]
            path += [idx[x, d+j*B+old, x] for j in range(hold)]
            close(np.ptp(H0[path]), 0)
            V[np.ix_(path, path)] = block
    close(V, V.conj().T)
    close(H0[:, None]*V, V*H0)
    H = np.diag(H0)+V
    ev, vec = np.linalg.eigh(H)
    U = (vec*np.exp(-1j*ev)) @ vec.conj().T
    close(U.conj().T @ U, np.eye(N))
    close((U*sigma) @ U.conj().T, np.diag(sigma))
    M = np.abs(U)**2
    close(M, np.rint(M))

    def word(launch):
        v = launch.copy()
        for _ in range(d):
            v = M @ (v*(~P))
        early = 1-v.sum()
        for _ in range(hold):
            v = M @ (v*G)
        return v.sum(), 1-early-v.sum(), early

    A, B0, _ = word(sigma)
    close(A, r)
    close(B0, extra_off)
    close(word(rho), [q, 1-q, 0])
    assert B0 + m*A <= 1+1e-10
    state = np.diag(rho)
    for j in range(h):
        close(np.trace(state[P][:, P]), q if j >= d else 0)
        close(np.trace(state[G][:, G]), q if j >= d else 0)
        if two_bits:
            reduced = np.diag(state).reshape(2, len(weights), 4).sum(axis=1)
            expected = np.array([[0.5, 0, 0, 0], [0, 0, 0, 0.5]])
            close(reduced, expected if j >= d else np.full((2, 4), 1/8))
        state = U @ state @ U.conj().T
    close(state, np.diag(rho))
    cost = rel(rho, sigma)
    close(cost, rel(start, weights))
    close(cost, rel(np.array([q, 1-q]), np.array([r, extra_off])))
    assert cost+1e-10 >= q*log(m)
    spread = sqrt(float(np.real(rho @ np.diag(V@V))))
    close(np.diag(V), 0)
    close(spread, pi*sqrt(q*(1-1/h**2)/3))
    # Gibbs reference of the driving Hamiltonian, evaluated independently.
    logZ = log(np.exp(-beta*ev).sum())
    gamma_cost = rel(rho, np.ones_like(rho)) + beta*(rho @ H0) + logZ
    close(gamma_cost-cost, log(1+h*r*(np.exp(-beta*theta).mean()-1)))
    for eps in (0.001, 0.01, 0.1, 0.5):
        mixed = (1-eps)*rho + eps*sigma
        success, _, early = word(mixed)
        u = success/(success+early)
        floor = (success+early)*rel(np.array([u, 1-u]), np.array([1/m, 1-1/m])) if u > 1/m else 0
        assert rel(mixed, sigma)+1e-10 >= floor
    print(f"d={d} hold={hold} dim={N} c={c:.6f} q={q:.3f} eta={eta:.6f} "
          f"D={cost:.6f} floor={q*log(m):.6f} D_full={gamma_cost:.6f} sd_V={spread:.6f}")
    if target is None and q == 1 and active_end == len(weights) and not two_bits:
        # Correlated reference. Marginals X and R are each still uniform.
        corr = sigma.copy()
        corr[P & ~G] *= 0.2
        corr /= corr.sum()
        close((U*corr) @ U.conj().T, np.diag(corr))
        marginals = corr.reshape(len(labels), len(weights), B)
        close(marginals.sum(axis=(0, 1)), np.ones(B)/B)
        close(marginals.sum(axis=(1, 2)), np.ones(B)/B)
        c2 = corr[G].sum()/corr[P].sum()
        close(rel(rho, corr), log(d+hold/c2))
        assert rel(rho, corr) < log(m)
        print(f"Correlated reference c={c2:.6f} D={rel(rho,corr):.6f} "
              f"independence would require {log(m):.6f}")


def interpolate():
    # Sample the minorant used in the clock-speed proof.
    from numpy.polynomial import Polynomial
    for h in range(2, 11):
        theta = (2*np.arange(h)+1-h)*pi/h
        nodes = 1-np.cos(theta)
        rows, vals = [], []
        for angle in theta[theta >= 0]:
            y = 1-np.cos(angle)
            rows.append([y**j for j in range(h)])
            vals.append(angle**2)
            if angle > 0:
                rows.append([0]+[j*y**(j-1) for j in range(1, h)])
                vals.append(2*angle/np.sin(angle))
        poly = Polynomial(np.linalg.solve(rows, vals))
        grid = np.linspace(-pi, pi, 20001)
        assert np.min(grid**2-poly(1-np.cos(grid))) > -2e-8
        close(poly(nodes), theta**2)
        close(poly(nodes).mean(), pi**2*(1-1/h**2)/3)
    print("Clock polynomial checks for 2 to 10 ticks passed.")


def disturbed():
    # The probe need not commute with the tick. The reference is the
    # stationary identity. The same history instrument acts on both launches.
    rng = np.random.default_rng(328)
    trials = 0
    for d in (1, 2, 4):
        for hold in (1, 2, 3):
            size = d+hold+2
            qmask = np.diag((np.arange(size)<d).astype(float))
            gmask = np.diag(((np.arange(size)>=d)&(np.arange(size)<d+hold)).astype(float))
            shift = np.roll(np.eye(size), 1, axis=0)
            c = hold/(hold+2)
            m = d+hold/c
            for amplitude in (0.01, 0.1, 0.7):
                v = rng.normal(size=(size, size))+1j*rng.normal(size=(size, size))
                lam, vec = np.linalg.eigh(v+v.conj().T)
                U = ((vec*np.exp(1j*amplitude*lam))@vec.conj().T)@shift
                assert np.linalg.norm(U@qmask-qmask@U)>1e-4

                def event(state):
                    def step(proj, x):
                        f = U@proj
                        return f@x@f.conj().T
                    for _ in range(d):
                        state = step(qmask, state)
                    quiet = float(np.trace(state).real)
                    for _ in range(hold):
                        state = step(gmask, state)
                    success = float(np.trace(state).real)
                    return success, quiet-success, 1-quiet

                r, b, _ = event(np.eye(size)/size)
                assert b+m*r <= 1+1e-10
                p = np.full(size, 0.02/size)
                p[0] += 0.98
                q, _, early = event(np.diag(p))
                u = q/(q+early)
                if u>1/m:
                    floor = (q+early)*rel(np.array([u,1-u]), np.array([1/m,1-1/m]))
                    assert floor<=rel(p,np.full(size,1/size))+1e-10
                trials += 1
    print(f"Monitored noncommuting clock tests passed in {trials} cases.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    audit(5, 2, [0, 0], None, 1)
    audit(5, 2, [0, 0, 0, 0], None, 1, two_bits=True)
    audit(5, 2, [0, 0], None, 0.75)
    audit(5, 2, [0, 0], None, 0.75, 0.7)
    audit(5, 2, [0, 0], None, 0.75, 0.1)
    audit(5, 2, [0, 2], 1, 1)
    audit(5, 2, [0, 2], 0, 1)
    audit(1, 1, [0, 0, 0], None, 1)
    interpolate()
    disturbed()
