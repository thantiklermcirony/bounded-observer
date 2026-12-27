"""R305. Final reports of the fixed-prefix pretty good experiment.

Run with Python -B. The samples illustrate the analytic bounds in Notes.md.
No Haar concentration claim is inferred from the sample count.
"""

import os

for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

from itertools import combinations
from math import log, log2

import numpy as np


def haar(rng, k):
    A = rng.standard_normal((k, k))+1j*rng.standard_normal((k, k))
    Q, R = np.linalg.qr(A)
    return Q*np.sign(R.diagonal().real)[None, :]


def close(x, y):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y))) < 1e-10


def table(U, m):
    k = len(U)
    d = k//m
    assert d*m == k
    P = np.stack([V.conj().T @ V for V in U.reshape(m, d, k)])
    joint = abs(P)**2/k
    close(joint.sum(axis=(0, 1)), 1/k)
    close(joint.sum(axis=(0, 2)), 1/k)
    close(joint.sum(axis=(1, 2)), 1/m)
    return joint


def terms(rows):
    """Contributions of individual report rows to mutual information, bits."""
    a = np.array(rows)
    total = a.sum(axis=-1, keepdims=True)
    ratios = np.divide(a*a.shape[-1], total, out=np.ones_like(a), where=total > 0)
    return (a*np.log2(np.where(ratios > 0, ratios, 1))).sum(axis=-1)


def info(rows):
    return terms(rows).sum()


def finite(U):
    # 8 outcomes. All deterministic partitions into any number of messages.
    P = table(U, 2)
    k = len(U)
    rows = P.reshape(-1, k)
    n = len(rows)
    masks = np.arange(1 << n)[:, None]
    matrix = ((masks >> np.arange(n)) & 1) @ rows
    contrib = terms(matrix)
    best = np.zeros(n+1)
    counts = np.zeros(n+1, dtype=int)

    def visit(t, blocks):
        if t == n:
            b = len(blocks)
            counts[b] += 1
            best[b] = max(best[b], sum(contrib[s] for s in blocks))
            return
        for j in range(len(blocks)):
            blocks[j] += 1 << t
            visit(t+1, blocks)
            blocks[j] -= 1 << t
        visit(t+1, blocks+[1 << t])

    visit(0, [])
    assert counts.sum() == 4140
    assert np.all(np.diff(best[1:]) > 1e-9)
    close(best[-1], info(rows))
    hit = [max(rows[:, S].max(axis=1).sum() for S in combinations(range(k), b))
           for b in range(1, k+1)]
    assert min(np.diff(hit)) > 1e-8
    print("K=4, m=2    all 4140 partitions")
    print("Best bits for 1 to 8 reports", *(f"{x:.7f}" for x in best[1:]))
    print("Best success 1 to 4 guesses", *(f"{x:.7f}" for x in hit))
    print(f"Keep just i                 {info(P.sum(axis=0)):.7f} bits")
    Q = table(U, 4)
    close(info(Q), info(Q.sum(axis=1)))


def h(n):
    return sum(1/j for j in range(1, n+1))-np.euler_gamma-log(n)


def asymptotic(m, k):
    a, b = 1/m, 1-1/m
    base = a*log(k)+a*log(a)+b*log(b)
    return (base+b*h(1))/log(2), (base+b*h(m-1))/log(2)


def sample(U, m):
    k = len(U)
    a = table(U, m)
    pooled = a.sum(axis=0)
    full, short = info(a), info(pooled)
    named = np.trace(pooled)
    map_full = a.max(axis=-1).sum()
    close(named, map_full)
    close(named, np.trace(a, axis1=1, axis2=2).sum())
    # Within a row i, retaining every suffix label x != i gives the
    # same conditional distribution for both prefixes if m=2.
    if m == 2:
        p = a.copy()
        p[:, np.arange(k), np.arange(k)] = 0
        p /= p.sum(axis=-1, keepdims=True)
        close(p[0], p[1])
    # Verify the exact information-loss identity and the prefix-only
    # classical encoder's inability to use a common nonzero effect.
    row = a/a.sum(axis=2, keepdims=True)
    posterior = pooled*k
    loss = (a*np.log2(row/posterior[None, :, :])).sum()
    close(loss, full-short)
    V = U.reshape(m, k//m, k)
    V = V/np.linalg.norm(V, axis=1, keepdims=True)
    for j, l in combinations(range(m), 2):
        assert np.max(abs((V[j].conj()*V[l]).sum(axis=0))) < .999999
    f, s = asymptotic(m, k)
    print(f"{m:2d}   {full:.6f}  {short:.6f}  {loss:.6f}    "
          f"{f:.6f}  {s:.6f}   {f-s:.6f}     {named:.6f}")


def boundary(U, m):
    k, R = len(U), m//2
    blocks = U.reshape(m, k//m, k)
    pooled = np.zeros((k, k))
    for j, block in enumerate(blocks):
        read = blocks[j % R]
        pooled += abs(read.conj().T @ block)**2/k
    close(pooled.sum(axis=0), 1/k)
    hit = np.trace(pooled)
    # Phase-space bound with a one-element set. All g prefixes discarded
    # from view can only decrease the norm of the horizontal array.
    gram = np.einsum("jdi,ldi->ijl", blocks.conj(), blocks, optimize=True)
    cap = np.linalg.eigvalsh(gram)[:, -1].max()*R/m
    assert hit <= cap+1e-10
    print(f"{m:2d}  {R:2d}    {hit:.6f}   {cap:.6f}    {R/m**2:.6f}")


if __name__ == "__main__":
    rng = np.random.default_rng(305)
    finite(haar(rng, 4))
    U = haar(rng, 512)
    print("One fixed Haar sample K=512. Bits. Rightmost column is success.")
    print(" m   full      keep i    loss        asymptotic terms, same order   hit")
    for m in (2, 4, 8):
        sample(U, m)
    print(" m   R    hit        upper       limit  (merge before measurement)")
    for m in (2, 4, 8):
        boundary(U, m)
