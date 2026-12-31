"""Finite examples for Memory.md. Run python -B memory.py with NumPy."""
from itertools import product
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.]).astype(complex)
states = [(I + (s*X+t*Y+s*t*Z)/np.sqrt(3)) / 2
          for s, t in product((-1, 1), repeat=2)]
effects = [p/2 for p in states]
labels = list(product(range(4), repeat=2))
probe = [np.kron(states[x].T, effects[y])/4 for x, y in labels]
dual = [2*np.kron(3*states[x].T-I, 3*states[y]-I) for x, y in labels]


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2.e-11, rtol=2.e-11)


def tr(a):
    return np.trace(a).real


def tv(x, y):
    return abs(x-y).sum()/2


def choi(u):
    vec = u.T.ravel()
    return np.outer(vec, vec.conj())


def table(j):
    return np.array([tr(t@j) for t in probe])


def process_tests():
    close([[tr(t@u) for t in probe] for u in dual], np.eye(16))
    amp = 2*max(np.linalg.norm(d, ord=2) for d in dual)
    close(amp, 16.)
    print(f"Tetrahedral probe rank=16 and tester factor={amp:.0f} per step")
    # Coherent memory controls I or Z on the transmitted qubit.
    controls = (I, Z)
    j0, j1 = map(choi, controls)
    p, q = table(j0), table(j1)
    start = (I+X)/2
    ops = [np.array([[np.trace(effects[y]@a@states[x]@b.conj().T)/4
                      for b in controls] for a in controls]) for x, y in labels]
    close(sum(ops)*start, I/2)
    for length in (1, 2, 3):
        words = np.array(list(product(range(16), repeat=length)))
        observed = []
        for w in words:
            rho = start
            for z in w:
                rho = rho*ops[z]
            observed.append(tr(rho))
        target = (np.prod(p[words], axis=1)+np.prod(q[words], axis=1))/2
        close(observed, target)
        if length == 2:
            process = sum(v*np.kron(dual[i], dual[j])
                          for v, (i, j) in zip(observed, words))
            close(process, (np.kron(j0, j0)+np.kron(j1, j1))/2)
    aff = np.sqrt(p*q).sum()
    assert aff < 1.
    print(f"Two controlled channels, coherent initial memory, 4368 words matched")
    print(f"Distinct one-use laws TV={tv(p,q):.6f}  affinity={aff:.6f}")
    print("Two-use Choi reconstruction matched the product mixture")
    # A stationary memory can change internally while all public data are iid.
    def update(z, rho):
        _, y = labels[z]
        return np.diag([tr((I+sign*X)@rho/2)*effects[y][i,i].real/4
                        for i, sign in enumerate((1., -1.))])

    tau = I/2
    close(sum(update(z,tau) for z in range(16)), tau)
    for i, j, k in product(range(16), repeat=3):
        rho = update(k, update(j, update(i, tau)))
        assert abs(tr(rho)-16**(-3)) < 1.e-13
    rho = update(0, tau)
    changed = np.linalg.norm(rho/tr(rho)-tau, ord='nuc')/2
    assert changed > .28 and tr(update(0, start)) != tr(update(0, tau))
    print(f"Stationary iid output with conditional memory change={changed:.6f}")
    # A controller with the input label can spoof a non-CP process.
    fake = np.array([tr(effects[y]@states[x].T)/4 for x, y in labels])
    close(fake.sum(), 1.)
    assert min(fake) > -1.e-13
    transpose = sum(w*d for w, d in zip(fake, dual))
    close(np.linalg.eigvalsh(transpose), [-1., 1., 1., 1.])
    print("Label-assisted transpose table is positive, reconstructed Choi minimum=-1")


def compression():
    # Two consecutive blocks of a symmetric two-state chain. Entries of A[k]
    # give joint probabilities of count k and ending state given starting state.
    length, flip = 256, 1.e-5
    move = np.array([[1-flip, flip], [flip, 1-flip]])
    a = np.zeros((length+1, 2, 2))
    a[0] = np.eye(2)
    for _ in range(length):
        old = a
        a = np.zeros_like(old)
        for bit in (0, 1):
            stop = len(a)-bit
            a[bit:] += old[:stop,:,bit,None]*move[bit]
    hist = np.arange(length+1)/length
    freq = np.stack([1-hist, hist], axis=1)
    joint = (a.sum(axis=1)/2) @ a.sum(axis=2).T
    close(joint.sum(), 1.)
    weights = joint.sum(axis=1)
    cond = joint/weights[:,None]
    trace_budget = a.sum(axis=(1,2))
    close(trace_budget.sum(), 2.)
    assert np.all(cond <= trace_budget+1.e-12)
    center = cond@freq
    var = cond@(freq**2).sum(axis=1)-(center**2).sum(axis=1)
    radii = np.sqrt(3*np.maximum(var,0.))
    kept = []
    assigned = np.empty(len(center), int)
    for i in np.argsort(radii, kind="stable"):
        inside = np.linalg.norm(freq-center[i],axis=1) <= radii[i]
        assert cond[i,inside].sum() > 2/3
        for j in kept:
            if np.linalg.norm(center[j]-center[i]) <= radii[i]+radii[j]:
                assigned[i] = j
                break
        else:
            kept.append(i)
            assigned[i] = i
    assert len(kept) <= 2
    fitted = center[assigned]
    mix = fitted.T @ (weights[:,None]*fitted)
    target = move/2
    thin = freq.T @ joint @ freq
    u = tv(thin, target)
    h = np.sum(joint*2*(hist[:,None]-hist[None,:])**2)
    certificate = u+np.sqrt(2*13*h)
    actual = tv(mix, target)
    assert actual <= certificate < 1
    print(f"Binary chain, L={length}, memory=2, retained centers={len(kept)}")
    print(f"Thinning TV={u:.6f}  mean squared discrepancy={h:.6f}")
    print(f"Fitted two-letter TV={actual:.6f}  bound={certificate:.6f}")
    lag = 500000
    spread = ((1-2*flip)-(1-2*flip)**lag)/4
    assert spread > .249
    print(f"One ignored step TV at most {flip:.6f}")
    print(f"TV from any iid mixture through {lag+1} uses at least {spread:.6f}")


if __name__ == "__main__":
    process_tests()
    compression()
