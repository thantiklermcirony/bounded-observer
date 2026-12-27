"""A fixed-charge, perfectly readable encoding. No state vectors of size 2**n needed."""
import math as m
import itertools as it
import numpy as np


def h(p):
    return -sum(x*m.log2(x) for x in (p, 1-p) if x)


def center(K):
    return (m.log(K) + 1 - m.fsum(1/j for j in range(1, K+1)))/m.log(2)


def tune(c):
    lo, hi = .5, 1.
    for _ in range(60):
        x = (lo+hi)/2
        if 1-h(x) < c:
            lo = x
        else:
            hi = x
    return (lo+hi)/2


def solve(K, c):
    assert K >= 4 and K%2 == 0
    m0 = K//2
    bits = (m0-1).bit_length()
    p = tune(c)
    a, b = m.sqrt(p), m.sqrt(1-p)
    # axes = first label, first logical occupation, second logical occupation
    t = np.array([[[a, b], [b, a]], [[b, -a], [-a, b]]])/m.sqrt(2)
    assert np.allclose(t.reshape(2,4) @ t.reshape(2,4).T, np.eye(2))
    assert np.allclose((t*t).sum(1), .5) and np.allclose((t*t).sum(2), .5)
    assert abs(((t*t)*np.log2(4*t*t)).sum()/2-c) < 1e-13
    # Given first logical count and the sign on the next physical qubit,
    # amplitudes of the last physical qubit are [sign*alpha, beta].
    ch = np.zeros((2,2))
    for i, sign in it.product(range(2), (-1,1)):
        states = t[:,i,:]*np.array([sign,1])/m.sqrt(2)
        basis = states*2
        assert np.allclose(basis @ basis.T, np.eye(2))
        ch += (states @ basis.T)**2
    assert np.allclose(ch, np.eye(2))
    # Each later dual rail is |10> +/- |01>. Resolve independently in X.
    phase = np.zeros((2,2))
    for j, x, y in it.product(range(2), (-1,1), (-1,1)):
        amp = (x+(-1)**j*y)/(2*m.sqrt(2))
        phase[j, int(x*y < 0)] += amp*amp
    assert np.allclose(phase, np.eye(2))
    conf = ch.copy()
    for _ in range(bits):
        conf = np.kron(conf, phase)
    keep = [i*2**bits+j for i in range(2) for j in range(m0)]
    assert np.max(abs(conf[keep,:][:,keep]-np.eye(K))) < 1e-13
    print(f"K={K} qubits={4+2*bits} weight={2+bits} p={p:.12f}"
          f" count={1-h(p):.12f} adaptive={m.log2(K):.12f}")


def net(n, q, eps=.01, chi=.0001):
    """Full space of n qubits, q qubits of coherent memory. Natural units."""
    K, L = 2**n, 2**q
    D = 2*(m.log(K)+3)
    delta = m.sqrt(chi)*eps/(2*D)
    logA = m.lgamma(n+1)+(n-1)*m.log(L)+4*n*L*L*m.log1p(2*n*m.sqrt(L)/delta)
    logP = m.log(4)+logA - 2*K*eps**2/(9*m.pi**3*D**2)
    print(f"n={n} q={q} log exception before cap={logP:.5g}"
          f" error bits={(2*eps+chi*m.log(K))/m.log(2):.8f}")
    return logP


if __name__ == "__main__":
    for K in (4, 32, 70, 256):
        solve(K, center(K))
    solve(70, .6)
    assert net(8,0) > 0
    assert net(64,0) < -1000
    assert net(128,32) < -1000
    print("Every qubit alone is maximally mixed on every message.")
