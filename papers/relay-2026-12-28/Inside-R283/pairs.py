"""R283. Exact gaps for one uniformly random pair of N raw outputs.

Use the unfiltered two-setting measurement in compare.py, with the pair
and the fair setting independent of the prepared state. P is the projector
onto the fully symmetric subspace of the 2N paired pseudospins, zero off
the paired code. It is the span of g(z) tensor-powered N times, by taking
Fourier coefficients in z. Write p = 1 - Tr(P rho). The mean flag rate
lies between gap*p and p, with the following sharp lower coefficients.

    ideal pair test, all N >= 2                     1/(N-1)
    two settings on unrestricted Fock space         1/3, 4/9, 1/(N-1)
                                                    N=2, 3, >=4
    two settings promised local triplets            1/(N-1)
    two settings promised paired bits only          min(4/(3N),1/(N-1))

Proof. At each site align ports as (A0,A1,B1,B0), with B relabelled
to follow its partner. The two pair creators A_r^dagger B_r^dagger are
spin raisers, vanishing on singly occupied port pairs. Their sum, adjoint
and (n_total-2)/2 generate the site's spin. The 16 states split into an
even triplet T, five even singlets S and four odd spin doublets O. The
triplet is vacuum, normalized sum of the pairs, and both pairs. P is
total spin N. Sum flag effects over the edges before dividing by C(N,2).

Ideal. An edge accepts just spin 2. A site outside T costs at least N-1
over incident edges. On T tensor T, evaluating spins 0,1,2 gives

    I - P2 = (1 - S_i dot S_j)/3 + (I - swap_ij)/6,

where S_i now denotes the site's spin operator. The first term summed at
total spin J gives [N(N+1)-J(J+1)]/6. At J<=N-2 this is at least
(2N-1)/3 >= N/2. At J=N-1 the highest weights are sum-zero single
lowerings of the fully polarized ket. The sum of I-swap is the complete
graph Laplacian, N there, and commutes with lowering. Hence the exact
first cost is N/2. This also proves sharpness on triplet inputs. Each
test accepts P with certainty, giving the stated upper bound by positivity
of the mean match on the orthogonal complement.

Actual. The total raising operator is invariant under U on A and conjugate
U on B. The match projector before rotation commutes with it, since an
unpaired port remains unpaired. Thus match commutes with total pair spin.
The settings differ by parity on the second site, so their mean Q preserves
both site parities. For a nonconsecutive pair i<j, bringing j next to i
produces a sign (-1)^(parity_j times intervening parity) on each side of
a matrix element. The signs cancel on Q. The mean effect therefore uses
ordinary site tensors even in a state coherent across local parities.

The nine triplet products reduce Q, with Q=P2 there. Indeed in each
matched count k, the class sums v_a of compare.py have matched amplitudes
n_a/C(4,k) on every row. Thus the compression is a projector, which
forces the off-block matrix to vanish for a positive contraction.
Opposite site parities always flag. Among the remaining even pairs,
T S plus S T has spin 1, while S S has spin 0, so they reduce Q separately.
On T S plus S T the largest match is 1/3. To see this, lower to total
particle number two. Only one A and one B can match. If V has columns the
four pulled-back matches, then V^* parity_j V = (ones-I)/3 by the squared
moduli of U diag(1,1,-1,-1) U^*. The even-even match spectrum off zero
is that of (I + V^* parity_j V)/2. The unit ray belongs to T T.
The normalized symmetric combination of Z on one site and vacuum on the
other attains 1/3 by direct substitution, where Z is the normalized
difference of the pair states. All other non-triplet sectors have match
at most 2/3 by the two-setting overlap calculation in compare.py.

Consequently the number r of sites outside T is conserved by the sum.
On r>=1, summing the one-bad and two-bad costs yields

    [2 r (N-r) + C(r,2)]/3.

This concave bound is minimized at an endpoint, giving at least N/2
for N>=4. One uniform Z among vacua attains 2(N-1)/3, the r=1 endpoint.
At N=2 the two-bad cost 1/3 is attained below. In the paired-bit code
the only bad direction is Z, and Z Z always flags by the next formula.
Its two-bad cost becomes one, so r=1 gives the least defect bound there.

The three-site exception. At r=3 a parity split costs at least two.
Three odd sites have local A-minus-B charges +/-1, hence at least one
edge of like signs which cannot match. Adding the other two bounds gives
at least 5/3. This counting is an operator bound using the diagonal
charge projectors, even on superpositions.

For three even singlets order each S basis as

    AA, BB, Z, X=A0 B1, Y=A1 B0   (B indices here are relabelled).

In this basis Q on S S equals (2/3) times the projector onto the two
orthonormal coefficient matrices D and E, where

    D = (|BB,AA> + |Z,X> + |X,Y> - |Y,Z>)/2
    E = (|AA,BB> + |Z,Y> + |Y,X> - |X,Z>)/2.

For a direct verification, order the two-element subsets lexicographically.
Let W be the two-minors of U, and take the output combinations
v=(1,-1,0,0,-1,1)/2 and w=(1,1,-2,-2,1,1)/sqrt(12).
The input coefficient matrix in A-then-B order for amplitudes h is
W^* diag(h) W. Regrouping to sites multiplies entry I,J by
(-1)^(#I on site two times #J on site one). Projection onto S S for
h=(v +/- i w)/sqrt(2) gives sqrt(2/3) exp(+/- i pi/6) times D or E,
respectively. These exhaust the nonzero S S directions. Indeed the
even-even compression uses (I + ones/9 + complement/3)/2 in match
coordinates, from the k=2 overlap in compare.py. Its multiplicities are
one unit ray in T T, three eigenvalues 1/3 from the spin-one sector
by raising from k=1, and two eigenvalues 2/3.

Let each edge embedding have columns D,E tensored with the free third
site. Between different edges the overlap is a two-by-two block matrix.
Each block contracts one shared index, a product of two matrices of norm
1/2, possibly transposed. Hence the overlap norm is at most 1/2. The
Gram of all three embeddings has norm at most 1+2/2=2 by block row sums.
The sum of matches is at most 4/3, so this sector costs at least 5/3.
At N=3 the r=2 bound is also 5/3. The minimum is the uniform Z cost
4/3 divided by three edges. No independence of outputs is required.

Zero flags certify support only. The amplitudes or weights across total
counts still matter. These constants do not apply after the upper cutoff.
"""

from itertools import combinations
from math import comb, pi, sqrt

import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-12, rtol=0)


def pulled():
    """Build both raw effects with signed minors in site-major Fock order."""
    o = np.exp(2j*pi/3)
    u = np.array([[sqrt(3), 0, sqrt(3), 0],
                  [1, sqrt(2), -1, sqrt(2)],
                  [1, sqrt(2)*o, -1, sqrt(2)*o**2],
                  [1, sqrt(2)*o**2, -1, sqrt(2)*o]], complex)/sqrt(6)
    check(u.conj().T @ u, np.eye(4))
    rot = np.zeros((8, 8), complex)
    rot[:4, [0, 1, 4, 5]] = u
    rot[4:, [2, 3, 6, 7]] = u.conj()
    vs = []
    for k in range(5):
        rows = list(combinations(range(4), k))
        v = np.zeros((256, len(rows)), complex)
        for cols in combinations(range(8), 2*k):
            idx = sum(1 << ((j+4) % 8) for j in cols)
            for r, a in enumerate(rows):
                out = a + tuple(j+4 for j in a)
                v[idx, r] = np.linalg.det(rot[np.ix_(out, cols)]).conjugate()
        vs.append(v)
    v = np.column_stack(vs)
    check(v.conj().T @ v, np.eye(16))
    parity = np.array([(-1)**a.bit_count() for a in range(16)])
    sign = np.tile(parity, 16)
    m = v @ v.conj().T
    q = (m + sign[:, None]*m*sign[None, :])/2
    # A spectator of odd parity conjugates the mean effect by this sign.
    check(q, sign[:, None]*q*sign[None, :])
    return q, vs[2]


def bases():
    e = np.eye(16)
    t = np.stack([e[0], (e[5]+e[10])/sqrt(2), -e[15]], axis=1)
    s = np.stack([e[3], e[12], (e[5]-e[10])/sqrt(2), e[9], e[6]], axis=1)
    odd = [a for a in range(16) if a.bit_count() % 2]
    o = e[:, odd]
    charge = np.array([(a & 3).bit_count() - (a >> 2).bit_count() for a in odd])
    b = np.column_stack((t, s, o))
    check(b.T @ b, e)
    return t, s, o, charge


def two_sites():
    q, v = pulled()
    t, s, o, charge = bases()
    tt, ss, oo = [np.kron(a, a) for a in (t, s, o)]
    one = np.column_stack((np.kron(t, s), np.kron(s, t)))
    check(q @ np.kron(o, np.column_stack((t, s))), 0)
    check(q @ np.kron(np.column_stack((t, s)), o), 0)
    p2 = np.zeros((9, 5))
    for i in range(3):
        for j in range(3):
            p2[3*i+j, i+j] = sqrt(comb(2, i)*comb(2, j)/comb(4, i+j))
    p2 = p2 @ p2.T
    check(q @ tt, tt @ p2)
    q1 = one.T @ q @ one
    check(q @ one, one @ q1)
    check(np.linalg.eigvalsh(q1), [0]*21 + [1/3]*9)
    z0 = (np.kron(s[:, 2], t[:, 0]) + np.kron(t[:, 0], s[:, 2]))/sqrt(2)
    check(q @ z0, z0/3)
    qo = oo.T @ q @ oo
    check(q @ oo, oo @ qo)
    check(np.linalg.eigvalsh(qo)[-1], 2/3)
    check(qo[:, (charge[:, None] == charge).ravel()], 0)

    d = np.zeros((5, 5))
    d[1, 0] = d[2, 3] = d[3, 4] = 0.5
    d[4, 2] = -0.5
    e = np.zeros((5, 5))
    e[0, 1] = e[2, 4] = e[4, 3] = 0.5
    e[3, 2] = -0.5
    rays = np.column_stack((d.ravel(), e.ravel()))
    a = np.array([1, -1, 0, 0, -1, 1])/2
    b = np.array([1, 1, -2, -2, 1, 1])/sqrt(12)
    for k, sign in enumerate((1, -1)):
        check(ss.T @ v @ ((a + sign*1j*b)/sqrt(2)),
              sqrt(2/3)*np.exp(sign*1j*pi/6)*rays[:, k])
    qs = (2/3)*rays @ rays.T
    check(q @ ss, ss @ qs)
    print("Fock match verified  TT=P2   one defect max=1/3   SS and OO max=2/3")
    return p2, qs, np.column_stack((t, s)), q


def edge_sum(pair, dim, n):
    edge = np.kron(pair, np.eye(dim**(n-2))).reshape([dim]*(2*n))
    total = np.zeros((dim**n, dim**n))
    for i, j in combinations(range(n), 2):
        order = [i, j] + [k for k in range(n) if k not in (i, j)]
        axes = list(np.argsort(order))
        total += edge.transpose(axes + [a+n for a in axes]).reshape(total.shape)
    return total


def main():
    p2, qs, even, q = two_sites()
    for n in range(2, 6):
        spec = np.linalg.eigvalsh(edge_sum(np.eye(9)-p2, 3, n))
        check(spec[:2*n+1], 0)
        check(spec[2*n+1], n/2)
        print(f"N={n}  triplet gap={spec[2*n+1]/comb(n, 2):.8f}")

    ss_max = np.linalg.eigvalsh(edge_sum(qs, 5, 3))[-1]
    assert ss_max < 4/3 + 1e-12
    print(f"three singlets  sum of matches max={ss_max:.8f}")
    ee = np.kron(even, even)
    qe = ee.T @ q @ ee
    check(qe.imag, 0)
    for n in (2, 3):
        h = edge_sum(np.eye(64)-qe.real, 8, n)
        labels = np.array(np.unravel_index(np.arange(8**n), [8]*n))
        count = (labels >= 3).sum(axis=0)
        check(h[count[:, None] != count], 0)
        lows = []
        for r in range(1, n+1):
            block = h[np.ix_(count == r, count == r)]
            lows.append(np.linalg.eigvalsh(block)[0])
        check(lows[0], 2*(n-1)/3)
        check(min(lows), 1/3 if n == 2 else 4/3)
        paired = ((labels < 3) | (labels == 5)).all(axis=0)
        spec = np.linalg.eigvalsh(h[np.ix_(paired, paired)])
        check(spec[2*n+1], 2*(n-1)/3)
        print(f"N={n}  even raw costs by defect count from 1  "
              + " ".join(f"{x:.8f}" for x in lows))
    print("two-setting full-space gaps  N=2 1/3   N=3 4/9   N>=4 1/(N-1)")


if __name__ == "__main__":
    main()
