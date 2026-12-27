"""R279. What dual rails buy for the R278 Bell experiment.

Free model
----------
Each logical qubit is one spinless fermion in two modes. Use the ordered
occupation convention B before D. All relevant modes are degenerate for
H0 = energy times total number. Allow arbitrary one-particle rotations,
Slater determinant ancillas in separate modes, projective measurements
of single-mode occupation, classical randomness and feed-forward. An
occupation measurement may leave its eigenstate in place. We may refine
any discarded modes into measured ones. Assume finite protocols. This is
already more control than propagation along one given row guarantees.
Coherent control by another particle, or measuring a sum of occupations
without resolving which modes, is not included. A randomized unitary
with an independent classical label is not a Bell outcome record.

For a retained Bell outcome, require the instrument rho -> P_i rho P_i
on all logical inputs, including inputs entangled with a spectator. All
settings of R278 are local rotations of the same problem. Even testing
the complete output states on one faithful pure input of Schmidt rank
four against an inaccessible reference would specify every branch by
linearity. Testing just four scalar scores does not do this.

Free obstruction and sharp destructive frontier
-----------------------------------------------
In first quantization, every pure free branch takes decomposable wedges
to decomposable wedges or zero. Occupied-mode detection contracts with
that mode then reinserts it. Empty-mode detection projects each occupied
orbital on the orthogonal complement. A normalized Slater determinant
on four modes with two particles has squared overlap at most 1/2 with a
rail Bell vector. Indeed the Bell vector has one-particle density I/2,
and occupation of either orbital of the determinant bounds the overlap.
No nonzero exact nondemolition Bell branch can therefore be heralded.
Test a product input with nonzero target amplitude, then resolve all
spectator modes. A pure required output must be the same on every
successful refinement. Even conditional Bell fidelity on this input
is at most 1/2, counting leakage sectors as zero.

For destructive detection, refine every leaf to a full occupation record.
Reading that fixed leaf backward starts with a determinant, reverses
rotations, inserts the measured projections and contracts fixed ancillary
determinants. Thus its effect on the full six-dimensional two-particle
input space is a weighted Slater projector. Adaptivity changes the chosen
rotations on different leaves only. Write A for the sum of effects of
accepted leaves. For a uniform prior over four Bells the acceptance is
a = Tr(code A)/4. Success s, with abstentions counted zero, obeys

    s <= min(a, Tr(A)/8) <= min(a, a/2 + 1/4).

The last term uses A<=I and the two off-code dimensions. A balanced
mixing of matching rails separates both odd Bell labels, while each
even label remains paired with the other. Accept conclusive outcomes,
randomly thin them for a<=1/2, or accept the needed fraction of ambiguous
ones and guess for a>1/2. A random Pauli and label correction can equalize
the rates across labels. Thus 1/2 unambiguous success and 3/4 forced-guess
accuracy are sharp. A chosen single Bell projector can be measured exactly
by destructive detection after relabeling. The beam splitter uses degeneracy
between B and D as well as within each logical pair.

Even a fixed independent non-Slater ancilla cannot give a deterministic
complete classical label with just passive rotations and single-mode
readings. At the first measured mode f the effect compressed to the code
is cI + |f_B><f_B| tensor I + I tensor |f_D><f_D|, with f_B,f_D the
projections on the transported qubit planes. Definite occupations of
those planes kill all cross terms. Perfect eventual discrimination implies
the prefix effect is Bell diagonal by positivity and refinement of the
four rank-one projectors. Its four Bell diagonal entries are equal by
maximal entanglement, so it must be scalar. A rank-one local term cannot
be scalar on a qubit unless zero. Hence f has no support on either plane.
The measurement only updates the independent ancilla. Induction makes
the entire transcript independent of the label. This argument does not
extend the quantitative Slater frontier to non-Slater resources.

Exact extra gate count
----------------------
Count one arbitrary pair phase exp(i theta n_f n_g) on orthogonal modes
as one extra gate, counting the worst branch. This is a quartic interaction.
Number-conserving terms
of degree below four are constant or quadratic. A pi phase on the two
logical one rails gives controlled Z. Local Hadamards give controlled X.
One such gate is necessary and sufficient to undo the Bell preparation
and read the label destructively. With a classical retained label and
undisturbed eigenstates, undo preparation, read the occupations, and
reapply the preparation. Exactly two pair phases suffice.

Here is necessity of two, with Slater ancillas. For a pure fixed-number
state with one-particle density G define E = tr[G(I-G)].
Rotations preserve E. It cannot increase on average in
single-mode measurements. Write p for occupation probability, A and B
for the one-particle densities on the other modes conditional on occupied
and empty, and v for the off-diagonal column of G. The loss in mean E is

    p(1-p)(1 + ||A-B||_F^2) - 2||v||^2.

For v nonzero put u=v/||v||, a=u*Au, b=u*Bu. Cauchy-Schwarz on the
transition from (empty,occupied) to (occupied,empty) in the measured
and u modes gives ||v||^2 <= p(1-p)(1-a)b. The loss is nonnegative
since 1+(a-b)^2-2(1-a)b = a^2+(1-b)^2.

A phase on two modes leaves both diagonal blocks of G invariant, including
its 2 by 2 block L there. Only the off-block V can change. Since 0<=G<=I,
VV*<=L-L^2, so the possible gain in E is at most 2||V||_F^2 <= 1, with
equality requiring L=I/2. Every product input starts with E=0 and every
refined successful Bell output has E>=1 because its pure two-particle
factor already contributes one. Before a sole phase, the prefix argument
above implies all readings have only touched the ancilla. Hence on each
nonzero prefix the same phase must yield equality for every product input.
For either interacting mode f the diagonal of L would have to satisfy

    constant + |<f,b>|^2 + |<f,d>|^2 = 1/2

for independently variable unit vectors b,d in the two transported qubit
planes. Thus f is orthogonal to both planes. The phase would only prepare
an independent ancilla. The deterministic label obstruction still applies.
This proves the claimed minimum for a classical nondemolition record.

For a coherent record in two more dual rails, copying both label bits with
two controlled X gates between undo and redo uses four pair phases. Two
do not suffice in that model. On product Pauli eigenvectors of distinct
axes in the local Bell frame all four probabilities are equal. The coherent
output then has E=2, from the two signal and two pointer qubits. Both
phases would have to saturate the bound. The displayed diagonal condition
on those products alone still forces zero signal overlap, by flipping the
Pauli eigenvalue on each of three axes while fixing a perpendicular one.
The first gate then acts on ancillary modes alone, so the argument repeats
for the second. We make no optimality claim between three and four.

Omitting the outcome
--------------------
Each Bell dephasing channel in R278 is also a uniform classical mixture of
four correlated local Paulis, rotated into that setting. These are passive
in the rails and the channel identity holds even with a reference. With
the destructive single-projector readout above this can reproduce the
scores for given preparations and decoders without a faithful early
record. It does not supply the required instrument. This calculation
does not furnish the source, decoder, phase gates or clocks on a real web.
All constructions conserve H0. Their timed controls are additional inputs.
"""
import os
for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import combinations, product
import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=2.e-12)


I = np.eye(2, dtype=complex)
X = I[::-1]
Z = np.diag([1., -1.])
Y = -1j*Z@X
H = (X+Z)/np.sqrt(2)
pauli = [I, X, Y, Z]
cycle = (I-1j*(X+Y+Z))/2
CX = np.eye(4)[[0, 1, 3, 2]]
bell = CX @ np.kron(H, I)


def frames():
    # Local changes of frame in R278, including conjugation on B.
    t = (1+np.sqrt(5))/2
    g = np.cos(np.pi/5)*I-1j*np.sin(np.pi/5)*(Y+t*Z)/np.sqrt(t+2)
    for u in [I]+[p@g for p in pauli]:
        for step in [I, cycle, cycle.conj().T]:
            yield u.conj(), u@step


def occ(n, k):
    return list(combinations(range(n), k))


def wedge(U, k):
    # Number-sector representation with the fermionic exchange signs.
    a = np.array(occ(len(U), k))
    return np.linalg.det(U[a[:, None, :, None], a[None, :, None, :]])


def embed(q):
    levels = occ(2*q, q)
    ids = [levels.index(tuple(2*i+b for i, b in enumerate(bits)))
           for bits in product(range(2), repeat=q)]
    return np.eye(len(levels))[:, ids]


def local(*U):
    q = len(U)
    return wedge(sum(np.kron(np.diag(np.eye(q)[j]), u)
                     for j, u in enumerate(U)), q)


def phase(q, i, j):
    return np.diag([1-2*int(2*i+1 in s and 2*j+1 in s)
                    for s in occ(2*q, q)])


def check_detector(A, target):
    # Full detector on two particles. Check Slater minors on every leaf.
    close(A.conj().T@A, np.eye(6))
    a, b, c, d, e, f = A.T
    close(a*f-b*e+c*d, 0.)
    probs = abs(A@target)**2
    mass = np.sum(abs(A)**2, axis=1)
    assert np.max(2*probs.max(axis=1)-mass) < 1.e-11
    assert probs.max(axis=1).sum()/4 <= .75+1.e-11
    return probs


def test_settings():
    rail, pointer = embed(2), embed(4)
    split = wedge(np.kron(H, I), 2)
    turn = local(I, H)
    prep = turn@phase(2, 0, 1)@turn@local(H, I)
    close(prep@rail, rail@bell)
    hp = local(I, I, H, H)
    copy = hp@phase(4, 0, 2)@phase(4, 1, 3)@hp
    blank = pointer[:, ::4]
    stored = copy@blank
    close(stored, pointer[:, ::5])
    settings = 0
    for left, right in frames():
        settings += 1
        R = np.kron(left, right)
        target = rail@R@bell
        gate = local(left, right)@prep
        close(gate@rail, target)
        A = split@local(left, right).conj().T
        probs = check_detector(A, target)
        close(probs.max(axis=1).sum()/4, .75)
        distinct = (probs > 1.e-10).sum(axis=1) == 1
        close(probs[distinct].sum()/4, .5)
        for accept in np.linspace(0, 1, 11):
            take = np.where(distinct, min(1., 2*accept), max(0., 2*accept-1))
            close(take@probs.sum(axis=1)/4, accept)
            close(take@probs.max(axis=1)/4, min(accept, .25+accept/2))
        # Move the target Bell to an odd label for an exact binary readout.
        test = split@local(I, X)@local(left, right).conj().T
        hits = abs(test@target[:, 0]) > 1.e-10
        response = test[hits]@rail
        projectors = [np.outer(v, v.conj()) for v in (R@bell).T]
        close(response.conj().T@response, projectors[0])
        # The classical measurement keeps one occupied rail per qubit.
        dephase = np.zeros((16, 16), complex)
        for b, P in zip(rail.T, projectors):
            branch = gate@np.outer(b, b)@gate.conj().T@rail
            close(branch, rail@P)
            dephase += np.kron(P.conj(), P)
        # Coherent four-phase circuit on four dual rails.
        basis = rail.T@gate@rail
        Q = pointer@np.kron(basis, np.eye(4))@pointer.T
        actual = Q@copy@Q.conj().T@blank
        ideal = pointer@sum(np.kron(P, np.eye(4)[:, j:j+1])
                            for j, P in enumerate(projectors))
        close(actual, ideal)
        uniform = R@np.kron(I[:, 0], H[:, 0])
        close(entropy(actual@uniform, annihilation(8, 4)), 2.)
        random_turn = np.zeros_like(dephase)
        for p in pauli:
            U = local(left@p.conj()@left.conj().T, right@p@right.conj().T)
            u = rail.T@U@rail
            random_turn += np.kron(u.conj(), u)/4
        close(dephase, random_turn)
    assert settings == 15
    print("15 settings. Optimal destructive acceptance curve checked at 11 points each.")
    print("15 binary tests, 60 retained branches, 15 coherent copies and 15 twirls matched.")


def annihilation(n, k):
    before, after = occ(n, k), occ(n, k-1)
    A = np.zeros((n, len(after), len(before)))
    for j, s in enumerate(before):
        for i, f in enumerate(s):
            A[f, after.index(s[:i]+s[i+1:]), j] = (-1)**i
    return A


def entropy(z, A):
    v = A@z
    G = v@v.conj().T
    return (np.trace(G)-np.vdot(G, G)).real


def random_checks():
    rng = np.random.default_rng(279)

    def passive():
        U = np.linalg.qr(rng.normal(size=(6, 6))+1j*rng.normal(size=(6, 6)))[0]
        return wedge(U, 3)

    levels = occ(6, 3)
    # One extra occupied mode and one empty mode. Measure once, adapt,
    # then read all occupations. Test effects on the full input sector.
    cols = [levels.index(q+(4,)) for q in occ(4, 2)]
    flag = np.array([0 in q for q in levels])
    A = annihilation(6, 3)
    for _ in range(80):
        start = passive()[:, cols]
        leaves = np.vstack([passive()@(start*f[:, None]) for f in [flag, ~flag]])
        check_detector(leaves, embed(2)@bell)
        z = rng.normal(size=20)+1j*rng.normal(size=20)
        z /= np.linalg.norm(z)
        e = entropy(z, A)
        after = 0.
        for f in [flag, ~flag]:
            h = np.linalg.norm(z*f)
            after += h*h*entropy(z*f/h, A)
        assert after <= e+1.e-11
        theta = rng.uniform(0, 2*np.pi)
        u = np.exp(1j*theta*np.array([0 in q and 1 in q for q in levels]))
        assert entropy(u*z, A) <= e+1+1.e-11
    plus = embed(2)@np.full(4, .5)
    close(entropy(plus, annihilation(4, 2)), 0.)
    close(entropy(phase(2, 0, 1)@plus, annihilation(4, 2)), 1.)
    print("80 adaptive Slater detectors and 80 covariance checks passed. Phase gain 1 attained.")


if __name__ == "__main__":
    test_settings()
    random_checks()
