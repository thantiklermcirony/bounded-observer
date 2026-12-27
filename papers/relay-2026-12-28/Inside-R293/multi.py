"""R293. Pure contacts with a specified spectrum

Every reading is an arbitrary balanced projector and its complement on
an even-dimensional visible register. The signal is returned on the
chosen branch. Only the classical outcomes and a terminal bit leave the
experiment. Choices of basis are private and may depend on past answers.
The hidden device is finite, includes its purifying registers and has
no uncontrolled classical mixture. We ask for the largest difference in
terminal yes probabilities if all readings are omitted, for two devices
indistinguishable under every compulsory policy.

One contact
-----------
Write the initial pure signal and memory state in Schmidt coordinates
as psi=vec(sqrt(rho)), with trace-one positive definite rho of size m.
Identical branch probabilities in every balanced basis give the same
rho. Indeed the sum of any m/2 eigenvalues of the difference is zero,
so exchanging one at a time forces them all equal and zero. A private
change of basis identifies the two purifications on the used subspace.
All subsequent processing pulls back to terminal effects there. Their
difference D is a Hermitian contraction, with

    <P psi,D P psi>=0   for every balanced P,

suppressing identity factors. Set
    eta=vec(rho^(-1/2))/sqrt(tr(rho^(-1))),
    c=<eta,psi>=m/sqrt(tr(rho^(-1))).

The exact largest hidden gap is c. For the upper bound, subtract the
complementary equation. Then Re<psi,D A psi>=0 for A=2P-I and by
linearity for every traceless Hermitian A. Differences of coordinate
subsets give diagonal differences, and a change of basis is arbitrary.
In particular choose A=I-m rho^(-1)/tr(rho^(-1)), so (I-A)psi=c eta.
The omitted gap has absolute value |c Re<psi,D eta>|<=c.

For attainment take
    D = |psi><eta| + |eta><psi| - c I.
It interchanges psi and eta and is -c on the orthogonal complement,
hence is a Hermitian contraction also when eta=psi. For every balanced
P one has <eta,P psi>=c/2 and <psi,P psi>=||P psi||^2. The required
expectation vanishes. Effects (I+D)/2 and (I-D)/2 give omitted gap c.
If rho is singular, use c=0. There is then a traceless Hermitian A
acting as the identity on the support, proving gap zero.

Several independent input pairs
--------------------------------
Prepare the pure tensor product of the initial pairs and present each
signal once. Keep all returned registers for a joint terminal test.
Allow arbitrary private terminal processing. The next conclusions apply
to this architecture, not an upper bound on devices that mix the signals
between contacts. Such devices still include the lower constructions.

For each spectrum define c_i as above and put
    l_i = (1+sqrt(1-c_i^2))/2,
    s_i = sum of the largest m_i/2 eigenvalues if full rank,
          and 1 if singular,
    L = product_i l_i,   S = product_i s_i.
Define G(x)=1 for x<=1/2 and G(x)=2 sqrt(x(1-x)) otherwise. The largest
hidden gap g satisfies

    G(L) <= g <= G(S).

The bounds coincide when each spectrum is constant separately on its
upper and lower halves, including all qubits. In fact Cauchy-Schwarz
on the two halves gives c_i^2 <= 4 s_i (1-s_i), with equality for these
full-rank two-level spectra. In particular two pure four-level pairs
with eigenvalues (1/3,1/3,1/6,1/6) each permit opposite certain hidden
answers. Their L=S=4/9. Each single-pair gap is only 2 sqrt(2)/3.
All qubit inputs obey the exact threshold S<=1/2 for a complete gap.

Upper proof. Singular slots may be removed from the comparison. Fix
every other branch, subtract complementary tests in the singular slot
and use its traceless A acting as identity on the support as above.
This proves a zero difference with that slot omitted. Conversely a
construction may ignore singular slots entirely. When at most one
full-rank slot remains use the sharper single-slot conclusion.

The untouched vector psi is a product. The branch choosing
the upper half at every slot and obtaining all yes has probability S.
Its normalized vector u has |<u,psi>|^2=S. Its terminal difference
vanishes. For S>1/2 subtract (2S-1)|u><u| from |psi><psi| when pairing
with D. The trace norm of the difference is 2 sqrt(S(1-S)), by the
two eigenvalues on their span. This proves the bound. Identifying the
purifications is legitimate since the individual outcome marginals
again determine each input density matrix.

Lower proof. At a single pair with 0<c<1 choose an orthonormal basis
of the span of psi and eta in which they have coordinates (a,b) and
(b,a), with a=sqrt(l), b=sqrt(1-l). This is possible because 2ab=c.
Send that subspace to a qubit with an unchanged private flag. Each
orthogonal complement basis vector indexed by j goes isometrically to

    sqrt((1-c)/2) |+>|j,+> + sqrt((1+c)/2) |->|j,->,

where |+>,|-> are eigenvectors of X and all flags are orthogonal.
Thus the pullback of X is exactly the single-slot D. On any measured
branch the qubit has zero X expectation. Its Y expectation is also zero
since both <psi,P psi> and <eta,P psi> are real, and the other flags
give real qubit states. So the measured qubit is diagonal, while the
untouched one is pure with amplitudes (a,b). For c=1 use psi -> |+>
and send each complement vector to |-> with distinct flags. For c=0
send every basis state to |0> with its own flag.

After decoding all pairs every conditional measured state on the
qubits is diagonal, including for adaptive basis choices. With readings
omitted the qubits are in a pure superposition v of nonnegative square
roots of product probabilities w_x. Its largest probability is L.
Find a Hermitian contraction F with zero diagonal and expectation G(L).

If L>1/2 and L<1, let u be v with the largest component removed and
renormalized. Exchange that largest basis vector with u and put zero
on the remaining subspace. The expectation is 2 sqrt(L(1-L)). If
L=1 use zero. If L<=1/2, partition the unit circle into consecutive
arcs of lengths w_x. Put h_xy equal to the length of intersection
of arc x with arc y rotated by half a turn. This symmetric array has
zero diagonal and row sums w_x. On the positive weights set

    F_xy = h_xy/sqrt(w_x w_y),

and set the other entries to zero. Then Fv=v. The supported part is
similar to a stochastic matrix, so its real eigenvalues lie in [-1,1].
The two devices use the opposite terminal effects (I+F)/2 and (I-F)/2.
Given any observed transcript the lamp is fair in both. Without readings
the yes probabilities differ by G(L), proving the lower bound.

Memory and scope
----------------
Use a space of dimension 4 m_i^2 per pair, with m_i visible levels,
m_i purifying levels and two fresh qubits. Embed the preparation in the
blank ancillary sector. The decoder outputs one qubit with 2 m_i^2
environment levels, enough for all the private flags. Its specified
isometry on the input subspace extends to a unitary on the whole pair
space. Keep all flags. A final extra qubit suffices for the bit since
the isometry with branches sqrt(E) and sqrt(I-E) for either terminal
effect E also extends to a unitary. The total dimension before external
readout is at most 2 product_i (4 m_i^2). For the two four-level example
this is 8192. This is a sufficient count without optimization. The
unmeasured rank at each slot is exactly its prepared Schmidt rank.
There is no classical random choice of orientation in either device.
These are exact model statements, not an experiment or a certification
of the rank of a real device.
"""

from functools import reduce
from math import sqrt
import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=0, atol=3e-11)


def decode(spectrum):
    p = np.array(spectrum, dtype=float)
    m = len(p)
    assert m % 2 == 0 and min(p) >= 0
    check(p.sum(), 1)
    n = m*m
    psi = np.diag(np.sqrt(p)).reshape(-1)
    c = 0. if min(p) == 0 else m/sqrt(np.sum(1/p))
    if np.all(p == p[0]):
        c = 1.
    ell = (1+sqrt(1-c*c))/2
    s = np.sort(p)[m//2:].sum() if c else 1.
    assert ell >= s-2e-15
    T = np.zeros((2, 2*n, n))
    plus, minus = np.array([[1., 1.], [1., -1.]])/sqrt(2)
    if c == 0:
        T[0, :n, :] = np.eye(n)
        D = np.zeros((n, n))
    else:
        eta = np.diag(1/np.sqrt(p)).reshape(-1)*c/m
        D = np.outer(psi, eta)+np.outer(eta, psi)-c*np.eye(n)
        check(D@psi, eta)
        if c == 1:
            T[:, 0] = np.outer(plus, psi)
            base = psi[None, :]
        else:
            a, b = sqrt(ell), sqrt(1-ell)
            base = np.linalg.solve([[a, b], [b, a]], np.stack([psi, eta]))
            check(base@base.T, np.eye(2))
            T[:, 0, :] = base
        rest = np.linalg.qr(base.T, mode="complete")[0][:, len(base):].T
        for j, u in enumerate(rest):
            T[:, 1+2*j] = sqrt((1-c)/2)*np.outer(plus, u)
            T[:, 2+2*j] = sqrt((1+c)/2)*np.outer(minus, u)
    check(T[0].T@T[1]+T[1].T@T[0], D)
    check(T.reshape(4*n, n).T@T.reshape(4*n, n), np.eye(n))
    check(psi@D@psi, c)
    assert max(abs(np.linalg.eigvalsh(D))) <= 1+1e-12
    return m, psi, T, D, s, ell


def witness(w):
    F = np.zeros((len(w), len(w)))
    assert w[0] >= max(w)-1e-13
    if w[0] > .5:
        if w[0] < 1:
            F[0, 1:] = F[1:, 0] = np.sqrt(w[1:]/(1-w[0]))
    else:
        ends = np.cumsum(w)
        starts = ends-w
        for i, j in np.ndindex(F.shape):
            if w[i]*w[j] == 0:
                continue
            h = sum(max(0., min(ends[i], ends[j]+z)-max(starts[i], starts[j]+z))
                    for z in (-.5, .5))
            F[i, j] = h/sqrt(w[i]*w[j])
    check(F, F.T)
    check(np.diag(F), 0.)
    assert max(abs(np.linalg.eigvalsh(F))) <= 1+1e-11
    return F


def gap(x):
    return 1. if x <= .5 else 2*sqrt(max(0., x*(1-x)))


def experiment(inputs, rng):
    pairs = [decode(p) for p in inputs]
    S, L = np.prod([pair[-2:] for pair in pairs], axis=0)
    w = np.asarray(reduce(np.kron, [[pair[-1], 1-pair[-1]] for pair in pairs]))
    F = witness(w)
    pure = reduce(np.kron, [T@psi for _, psi, T, *_ in pairs])
    check(pure@pure.T, np.outer(np.sqrt(w), np.sqrt(w)))
    check(np.trace(F@pure@pure.T), gap(L))
    upper = gap(L) if sum(pair[-1] < 1 for pair in pairs) <= 1 else gap(S)
    assert gap(L) <= upper+1e-12
    for _ in range(30):
        # The second basis can depend on all prior branch indices.
        queue = [np.ones((1, 1), dtype=complex)]
        for m, psi, T, D, *_ in pairs:
            out = []
            for record in queue:
                U = np.linalg.qr(rng.normal(size=(m, m))+1j*rng.normal(size=(m, m)))[0]
                P = U[:, :m//2]@U[:, :m//2].conj().T
                for Q in (P, np.eye(m)-P):
                    signal = (Q@psi.reshape(m, m)).reshape(-1)
                    check(np.vdot(signal, D@signal), 0.)
                    v = T@signal
                    rho = v@v.conj().T
                    check(rho[0, 1], 0.)
                    out.append(np.kron(record, rho))
            queue = out
        check(sum(np.trace(rr) for rr in queue), 1.)
        for rr in queue:
            check(np.trace(F@rr), 0.)
    dim = 2*int(np.prod([4*m*m for m, *_ in pairs]))
    print(f"slots {len(inputs)}   dimension {dim:6d}   achieved {gap(L):.9f}"
          f"   product-pair upper {upper:.9f}")


if __name__ == "__main__":
    rng = np.random.default_rng(293)
    a = [1/3, 1/3, 1/6, 1/6]
    b = [.86, .14]
    c = [.4, .3, .2, .1]
    for inputs in ([a], [a, a], [b, b], [b, b, b], [c], [b, c],
                   [[.5, .5]], [[1/3, 1/3, 1/3, 0]]*2):
        experiment(inputs, rng)
