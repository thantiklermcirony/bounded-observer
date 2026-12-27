"""R284. Executable check of the fixed-window extension in history.py.

The number of sites K is chosen before constructing the source. The tests
below extend one stationary law by a letter at each pass, with a different
isometry for each final K. A context z holds the neutral chain and clock
and the charged position. The last K-1 letters label nonorthogonal kets
in a neutral space of dimension 3^(K-1). All probabilities are per start.

At an induction step let the old memory be the suffix w, with the previous
letter j immediately before it. The outgoing letter s has law T given z,w.
The correction uses all four products of centered endpoint features,
solved separately for each w. The old stationary joint law of z,j,w is
preserved after the update. Summing over the oldest letter verifies this
independently of the four response equations.

The physical replay checks the nonorthogonal memory Gram before and after
one emission at every context. It then propagates every path amplitude,
contracts the terminal memory, and computes the trace norm on the entire
K-site triplet product. Both states vanish on the orthogonal complement.
The symmetric rejection effect is the complement of the common-phase
support, a mathematical benchmark for K>2. No particular interferometer
for measuring it is assumed. The clock coefficient 0.04 is tested at
the printed finite sizes. Neither a bound uniform in K nor an asymptotic
fit follows from these finite tests.
"""

from itertools import product

import numpy as np

from history import FEATURE, P, STEP, chain, close


def source(length):
    low, high = chain(length, False), chain(length, True)
    assert low[0] < 0 < high[0]
    a = -low[0]/(high[0]-low[0])
    laws, initial, maps = [], [], []
    start = 0
    for weight, stats in ((1-a, low), (a, high)):
        joint, t = stats[3][:2]
        m, n = t.shape[:2]
        # Clipping merely fills array slots of zero-probability moves.
        raw = np.arange(n)[:, None] + STEP
        assert np.all(t[:, (raw < 0) | (raw >= n)] == 0)
        shift = start + ((np.arange(m)+1) % m)[:, None, None]*n
        maps.append((shift + raw.clip(0, n-1)).reshape(-1, 3))
        laws.append(t.reshape(-1, 1, 3))
        initial.append(weight*joint.reshape(-1, 3))
        start += m*n
    return np.vstack(maps), np.vstack(laws), np.vstack(initial)


def centered(prob):
    mean = prob @ FEATURE
    dev = FEATURE - mean[..., None, :]
    cov = np.einsum("zwa,zwai,zwaj->zwij", prob, dev, dev)
    return mean, dev, cov


def extend(nxt, t, joint):
    z, words = t.shape[:2]
    old = joint.reshape(z, 3, words).transpose(0, 2, 1)
    mass = old.sum(axis=2)
    r = old / np.where(mass > 0, mass, 1)[..., None]
    r[mass == 0] = P
    a, da, ca = centered(r)
    b, db, cb = centered(t)
    error = np.einsum("zw,zwi,zwj->wij", mass, a, b)
    response = np.einsum("zw,zwik,zwjl->wijkl", mass, ca, cb)
    c = np.linalg.solve(response.reshape(words, 4, 4),
                        -error.reshape(words, 4, 1)).reshape(words, 2, 2)
    tilt = 1 + np.einsum("wik,zwji,zwsk->zjws", c, da, db)
    assert tilt.min() > 0
    u = (tilt*t[:, None, :, :]).reshape(z, 3*words, 3)
    close(u.sum(axis=2), 1)

    # Push the stationary mixture one step. A copy of the newly extended
    # history is used for the next calibration only, never as a physical tag.
    after = np.zeros_like(u)
    for s in range(3):
        np.add.at(after[:, :, s], nxt[:, s], joint*u[:, :, s])
    longer = after.reshape(z, -1)
    close(longer.reshape(z, 3, -1).sum(axis=1), joint)
    return u, longer


def memory(nxt, u, order):
    z, h = u.shape[:2]
    assert h == 3**order
    hist = np.arange(h)
    ket = np.ones((z, h, 1))
    for _ in range(order):
        result = np.empty((z, h, 3, ket.shape[-1]))
        for s in range(3):
            k = (hist*3+s) % h
            result[:, :, s] = np.sqrt(u[:, :, s, None])*ket[nxt[:, s, None], k]
        ket = result.reshape(z, h, -1)

    # Compare all history pairs before and after the physical update.
    # Chunking keeps the peak size of the Gram calculation small.
    nontrivial = 0
    for first in range(0, z, 192):
        rows = slice(first, first+192)
        g = ket[rows] @ ket[rows].transpose(0, 2, 1)
        nontrivial = max(nontrivial, 1-g.min())
        close(np.diagonal(g, axis1=1, axis2=2), 1)
        assert g.min() > 0
        moved = np.zeros_like(g)
        for s in range(3):
            k = (hist*3+s) % h
            vec = np.sqrt(u[rows, :, s, None])*ket[nxt[rows, s, None], k]
            moved += vec @ vec.transpose(0, 2, 1)
        close(g, moved)
    assert nontrivial > 1e-13
    return ket


def density(nxt, u, initial, ket, sites):
    words = np.array(list(product(range(3), repeat=sites)))
    charges = (words-1).sum(axis=1)
    weights = P[words].prod(axis=1)
    rho = np.zeros((len(words), len(words)))
    ideal, accept = np.zeros_like(rho), np.zeros_like(rho)
    z, h = initial.shape
    for q in range(-sites, sites+1):
        block = np.flatnonzero(charges == q)
        size = len(block)
        idx = np.ix_(block, block)
        ray = np.sqrt(weights[block])
        ideal[idx] = np.outer(ray, ray)
        accept[idx] = ideal[idx]/(ray @ ray)
        for first in range(0, z, 256):
            rows = np.arange(first, min(first+256, z))
            amp = np.empty((len(rows), size, h))
            end = np.empty_like(amp)
            for column, word in enumerate(block):
                context = rows
                hist = np.arange(h)
                prob = initial[rows].copy()
                for s in words[word]:
                    prob *= u[context[:, None], hist, s]
                    context = nxt[context, s]
                    hist = (hist*3+s) % h
                assert np.all(hist == word % h)
                amp[:, column] = np.sqrt(prob)
                end[:, column] = ket[context, word % h]
            # Different terminal charges never interfere. Equal total
            # steps and a fixed initial context give the same final context
            # for any two paths with nonzero amplitudes.
            traced = (amp @ amp.transpose(0, 2, 1)) * (end @ end.transpose(0, 2, 1))
            rho[idx] += traced.sum(axis=0)
    close(np.diag(rho), weights)
    close(np.trace(rho), 1)
    # The first and last K-1 reduced states must coincide including coherences.
    d = len(words)//3
    close(np.trace(rho.reshape(3, d, 3, d), axis1=0, axis2=2),
          np.trace(rho.reshape(d, 3, d, 3), axis1=1, axis2=3))
    assert np.linalg.eigvalsh(rho)[0] > -3e-12
    diff = ideal-rho
    assert diff.min() > -3e-12
    reject = np.sum(diff*accept)
    distance = np.abs(np.linalg.eigvalsh(diff)).sum()/2
    assert 0 < reject <= distance + 3e-12
    return reject, distance


def run(length, limit):
    nxt, t, joint = source(length)
    target = P.copy()
    close(joint.sum(axis=0), target)
    for sites in range(2, limit+1):
        t, longer = extend(nxt, t, joint)
        target = np.kron(target, P)
        close(longer.sum(axis=0), target)
        ket = memory(nxt, t, sites-1)
        reject, distance = density(nxt, t, joint, ket, sites)
        print(f"{length-2:4} {sites:2} {len(target):5} {ket.shape[-1]:6} "
              f"{reject:.6e} {distance:.6e} {distance*length**6:.4e}")
        joint = longer


if __name__ == "__main__":
    print("   D  K words ketDim rejection    trace_dist   (D+2)^6 trace_dist")
    for value in (24, 32, 48):
        run(value, 4)
    print("All stationary updates, word masses and memory Gram tests within 3e-12.")
