"""R400. Synthetic support, endpoint and preparation tests for Layers.md."""
from collections import deque
from math import comb, pi, sin, cos, sqrt, log2

import numpy as np

I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])


def near(a, b, tol=3.e-10):
    np.testing.assert_allclose(a, b, rtol=0., atol=tol)


def word(n, letters):
    w = np.ones((1, 1))
    for j in range(1, n+1):
        w = np.kron(w, letters.get(j, I))
    return w


def test_count():
    # A generous relation on occupied heights. Within one adjacent pair
    # any letter may change if one height stays occupied on both sides.
    total = 0
    for d in range(1, 13):
        goal = 1 << d
        q = deque([goal])
        steps = {goal: 0}
        while q:
            v = q.popleft()
            for j in range(d):
                pair = (v >> j) & 3
                for changed in (1, 2, 3):
                    if not pair & changed:
                        continue
                    u = v ^ ((pair ^ changed) << j)
                    if u not in steps:
                        steps[u] = steps[v]+1
                        q.append(u)
        for mask in range(1 << d):
            assert steps[1+(mask << 1)] == 2*d-mask.bit_count()
            total += 1
    print(f"All {total} occupied-layer patterns at distances 1..12 hit the counting bound in the relaxed graph.")


def hamiltonian(d, r):
    # Sites 0..d use one-based word positions 1..d+1.
    H = np.zeros((2**(d+1),)*2, complex)
    for j in range(1, d+1):
        H += sqrt(j*(d+1-j))/2 * word(d+1, {j: Y, j+1: X})
        if j > r:
            H -= sqrt((j-r)*(d+1-j))/2 * word(d+1, {j: X, j+1: Y})
    return H


def bias(operators, relative):
    values = [np.vdot(A, relative).real/len(relative) for A in operators]
    return np.linalg.norm(values)


def price(q):
    return sum(x*log2(2*x) for x in ((1+q)/2, (1-q)/2) if x > 0)


def partitions(d, r, ops):
    # Cover every cut pattern inside the prefix. A single block can
    # include further sites since their factors are maximally mixed.
    beta = .48
    total = 0
    for mask in range(1 << (r-1)):
        cuts = [0] + [j for j in range(1, r) if mask & (1 << (j-1))] + [r]
        p = len(cuts)-1
        q = beta**(1/p)
        W = np.eye(2**d, dtype=complex)
        for u, v in zip(cuts, cuts[1:]):
            part = word(d, {j: Y if j == r else Z for j in range(u+1, v+1)})
            W += q * (W @ part)
        near(bias(ops, W), beta)
        eig = np.linalg.eigvalsh(W)
        assert eig.min() > 0
        near(eig.mean(), 1.)
        near(np.mean(eig*np.log2(eig)), p*price(q))
        total += 1
    return total


def check(d, r):
    H = hamiltonian(d, r)
    S = word(d+1, {1: Y})
    near(H@S, S@H)
    e, U = np.linalg.eigh(H)
    # Use direct endpoint reads in the computational basis.
    reads = [word(d+1, {d+1: B}) for B in (X, Y, -Z)]
    k = 2*d-r
    spectrum = U.conj().T @ reads[2] @ U
    for j in range(k+1):
        ix = abs(e[:, None] - e[None, :] - (k-2*j)) < 1e-7
        near(np.sum(abs(spectrum[ix])**2)/len(e), comb(k, j)/2**k)
    L = word(d, {j: Z for j in range(1, d+1)})
    Q = {j: word(d, {i: Z if i < j else Y for i in range(1, j+1)})
         for j in range(r, d+1)}
    dim = 2**d
    mixed = np.eye(dim)
    samples = erased = num_blocks = 0
    for t in (0., .19, pi/4, 1.17, pi/2, 2.12):
        V = (U * np.exp(-1j*t*e)) @ U.conj().T
        pulled = [V.conj().T @ B @ V for B in reads]
        near(np.vdot(reads[2], pulled[2])/len(e), cos(t)**k)
        ops = [np.trace((S@A).reshape(2, dim, 2, dim), axis1=0, axis2=2)/2
               for A in pulled]
        w = sum(sqrt(comb(d-r, d-j))*(-sin(t))**(d-j)*cos(t)**(j-r)*Q[j]
                for j in range(r, d+1))
        near(ops[0], 0.)
        near(ops[1], (-sin(t))**d*L)
        near(ops[2], (-sin(t))**d*w)
        for op in ops:
            for j in range(1, r+1):
                # Tracing out any of the first r sites kills this
                # operator, hence all signal after input replacement.
                z = op.reshape((2,)*(2*d))
                near(np.trace(z, axis1=j-1, axis2=d+j-1), 0.)
                erased += 1
        near(bias(ops, mixed), 0.)
        for q in (.28, 1.):
            near(bias(ops, mixed+q*Q[r]), q*abs(sin(t))**k)
            near(bias(ops, mixed+q*L), q*abs(sin(t))**d)
        if t == pi/2:
            num_blocks += partitions(d, r, ops)
        samples += 1
    return np.array([samples, erased, num_blocks])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for replay.")
    test_count()
    cases = [(d, r) for d in range(1, 6) for r in range(1, d+1)]
    samples, erased, blocks = sum(check(*p) for p in cases)
    print(f"{len(cases)} direct chains through d=5, all intermediate r: signed spectral weights agree.")
    print(f"{samples} times and {erased} partial traces: all receiver operators, two bias curves and erasures match.")
    print(f"{blocks} independent block preparations at peak: success and entropy match.")
    print("At d=5 and bias 0.8 a joint preparation costs %.6f bits." % price(.8))
    print("For r=5 with five independent sites it costs %.6f bits." % (5*price(.8**.2)))
