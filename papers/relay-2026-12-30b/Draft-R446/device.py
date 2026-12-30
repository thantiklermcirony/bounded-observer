"""R446. One repeated unitary versus direct enumeration of stopped words.

Python 3.11 and NumPy, synthetic data only. Columns of a linear map label
input basis states for calculation. They are not an extra physical register.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import combinations, product
from math import comb, sqrt
import numpy as np


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=2e-11, rtol=2e-11)


def subsets(start, stop, k):
    for size in range(k+1):
        yield from combinations(range(start, stop), size)


def dimension(n, k, p, q):
    if not k or (not q and p in (0, 1)):
        return 1
    if not p:
        return 2*n+int(q < 1)
    return 1+(3 if q else 1)*sum(comb(n, j) for j in range(1, k+1))


def build(n, k, p, q):
    """The device acts on private label, visible time flag, port, in order."""
    f = n+1
    if k == 0 or (not p and not q):
        return np.eye(2*f), np.ones(1)
    if p == 1:
        return np.kron(np.eye(f), np.diag([1., -1.])), np.ones(1)
    # Negative subset limits suppress a sector entirely.
    free = -1 if q == 1 else (k if p else 0)
    pending = -1 if not q else (k-1 if p else 0)
    labels = [("free", S) for S in subsets(0, n, free)]
    labels += [("red", age, A, bit) for age in range(n)
               for A in subsets(1, n-age, pending) for bit in (0, 1)]
    index = {label: i for i, label in enumerate(labels)}
    m = len(labels)
    assert len(index) == m == dimension(n, k, p, q)
    # At a given readout, a pending label uses a future red slot.
    for s in range(n):
        for A in subsets(1, s+1, pending):
            index["pending", s, A] = index["red", s-max(A, default=0), A, 0]
    a = 1-q
    z = p/a if a else 0.
    launch = np.zeros(m)
    if q < 1:
        launch[index["free", ()]] = sqrt(a**n)
    if q:
        launch[index["pending", 0, ()]] = sqrt(1-a**n)
    check(launch @ launch, 1.)
    size = 2*f*m
    U = np.zeros((size, size))
    given = []

    def row(label, flag, bit):
        return 2*(index[label]*f+flag)+bit

    for S in subsets(0, n-1, free):
        ages = tuple(s+1 for s in S)
        rate = z if len(S) < k else 0.
        for b in (0, 1):
            x = row(("free", S), 0, b)
            given.append(x)
            U[row(("free", ages), 0, b), x] = sqrt(1-rate)
            if rate:
                U[row(("free", (0,)+ages), 0, b), x] = (-1)**b*sqrt(rate)
    for t in range(1, n+1):
        # For q=0 the entire pending sector is unused.
        hazard = 1. if not q or t == n else q/(1-a**(n-t+1))
        for A in subsets(1, t, pending):
            rate = z if len(A) < k-1 else 0.
            for b in (0, 1):
                x = row(("pending", t-1, A), 0, b)
                given.append(x)
                if hazard < 1:
                    U[row(("pending", t, A), 0, b), x] = sqrt((1-hazard)*(1-rate))
                    if rate:
                        U[row(("pending", t, A+(t,)), 0, b), x] = (-1)**b*sqrt((1-hazard)*rate)
                U[row(("red", 0, A, b), t, 0), x] = sqrt(hazard)
                for age in range(n-t):
                    y = row(("red", age, A, b), t, 0)
                    given.append(y)
                    U[row(("red", age+1, A, b), t, 0), y] = 1.
    keep = U[:, given]
    check(keep.T @ keep, np.eye(len(given)))
    other = np.setdiff1d(np.arange(size), given)
    U[:, other] = np.linalg.qr(keep, mode="complete")[0][:, len(given):]
    check(U.T @ U, np.eye(size))
    return U, launch


def run(U, launch, C, n):
    """Visible output on all input matrix units, grouped as a Choi matrix."""
    m, f, d = len(launch), n+1, len(C)
    x = np.zeros((m, f, d, d), complex)
    x[:, 0] = launch[:, None, None]*np.eye(d)
    for _ in range(n):
        x[:, 0] = C @ x[:, 0]
        x = (U @ x.reshape(2*m*f, -1)).reshape(x.shape)
        # Diagnostic only. The next tick uses the unprojected joint amplitudes.
        amps = x.reshape(m, -1)
        yield amps.T @ amps.conj()


def outer(X):
    return np.outer(X, X.conj())


def direct(C, n, k, p, q):
    """Enumerate reference words from their unconditional probabilities."""
    d, f = len(C), n+1
    Z = np.kron(np.diag([1, -1]), np.eye(d//2))
    paths = np.zeros((3, n, f*d*d, f*d*d), complex)
    tail = 0.

    def add(target, word, weight):
        op = np.eye(d)
        flag = 0
        for j in range(n):
            if j < len(word):
                op = C @ op
                if word[j]:
                    op = Z @ op
                block = outer(op)
            elif j == len(word):
                flag = j+1
                # The warning discards the newly prepared port.
                block = sum(outer(np.pad(part, ((0, d//2), (0, 0))))
                            for part in np.split(C @ op, 2))
            sl = slice(flag*d*d, (flag+1)*d*d)
            target[j, sl, sl] += weight*block

    for length in range(n+1):
        warning = int(length < n)
        for word in product((0, 1), repeat=length):
            flips = sum(word)
            prob = p**flips*(1-p-q)**(length-flips)*q**warning
            add(paths[0], word, prob)
            if flips+warning <= k:
                add(paths[2], word, prob)
            else:
                tail += prob
            capped = [b and sum(word[:j+1]) <= k-warning for j, b in enumerate(word)]
            if p == 1:
                capped = word
            add(paths[1], capped if k else [0]*n, prob)
    return paths, tail


def test(C, n, k, p, q):
    U, launch = build(n, k, p, q)
    (ideal, capped, common), tail = direct(C, n, k, p, q)
    d = len(C)
    distances = []
    for j, actual in enumerate(run(U, launch, C, n)):
        check(actual, capped[j])  # Includes every off-diagonal flag block.
        for candidate in (ideal[j], actual):
            residual = candidate-common[j]
            assert np.linalg.eigvalsh(residual)[0] > -2e-10
            trace = np.trace(residual.reshape((n+1)*d, d, (n+1)*d, d), axis1=0, axis2=2)
            check(trace, tail*np.eye(d))
        distances.append(abs(np.linalg.eigvalsh(actual-ideal[j])).sum()/(2*d))
    assert max(distances) <= tail+2e-10
    print(f"{n:2} {k:2} {p:5.2f} {q:5.2f} {len(launch):7} {tail:10.7f} {max(distances):12.7f}")


def early():
    U, launch = build(2, 1, .25, .25)
    first = next(run(U, launch, np.eye(2), 2))
    # Quiet block, input |+>, output |->.
    probe = np.kron(np.array([1, -1]), np.ones(2))/2
    got = probe @ first[:4, :4] @ probe
    check(got, .25-.25**2)
    print(f"First-tick quiet minus probability: device {got.real:.4f}, reference 0.2500.")
    print("First-tick tail above one event is zero. The horizon bound still holds.")


def verify_shared_labels():
    count = 0
    for n in range(1, 11):
        for k in range(1, n+1):
            slots = {(j, A, b) for j in range(n)
                     for A in subsets(1, n-j, k-1) for b in range(2)}
            wait = {(s-max(A, default=0), A, 0) for s in range(n)
                    for A in subsets(1, s+1, k-1)}
            C = sum(comb(n, j) for j in range(1, k+1))
            assert wait <= slots and len(wait) == C and len(slots) == 2*C
            for tick in range(n+1):
                live = {(j, A, b) for j, A, b in wait if j+max(A, default=0) == tick}
                warned = {(tick-t, A, b) for t in range(1, tick+1)
                          for A in subsets(1, t, k-1) for b in range(2)}
                assert warned <= slots and not live.intersection(warned)
                count += 1
    print(f"Shared labels: {count} horizon/cap/tick cases, no private overlaps at readout.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    rng = np.random.default_rng(446)
    C = np.linalg.qr(rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4)))[0]
    print("Private dimension, horizon tail, largest normalized Choi distance over prefixes")
    print(" N  k     p     q private       tail     max-dist")
    for data in [(1, 1, .25, .75), (3, 0, .22, .17), (3, 1, .22, .17),
                 (3, 2, .22, .17), (3, 3, .22, .17), (4, 2, .31, .12),
                 (4, 2, .35, 0.), (4, 2, 0., .27), (2, 1, 0., 1.),
                 (3, 2, 1., 0.), (3, 1, 0., 0.)]:
        test(C, *data)
    print("All visible maps and common positive substates checked through every prefix.")
    verify_shared_labels()
    early()
