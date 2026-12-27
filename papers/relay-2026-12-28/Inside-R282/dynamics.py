"""R282. How much path information can a finite reader keep?

This is a prescribed finite source. All couplings below preserve particle
number and the stated additive energy. The preparation, interactions, read
time and access to selected modes are assumptions. No observation in nature
or unrestricted Gaussianity claim follows from these examples.

1. A simultaneous interaction
-----------------------------
Use the two-fermion source in R281 Four, labeling its inputs j=0,1,2 in
order P1 H, P2 H, P3 H. Its low modes P1 P2 P3 A0 A1 have energy 1,
and H B0 B1 have energy 3. The three target vectors y_j are

  P1 H/2 + A0 B0/2 + A0 H/sqrt(2)
  P2 H/2 + (A0 B1 + A1 B0)/2 + A1 H/2
  A1 B1/2 + sqrt(3) P3 B0/2.

Write v_j for y_j with its input component removed and renormalized.
G = i sum_j angle_j (|v_j><s_j| - |s_j><v_j|), with angles pi/3,
pi/3, pi/2, sends s_j to y_j at unit time under exp(-iG). Each matrix
unit on the two-particle sector lifts to a two-body fermion term.

The entire jth transition has the same additive charge j under

  J = n_P2 + 2 n_P3 + n_A1 + n_B1.

Thus [G,J]=0 even for the full quartic lift. Use any finite number of
independent marker registers. Each has one fermion in three degenerate
modes of energy 2. Set K=(2 pi/3)(n_2 - n_1) on one register. The fixed
Hamiltonian G + J sum_l K_l in the free interaction frame uses only
two-body terms and needs no switch between emission and recording.
Initialize register l in the real superposition with amplitudes
sqrt((1+2g_l)/3), sqrt((1-g_l)/3), sqrt((1-g_l)/3), with 0<=g_l<=1.
For omega=exp(2 pi i/3), its output m_j gains phases omega^(k j) on
mode k. Distinct path overlaps are g_l. At unit time the three full
source outputs are exactly y_j tensor product_l m_j^(l). No external
preparation label is supplied. Even the residual alternatives carry
the marker. AB rates and basis rays are unchanged.

On AB the orthogonal normalized rays are |00>, (|01>+|10>)/sqrt(2),
|11>. The reduced path channel preserves populations and multiplies
off-diagonals by g=product_l g_l. On the R281 equal sum the AB probability
is 1/3 and fidelity with ++ given AB is (3+5g)/8. The unconditional wrong
probability on that setting is 5(1-g)/24. These are directly measurable
without access to a coherent reference.

2. A sharp reading and recovery tradeoff
----------------------------------------
Use equal prior probabilities on the three paths *conditional on AB*.
The required basis launch probabilities are (2,1,2)/5 because the AB
efficiencies are (1/4,1/2,1/4). With an untouched orthogonal reference
label on each path and square roots of these launch probabilities,
conditioning on AB gives a maximally entangled three-path input to the
marker channel. The AB rate in this calibration is 3/10. These weights
are different from the R281 equal-sum trial. The reference tests the
whole coherent channel, not just one input that might be re-prepared.

Let f be the product of accessible marker overlaps and h the product
of inaccessible overlaps. An empty product is one. A classical guess k
has success P = sum_i p(k=i|i)/3. Let F be the recovered path-reference
fidelity with the initial maximally entangled state. All results count,
including failures. Recovery has no access to the reference, hidden
markers or a classical preparation label. For 1/3<=P<=1 define

  D(P) = sqrt(2 P(1-P)) + (1-P)/2.
  Pmax(f) = (sqrt(1+2f)+2 sqrt(1-f))^2 / 9.

If the guess comes from accessible markers alone, P <= Pmax(f).
Even allowing joint actions on accessible markers and the path, one has

  F <= (1 + 2 h D(P))/3.

With a marker-only reader and conditional path corrections this bound is
attained at every P in [1/3,Pmax(f)]. The corrected channel at equality
is uniform dephasing with visibility h D(P). Reading the path itself
removes the Pmax(f) restriction. The F inequality still holds.

Proof. For a fixed guess distribution write

  B = sum_{i<j,k} sqrt(p(k|i) p(k|j)) / 3.

For each k let c be the probability p(k|k) and w the sum of the two
wrong probabilities in that row. The three terms there sum to at most
sqrt(2 c w) + w/2 by Cauchy-Schwarz and arithmetic-geometric mean.
Sum and apply Cauchy-Schwarz once more to obtain B <= D(P).
For marker-only readings insert the resolving effects into the inner
product of two accessible marker states. Their overlap f is bounded
above by the sum over k of the geometric means of their probabilities.
Hence f<=B<=D(P), giving the inverse Pmax on the decreasing interval.

Absorb the accessible marker isometry and any recovery into Kraus maps
M_kr from the three-path space, with k the guess and r an unread index.
The hidden marker acts first as dephasing with overlap h, since only
the initial basis label determines its state. Put z_kri=<i|M_kr|i>.
Then 9 F is the sum of |z_kri|^2 plus h times all cross terms
conj(z_kri) z_krj with i!=j and matching k,r. Since sum_r |z_kri|^2
is at most p(k|i), Cauchy-Schwarz bounds the diagonal by 3 and the
cross sum by 6 B. This gives the result for arbitrary deterministic
operations, including operations leaking out of the target subspace.

Attainment. Let A_ki be sqrt(P) on the diagonal and sqrt((1-P)/2)
elsewhere. Its columns have Gram diagonal one, off-diagonal D(P).
Set e=f/D(P) (use e=1 if both vanish), and let m_i(e) be a marker
column as in part 1. Map accessible marker column i to the nine-mode
one-particle vector with amplitudes A_ki m_i(e)_l on outcomes (k,l).
The Gram still has off-diagonal f, so the map extends to an isometry.
Read occupations. Store k and use l to correct the path by
exp(-2 pi i l J/3), a one-body rotation. The l probabilities do not
depend on i. The remaining overlaps are h D(P), as claimed.

With several accessible markers first combine them two at a time. Map
m_i(a) tensor m_i(b) to m_i(ab) tensor |0>. Equal Grams give a unitary
on the one-particle-per-register subspace. Its Hermitian logarithm lifts
to a sum of number-conserving two-body matrix units between the degenerate
registers. Thus r accessible markers need at most r-1 such controlled
pair operations, then a one-particle rotation with six additional vacant
ports. This assumes collective access. It does not give a local protocol
for distant readers. For f<1 the three marker columns are independent,
so their coherent compression to a single pure register needs dimension
at least three. At f=1 an independent random guess suffices.

3. Reading, erasure and selection are distinct
-----------------------------------------------
At P=Pmax(f) a Fourier readout of the compressed register already attains
the optimum. At P=1/3 directly reading the phase modes and correcting
restores visibility h. Ignoring the result or resetting just the marker
cannot change the reduced path state. A previous unread copy contributes
to h even if a local pointer is reset. If any orthogonal hidden record
survives, h=0. Perfect deterministic recovery requires h=1 and P=1/3.
These statements concern recovery on the unknown path space.

For h=1, a retained optimal label has diagonal branch A_k. A heralded
exact reversal can instead succeed with probability 3(1-P)/2. For each
successful Kraus operator L, L A_k must be scalar times identity since a
perfect conditional channel has rank-one Choi support. Thus the total
success weight on k is at most the smallest squared entry (1-P)/2.
Attain it by diagonal attenuation sqrt((1-P)/2) A_k^{-1} for P<1,
or zero for P=1. On success the retained k is independent of the input.
This sacrifices events and is not the all-start recovery guarantee.

Using the separate R282 uniform-overlap Gaussian threshold g=1/2, the
attaining channel exceeds threshold exactly when h D(P)>1/2. With all
records accessible this means P<8/9. If h<=1/2 even forgetting every
accessible label cannot restore F above 2/3. For n identical markers
with overlap .8 and r accessible, maximal restored visibility is
.8^(n-r). Six such markers require access to at least three to exceed
threshold. The Gaussian comparison presumes the calibrated uniform
channel. The fidelity inequality itself applies more generally and
does not classify an arbitrary intervention as Gaussian.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import combinations
import numpy as np

I = np.eye(3)
ones = np.ones((3, 3))
omega = np.exp(2j*np.pi/3)
fourier = omega**np.outer(np.arange(3), np.arange(3))/np.sqrt(3)


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=2.e-10)


def gram(g):
    return (1-g)*I + g*ones


def marker(g):
    return np.sqrt([1+2*g, 1-g, 1-g])[:, None]*fourier


def guess(f):
    return (np.sqrt(1+2*f)+2*np.sqrt(1-f))**2/9


def visibility(P):
    return np.sqrt(2*P*(1-P)) + (1-P)/2


def amplitudes(P):
    return np.sqrt(P)*I+np.sqrt((1-P)/2)*(ones-I)


def source_test():
    # Direct simulation on the full 11-mode three-particle sector, 165 kets.
    P1, P2, P3, A0, A1, H, B0, B1, R0, R1, R2 = range(11)
    words = list(combinations(range(11), 3))
    rank = {w: j for j, w in enumerate(words)}
    occ = np.array([[int(j in w) for j in range(11)] for w in words])
    energy = occ @ ([1]*5+[3]*3+[2]*3)
    charge = occ @ [0, 1, 2, 0, 1, 0, 0, 1, 0, 0, 0]
    read = 2*np.pi/3*(occ[:, R2]-occ[:, R1])
    def matrix_unit(out, inp):
        op = np.zeros((len(words),)*2)
        for col, w in enumerate(words):
            vec, sign = list(w), 1
            if not set(inp).issubset(vec):
                continue
            for q in inp:
                sign *= (-1)**vec.index(q)
                vec.remove(q)
            if set(out).intersection(vec):
                continue
            for q in out[::-1]:
                sign *= (-1)**sum(x < q for x in vec)
                vec = sorted(vec+[q])
            op[rank[tuple(vec)], col] = sign
        return op
    start = [(P1,H), (P2,H), (P3,H)]
    out = [[((A0,B0), .5), ((A0,H), 1/np.sqrt(2))],
           [((A0,B1), .5), ((A1,B0), .5), ((A1,H), .5)],
           [((A1,B1), .5), ((P3,B0), np.sqrt(3)/2)]]
    G = np.zeros((len(words),)*2, complex)
    inputs = np.zeros((len(words), 3, 3))
    expected = np.zeros_like(inputs)
    for j, angle in enumerate([np.pi/3, np.pi/3, np.pi/2]):
        for z in range(3):
            r = rank[start[j]+(R0+z,)]
            inputs[r, j, z] = 1.
            expected[r, j, z] = np.cos(angle)
            for pair, amplitude in out[j]:
                expected[rank[pair+(R0+z,)], j, z] = amplitude
        for pair, amplitude in out[j]:
            v = matrix_unit(pair, start[j])
            G += 1j*angle*amplitude/np.sin(angle)*(v-v.T)
    close(G*(energy[:, None]-energy[None, :]), 0.)
    close(G*(charge[:, None]-charge[None, :]), 0.)
    close(G*(read[:, None]-read[None, :]), 0.)
    values, basis = np.linalg.eigh(G+np.diag(charge*read))
    U = (basis*np.exp(-1j*values)) @ basis.conj().T
    ab = [rank[(a,b,r)] for a in [A0,A1] for b in [B0,B1] for r in [R0,R1,R2]]
    rays = np.array([[1,0,0], [0,1/np.sqrt(2),0], [0,1/np.sqrt(2),0], [0,0,1]])
    for g in [0., .25, .5, .8, 1.]:
        actual = U @ (inputs @ marker(g)[:, 0])
        close(actual, np.einsum("xij,ji->xi", expected, marker(g)))
        C = actual[ab].reshape(4, 3, 3)
        close(np.sum(abs(C)**2, axis=(0, 1)), [.25, .5, .25])
        same = C @ np.full(3, 1/np.sqrt(3))
        close(np.linalg.norm(same)**2, 1/3)
        close(np.linalg.norm(np.full(4, .5) @ same)**2, (3+5*g)/24)
        ref = C*np.sqrt([.4, .2, .4])
        close(np.linalg.norm(ref)**2, .3)
        paths = np.einsum("xi,xrj->ijr", rays, ref)/np.sqrt(.3)
        close(np.einsum("iir,jjr->ij", paths, paths.conj()), gram(g)/3)
        # Conditioning on k without a phase correction and then summing is
        # exactly the same reduced state as tracing out the meter.
        raw = sum(np.outer(C[:, k, :].ravel(), C[:, k, :].ravel().conj())
                  for k in range(3))
        rotated = np.einsum("kr,xri->xki", fourier.conj().T, C)
        close(raw, sum(np.outer(x.ravel(), x.ravel().conj()) for x in rotated.transpose(1,0,2)))
        for k in range(3):
            corrected = (omega**(-k*charge))[:, None]*actual
            select = np.flatnonzero(inputs[:, :, k].sum(axis=1))
            close(energy[select], 6)
            close(corrected[occ[:, R0+k] == 1],
                  expected[:, :, k][occ[:, R0+k] == 1]*marker(g)[k, 0])
    print("165-state Hamiltonian. Five marker preparations matched all three source columns.")


def joint(A, B):
    return np.einsum("ij,kj->ikj", A, B).reshape(-1, 3)


def unitary_between(A, B):
    close(A.conj().T @ A, B.conj().T @ B)
    u, _, vh = np.linalg.svd(B @ A.conj().T)
    U = u @ vh
    close(U @ A, B)
    close(U.conj().T @ U, np.eye(len(A)))
    return U


def frontier():
    blank = np.tile(I[:, :1], (1, 3))
    for a in [0., .3, .8, 1.]:
        for b in [0., .5, .8, 1.]:
            unitary_between(joint(marker(a), marker(b)), joint(marker(a*b), blank))
    count = 0
    for f in [0., .2, .5, .8, 1.]:
        best = guess(f)
        close(fourier.conj().T @ marker(f), amplitudes(best))
        close(visibility(best), f)
        if best < 1.:
            A = amplitudes(best)
            for row in A:
                restore = np.diag(np.sqrt((1-best)/2)/row)
                assert np.linalg.norm(restore, 2) <= 1.+1.e-10
                close(restore @ np.diag(row), np.sqrt((1-best)/2)*I)
        for P in np.linspace(1/3, best, 7):
            d = visibility(P)
            e = f/d if d else 1.
            target = joint(amplitudes(P), marker(min(1., e)))
            start = joint(blank, marker(f))
            U = unitary_between(start, target)
            readout = (U @ start).reshape(3, 3, 3)
            close(np.mean([np.linalg.norm(readout[j, :, j])**2 for j in range(3)]), P)
            corrected = readout * omega**(-np.outer(np.arange(3), np.arange(3)))
            for h in [0., .5, .8, 1.]:
                environment = joint(corrected.reshape(9, 3), marker(h))
                rho = environment.T @ environment.conj()/3
                close(rho, gram(h*d)/3)
                close(rho.sum()/3, (1+2*h*d)/3)
                count += 1
    print(f"16 two-register compressions and {count} attaining instruments matched.")
    print("Overlap   best guess   retained F   exact reversal after best guess, no hidden copy")
    for g in [0., .25, .5, .8, 1.]:
        P = guess(g)
        print(f"{g:7.2f}   {P:.8f}   {(1+2*g)/3:.8f}   {1.5*(1-P):.8f}")
    print("Six markers with overlap 0.8. Erase accessible records with phase feedback.")
    print("Accessible    residual overlap    best F")
    for r in range(7):
        h = .8**(6-r)
        assert (h > .5) == (r >= 3)
        print(f"{r:10d}    {h:.8f}          {(1+2*h)/3:.8f}")


def arbitrary_recovery():
    rng = np.random.default_rng(282)
    for _ in range(100):
        h = rng.random()
        z = rng.normal(size=(18,3))+1j*rng.normal(size=(18,3))
        V = np.linalg.qr(z)[0].reshape(3,2,3,3)
        prob = np.sum(abs(V)**2, axis=(1, 2))
        P = np.trace(prob)/3
        mat = np.einsum("krii,si->krs", V, marker(h))
        F = np.linalg.norm(mat)**2/9
        assert F <= (1+2*h*visibility(P))/3 + 1.e-12
    print("100 arbitrary joint recovery channels obeyed the reference bound.")


if __name__ == "__main__":
    source_test()
    frontier()
    arbitrary_recovery()
