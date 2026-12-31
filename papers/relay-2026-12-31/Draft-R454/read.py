"""R454 Read. Deterministic finite tests, unit time and R=1.

Run with Python 3.11, NumPy and SciPy. No sampling or trajectory files.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import combinations
from math import exp, factorial, pi
import numpy as np
from scipy import sparse
from scipy.linalg import hessenberg
from scipy.sparse.linalg import expm_multiply


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-10, rtol=2e-10)


def root(M):
    return np.sqrt(np.convolve(np.ones(M), np.ones(M))) / M


def fourier(q):
    return np.exp(2j*pi*np.outer(np.arange(q), np.arange(q))/q) / np.sqrt(q)


def exterior2(A):
    """Matrix of exterior square in the orthonormal ordered pair basis."""
    i, j = np.triu_indices(A.shape[0], 1)
    k, l = np.triu_indices(A.shape[1], 1)
    return A[i[:, None], k]*A[j[:, None], l] - A[i[:, None], l]*A[j[:, None], k]


def directions():
    # Two nonorthogonal complex letters. The q-point rule is exact for the
    # one-body unbinned integral because no nonzero difference reaches q.
    M = 7
    u = root(M)
    q = len(u)
    Q = np.eye(q)-np.outer(u, u)
    y = np.array([[1, 1/np.sqrt(2)], [0, 1j/np.sqrt(2)]])
    z = y * np.sqrt([.4, .6])
    D = np.kron(Q @ np.diag(u**2) @ Q, z @ z.conj().T)
    packets = np.kron(Q @ (u[:, None]*fourier(q).conj()), z)
    close(packets @ packets.conj().T, D)
    print("Two nonorthogonal flavours. Direct age and label sums, M=7.")
    print("n    trace       floor       largest     ceiling")
    for n, mat, cols in [(1, D, packets), (2, exterior2(D), exterior2(packets))]:
        # Summing unordered pairs of columns already absorbs the simplex 1/2.
        close(mat, cols @ cols.conj().T)
        spectrum = np.linalg.eigvalsh(mat)*exp(-1)
        lo = exp(-1)*(1-n*(n+1)/(2*M))/factorial(n)
        hi = exp(-1)/M**n
        assert spectrum[0] >= -1e-12 and spectrum[-1] <= hi+1e-12
        assert spectrum.sum() >= lo-1e-12
        print(f"{n}    {spectrum.sum():.8f}  {lo:.8f}  {spectrum[-1]:.8f}  {hi:.8f}")


def windows(q, bins, h):
    # Map each Fourier outcome to the nearest of 'bins' circular cells.
    cell = np.floor(np.arange(q)*bins/q+.5).astype(int) % bins
    offset = (np.arange(bins)[:, None]-cell[None, :]) % bins
    mask = np.minimum(offset, bins-offset) <= h+1
    allowed = (mask.astype(int) @ mask.T) == 0
    assert 1-allowed.mean() <= (4*h+5)/bins+1e-12
    return mask, allowed


def compatibility(q, bins, h):
    # For raw cells p,r count reports assigning one window to p and one to r.
    # Disjointness gives unique assignment. Two arrival orders cancel 2!.
    mask, ok = windows(q, bins, h)
    A = mask.astype(int)
    counts = A.T @ ok @ A
    if q <= 45:
        brute = np.zeros((q, q), int)
        for i, j in combinations(range(bins), 2):
            if ok[i, j]:
                m = np.outer(mask[i], mask[j])
                brute += m | m.T
        close(counts, brute)
    assert A.sum(axis=0).max() <= 2*h+3
    assert counts.max() <= (2*h+3)**2
    beta = exp(-1)*((2*h+3)/bins)**2
    raw = exp(-1)*counts.max()/bins**2
    assert raw <= beta+1e-14
    return counts.max(), raw, beta


def check_triples():
    # A raw outcome with repeated cells cannot pass disjoint windows.
    # Enumerate the remaining outcomes and all distinct report sets.
    q, h = 25, 2
    mask, ok = windows(q, q, h)
    raw = np.array(list(combinations(range(q), 3)))
    counts = np.zeros(len(raw), int)
    for i, j, k in raw:
        if ok[i,j] and ok[j,k] and ok[i,k]:
            good = np.ones(len(raw), bool)
            for cell in (i, j, k):
                good &= mask[cell, raw].sum(axis=1) == 1
            counts += good
    assert 0 < counts.max() <= (2*h+3)**3
    assert exp(-1)*counts.max()/q**3 <= exp(-1)*((2*h+3)/q)**2
    print(f"q=25, three jumps. At most {counts.max()} compatible triples, bound 343.")


def check_tail(M):
    u = root(M)
    q = len(u)
    close(np.abs(np.diff(np.r_[0., u, 0.])).sum(), 2/np.sqrt(M))
    cells = np.arange(q)
    qt = (np.arange(6*q)+.173)/6
    delta = (qt[:, None]-cells+q/2) % q-q/2
    wave = (np.exp(-2j*pi*np.outer(qt/q, cells))*u) @ fourier(q).T
    prob = abs(wave)**2
    close(prob.sum(axis=1), 1.)
    assert np.max(prob*delta**2) <= q/(4*M)+1e-12
    for h in range(2, q//2+1):
        assert (prob*(abs(delta)>h)).sum(axis=1).max() <= 1/(h-1)+1e-12
    return (prob*(abs(delta)>2)).sum(axis=1).max()


def age_read(M, bins, h=2):
    """Integrate the two-occupation test over every disjoint pair of bins.

    For one flavour and port jump X, S=I. In the n-jump n-particle
    component every flip creates. Free propagation is the exterior power,
    so the comparison is exact in this component, even at finite M.
    """
    u = root(M)
    q = len(u)
    mask, ok = windows(q, bins, h)
    j = np.arange(q)
    F = fourier(q)
    transform = F @ (np.eye(q)-np.outer(u, u))
    # Uniform ages conditional on one bin. The sinc integral includes both
    # sides of the cut at zero by periodicity. Project BEFORE rotating.
    center = np.exp(-2j*pi*np.outer(np.arange(bins)/bins, j))*u
    wave = center[:, :, None]*center.conj()[:, None, :]
    wave *= np.sinc((j[:, None]-j)/bins)
    A = transform @ wave @ transform.conj().T
    close(A.mean(axis=0), transform @ np.diag(u**2) @ transform.conj().T)
    tr = np.diagonal(A, axis1=1, axis2=2).real @ mask.T
    one = tr.diagonal().mean()
    # Expand the squared 2 by 2 determinant for all modes in windows i,j.
    i, l = np.where(np.triu(ok, 1))
    acc = np.zeros((bins, bins))
    if len(i):
        members = np.where(mask)[1].reshape(bins, -1)
        p, r = members[i, :, None], members[l, None, :]
        cross = (A[i[:, None, None], p, r]*A[l[:, None, None], r, p]).sum((1, 2))
        passed = tr[i, i]*tr[l, l]+tr[i, l]*tr[l, i]-2*cross.real
        assert passed.min() >= -1e-12 and passed.max() <= 1+1e-12
        acc[i, l] = exp(-1)*passed/bins**2
    two = 2*np.e*acc.sum()
    assert 0 <= one <= 1 and 0 <= two <= ok.mean()+1e-12
    lower = exp(-1)/2 - (4*h+5)/bins - 2/(h-1) - 4/np.sqrt(h-1) - 4/M
    if bins == q:
        assert acc.sum() >= lower
    return one, two, acc


def finite_lab(M):
    """Build Line's actual spin matrix with the optional J=2 reserve.

    Each tuple records occupied sites. The reserve is fixed by occupation
    outside the port. The truncated shifts on the first bond have unit weight.
    """
    u = root(M)
    q = len(u)
    v = u.copy()
    v[0] -= 1
    V = np.eye(q)-2*np.outer(v, v)/(v@v)
    h, U = hessenberg((V*(2*pi*np.arange(q))) @ V.T, calc_q=True)
    signs = np.cumprod(np.r_[1., np.sign(np.diag(h, -1))])
    V = signs[:, None]*(U.T @ V)
    h = signs[:, None]*h*signs
    close(V[0], u)
    close(h @ V, V*(2*pi*np.arange(q)))
    close(h, h.T)
    basis = [s for n in range(3) for s in combinations(range(1, q), n)]
    basis += [(0,)+s for s in basis]
    ix = {s: i for i, s in enumerate(basis)}
    rows, cols, vals = [], [], []
    flip = []
    for col, s in enumerate(basis):
        flip.append(ix[s[1:] if 0 in s else (0,)+s])
        rows.append(col)
        cols.append(col)
        vals.append(sum(h[j, j] for j in s))
        for j in s:
            for l in [j-1, j+1]:
                if 0 <= l < q and l not in s:
                    pair = tuple(sorted((set(s)-{j}) | {l}))
                    if pair in ix:
                        rows.append(ix[pair])
                        cols.append(col)
                        vals.append(h[l, j])
    H = sparse.csr_matrix((vals, (rows, cols)), shape=(len(basis),)*2)
    close(sparse.linalg.norm(H-H.T), 0.)
    idx = [np.array([ix[s] for s in combinations(range(1, q), n)]) for n in [1, 2]]
    return H, np.array(flip), V, idx


def direct_bins(M, acc):
    # Independent Gauss integration of squared two-packet determinants.
    # The split bin around zero can be integrated through zero by periodicity.
    u = root(M)
    q = len(u)
    mask, ok = windows(q, q, 2)
    x, w = np.polynomial.legendre.leggauss(12)
    t = (np.arange(q)[:, None]+x/2)/q
    f = np.exp(-2j*pi*t[:, :, None]*np.arange(q))*u
    wave = (f-(f@u)[:, :, None]*u) @ fourier(q).T
    for i, j in np.argwhere(np.triu(ok, 1)):
        p, r = np.where(mask[i])[0], np.where(mask[j])[0]
        x1 = wave[i][:, p][:, None, :, None]*wave[j][:, r][None, :, None, :]
        x2 = wave[j][:, p][None, :, :, None]*wave[i][:, r][:, None, None, :]
        probability = (w @ (abs(x1-x2)**2).sum(axis=(2,3)) @ w)/4
        close(exp(-1)*probability/q**2, acc[i,j])


def physical_test(M, acc):
    H, flip, V, indices = finite_lab(M)
    q = len(V)
    F = fourier(q) @ V.T
    F2 = exterior2(F[:, 1:])
    pq = np.triu_indices(q, 1)
    u = V[0]
    mask, ok = windows(q, q, 2)
    # Direct physical no-jump and flip evolutions, conditional on two flips.
    for t1, t2 in [(.07, .558), (.18, .181), (.39, .91), (.42, .998)]:
        init = np.zeros(H.shape[0])
        init[0] = 1.
        step = expm_multiply(-1j*(t2-t1)*H, init[flip])
        true = expm_multiply(-1j*(1-t2)*H, step[flip])
        close(np.linalg.norm(true), 1.)
        energy = np.exp(-2j*pi*np.outer([1-t2, 1-t1], np.arange(q)))*u
        packets = energy @ V.T
        packets[:, 0] = 0.
        expected = exterior2(packets.T)[:, 0]
        current = true[indices[1]]
        close(current, exterior2(packets[:, 1:].T)[:, 0])
        close(F2 @ current, exterior2(F @ packets.T)[:, 0])
        close(np.vdot(current, current), np.vdot(expected, expected))
    # Simulate an independent, initially maximally mixed two-level source.
    # The source has a free term and a noncommuting coupling to port X.
    X = sparse.csr_matrix((np.ones(len(flip)), (flip, np.arange(len(flip)))))
    total = (sparse.kron(H, np.eye(2)) +
             sparse.kron(sparse.eye(len(flip)), np.diag([-1., 1.])) +
             sparse.kron(X, np.array([[.8, 2.1], [2.1, -.3]]))).tocsr()
    joint = expm_multiply(-1j*total, np.eye(total.shape[0], 2)/np.sqrt(2))
    close(joint.conj().T @ joint, np.eye(2)/2)
    joint = joint.reshape(len(flip), 2, 2)
    D = (V[1:]*(u**2)) @ V[1:].T
    print(f"Closed two-state source, mixed rank 2, q={q}. Laboratory support test.")
    print("n  rank   simulator    count contribution   rank floor")
    for n, idx, density in [(1, indices[0], D), (2, indices[1], exterior2(D))]:
        block = joint[idx].reshape(len(idx), 4)
        dirs, s, _ = np.linalg.svd(block, full_matrices=False)
        rank = np.count_nonzero(s > 1e-12)
        basis = dirs[:, :rank]
        empty = np.linalg.norm(block-basis @ (basis.conj().T @ block))**2
        assert empty < 1e-12
        mass = exp(-1)*np.trace(density)
        hit = mass-exp(-1)*np.trace(basis.conj().T @ density @ basis).real
        floor = mass-4*exp(-1)/M**n
        assert hit >= floor-1e-12 and rank <= 4
        print(f"{n}   {rank}     <1e-12      {hit:.8f}           {floor:.8f}")
    # Joint fixed POVM. Unordered disjoint pairs are the reporting alphabet.
    # Each effect is twice an equatorial ray projector divided by its size.
    bins = np.argwhere(np.triu(ok, 1))
    size = len(bins)
    rays = np.stack([np.ones(size), np.exp(2j*pi*np.arange(size)/size)], axis=1)
    rays /= np.sqrt(size)
    close(rays.conj().T @ rays, np.eye(2))
    raw = (F2 @ joint[indices[1]].reshape(len(indices[1]), 4)).reshape(-1, 2, 2)
    close(np.linalg.norm(raw), np.linalg.norm(joint[indices[1]]))
    p, r = pq
    marginal = (abs(raw)**2).sum(axis=(1, 2))
    overlap = 0.
    accepted = 0.
    for (i, j), v in zip(bins, rays):
        compatible = (mask[i,p] & mask[j,r]) | (mask[j,p] & mask[i,r])
        amp = np.einsum("a,par->pr", v.conj(), raw[compatible])
        a = np.vdot(amp, amp).real
        assert a <= 2/size*marginal[compatible].sum()+1e-13
        overlap += min(a, acc[i,j])
        accepted += a
    _, maximum, beta = compatibility(q, q, 2)
    assert overlap <= np.sqrt(2*maximum)+1e-12
    print(f"{size} reports. Source accepts {accepted:.9f}, target {acc.sum():.9f}.")
    print(f"Overlap {overlap:.9f} <= sqrt(2 beta) {np.sqrt(2*beta):.9f}.")


def main():
    directions()
    print("Port flip X, one flavour, R=1, h=2. Conditional on 1 or 2 jumps.")
    print("fine = q bins. coarse = 15 bins. Both include the site-zero test.")
    print(" q    fine one   fine two   coarse two   max tail sampled   pairs   raw max    beta(k=2)")
    for q in [15, 45, 75, 105]:
        M = (q+1)//2
        tail = check_tail(M)
        one, two, a = age_read(M, q)
        coarse = age_read(M, 15)[1]
        assert coarse <= 2/15+1e-12
        pairs, raw, beta = compatibility(q, q, 2)
        compatibility(q, 15, 2)
        print(f"{q:3d}   {one:.6f}   {two:.6f}   {coarse:.6f}      {tail:.6f}"
              f"           {pairs:2d}    {raw:.7f}  {beta:.7f}")
    assert two > .8
    print("Pairs count compatible unordered reports per raw output, maximum.")
    print("15 bins cap two-jump agreement at 2/15 from window collisions alone.")
    check_triples()
    direct_bins(8, age_read(8, 15)[2])
    print("q=15. Direct age quadrature agrees with every disjoint-bin integral.")
    for M in [8, 16]:
        physical_test(M, age_read(M, 2*M-1)[2])
    print("Finite tests passed. Synthetic checks only.")


if __name__ == "__main__":
    main()
