"""R289. When a reader can stop halfway

An exact restricted decision value
----------------------------------
Use the R288 one-contact problem on one qubit with P0=(I+Z)/2,
P1=(I+X)/2, angle pi/4 and circular calibration state (|0>+i|1>)/sqrt(2).
The output has a readable yes/no bit. It may carry other information.
For the upper bound the device class includes instruments that only
emit two known orthogonal flags and keep the rest. A single ordinary
channel slot is used, without a controlled bypass, a second call or
access to its environment. The device and reader start independently.
The reader always guesses, including after failure of a preparation.

Assume a fair bit, classical feedback, storage and the conjugations
Y and B=(Z-X)/sqrt(2). The reader can run its own postprocessing with
either synthetic output flag, retaining the unused signal, within its
resource budget. Conversely a deterministically prepared signal can be
used in the simple experiment below within that budget. This matters
if storing a qubit or supplying a flag costs a scarce resource.

Let beta be the supremum of Tr[(Z-X)rho] over unconditional signal
preparations available without the unknown device. Allow arbitrary
entanglement and feedback in the reader subject to the stated closure.
With mismatch ceiling sin(zeta)^2, 0 <= zeta <= pi/2, put

    b = min(zeta, pi/8),   d = cos(2b)-sin(2b).

Both the supremal worst-label guarantee and the equal-prior minimax
value are exactly 1/2 + d beta/4. This is a single-use result.

Proof of achievability. Write the actual yes effect for label j as
E_j=(t_j I + x_j X + y_j Y + z_j Z)/2. Its vector has length at most
one by 0 <= E_j <= I. Measuring the declared input question first
on the circular state gives equiprobable eigenstates. The mismatch
is (1-z_0)/2 or (1-x_1)/2. For zeta <= pi/8 the axial components are
at least cos(2b), so the crossed components are at most sin(2b).
For a preparation with contrast c >= 0, mixing it equally with its
B conjugate gives sigma=(I+c(Z-X)/2)/2. Send sigma or Y sigma Y at
random, using the sign s=+1 or -1 respectively. Guess 0 iff the
reported sign equals s, with yes positive. The chance to guess 0
is 1/2+c(z_j-x_j)/4 for either device. This cancels any bias t_j
and proves the claimed guarantee in the limit c -> beta. Guess fairly
when b=pi/8.

Proof of converse. Use classical flags for inward rotated projectors
E_0=(I+sin(2b)X+cos(2b)Z)/2 and E_1=(I+cos(2b)X+sin(2b)Z)/2.
These have calibration error sin(b)^2. The restriction applies to the
reader. At nonzero b the adverse device can need gates the reader lacks.
For any strategy keep its input A and memory M before the channel slot.
On M run the actual postprocessing with a synthetic flag x in {+,-}.
Let T[x,a] be the subnormalized state on A for guess a in {+,-},
where + guesses 0. All flags of the preprocessor may be included in M.
Ignoring the guess gives sum_a T[x,a]=rho_A for either x. Actual guess
probabilities on our adverse pair are

    Pr(a|j) = Tr(E_j T[+,a] + (I-E_j) T[-,a]).

This follows by measuring the flag generator on A and the postprocessor
on M in either order. The equal-prior success is 1/2 + d c/4 with
c=Tr[(Z-X)(T[+,+]-T[-,+])]. To prepare that contrast, choose x fairly
and run the synthetic experiment. Conjugate the retained A by Y iff
x and a differ. Y reverses Z-X, and summing over all x,a gives exactly
c using the common marginal identity. Thus c <= beta even with arbitrary
allowed ancillas. Worst-label success cannot exceed the equal-prior value.

For b < pi/8, full value requires a pure B-positive signal, in the
closure for a supremum. A guarantee within eta of full value yields a
deterministic signal with overlap probability >= 1-sqrt(2) eta/d with
that ray. Conversely that overlap suffices for the same guarantee.
No inference from success on an easier pair of devices is implied.

Two laboratories with the same common returns
---------------------------------------------
Use a charge-one doublet on every wire. The gates act inside the doublets
and can extend by identity outside the joint code sector. Both laboratories
preserve charge. One permits stabilizer states, Clifford gates, Pauli
readout, classical randomness and feedback on any finite number of wires.
It has B=Z H Z, circular states, reversible pointer gates

    V_A = (I+A)/2 tensor X + (I-A)/2 tensor I     for A=Z,X,

their echoes, and controlled sign. These gates are Clifford since V_Z
is a reversed-control-value CNOT and H conjugates Z to X. A pointer can
be erased coherently before it is copied outside the laboratory. The
other laboratory permits arbitrary qubit controls. For every common
word and its adjoint both give exactly the same matrices and ordinary
trace returns, satisfying the exchange law. On the signal W(P0 P1)=1/2.
Even the linear span of products of these questions is the full qubit
matrix algebra. The claim concerns common words, not identical operation
menus. Clifford closure is an operational restriction compatible with
the charge, not a consequence of that charge.

On each refined branch a pure stabilizer has a maximal commuting Pauli
stabilizer. A Pauli measurement is fixed or replaces one anticommuting
generator after making the others commute with the measured observable.
The marginal of a single qubit is therefore maximally mixed or a Pauli
eigenstate, since at most one local Pauli axis can have nonzero mean.
Classical mixtures preserve c <= 1, attained by |0>. Controlled S is
also unavailable. It would take |++> to (1,1,1,i)/2 with one-qubit
Bloch length 1/sqrt(2). A pure deterministic output would have to be
the same on every refined branch. Thus even coherent reversible readout
and echo leave a gap. At zero mismatch the two values are 3/4 and
(1+1/sqrt(2))/2. This does not preclude a perfect two-call protocol.

A sufficient extra physical ability
------------------------------------
The Clifford baseline itself can come from the displayed V_Z and V_X
on interchangeable wires, fresh blank and circular qubits, computational
readout and feedback. This uses the actual gates on nonblank pointers.
Prepare |-> by V_X on two blanks and accept pointer zero, probability
1/2. Retry before the experiment. Finite truncation with fallback has
failure 2^(-k) after k attempts and suffices for suprema. That |-> is a
reusable target for V_Z, giving -Z. A blank control on V_Z gives X and
one target X changes V_Z to CNOT. Put a fresh circular qubit on the
target of V_A and measure it in the computational basis. For P=(I+A)/2
the signal operators are (iP+I-P)/sqrt(2) and (P+i(I-P))/sqrt(2).
Applying A on outcome one makes the second proportional to the first.
These give quarter rotations about X and Z. Three in order Z,X,Z give
H up to a global phase, hence the Clifford generators. Truncate only
the preliminary offline attempts, before unknown-device use. A promise
about a blank-pointer instrument alone does not specify these actions.

Assume ideal Clifford controls and arbitrarily many independent repeats
of an available preparation, with arbitrarily large finite processing.
Then beta is either 1 or sqrt(2). Any c > 1 can be averaged by B then
conjugated by Z to give the state (I+a X+a Z)/2, a=c/2 > 1/2. Use
Reichardt's seven-qubit distillation step, https://arxiv.org/abs/quant-ph/0411036 .
Project seven copies onto the Steane code and decode. The pass probability
and new coordinate are

    p=(1+14a^4)/64,   a'=(7a^3+8a^7)/(1+14a^4).

Indeed its X and Z check supports independently run over the eight binary
simplex words of length seven. Distinct nonzero supports have size four
and meet in two places. Any mixed check contributes zero from a Y site.
For logical X, complement the X support. This leaves the terms a^7,
7 a^3 and 7 a^7, the last from equal nonempty X and Z supports. The
same holds for logical Z and the real state stays real. The gain has
numerator a(4a^2-1)(2a^2-1)(a^2-1), positive up to 1/sqrt(2). The
limit is the pure Hadamard direction. Undo Z. Every finite depth has
positive success probability with a finite tree of fresh inputs. Repeat
that tree a finite number of times and use |0> on all failures, making
the unconditional contrast arbitrarily close to sqrt(2). This existence
argument can be very costly. It grants neither exact finite preparation
nor independent repeats from a single unidentified history.

One extra readable effect E suffices when |Tr[E(Z-X)]| > 1. Read it on
half a Bell pair. The retained halves are E^T/2 and (I-E^T)/2 before
normalization. Apply Y on the latter, reversing the rule if needed.
This gives the stated absolute contrast unconditionally. For a rank-one
question the witness is 2|W(E P0)-W(E P1)|. Clifford axis choices may be
changed. For a pure qubit direction with sorted absolute coordinates
r >= s >= t, (r+s)^2=1-t^2+2rs > 1 whenever s > 0. Thus every extra
non-Pauli sharp direction suffices. See Reichardt's Corollary 1 for
the corresponding known universality result for pure preparations.

Alternatively assume one actual physical reader can be interrupted
reproducibly along a continuous pure trajectory on two accessible qubits
from |00> to |01>, as V_Z does at its endpoints. No Hamiltonian or
linear law for time is required. Somewhere the population p00 is 3/4
and another word j has p_j >= 1/12. Binary reversible row operations
send j to 10 and fix 00. Keep the first qubit if the second reads zero.
It is pure with z=(p00-p_j)/(p00+p_j) in [1/2,4/5], hence one transverse
component has magnitude >= sqrt((1-z^2)/2). Orient by a Clifford to get

    c >= z + sqrt((1-z^2)/2) >= 1/2 + sqrt(3/8) > 1

by concavity and evaluation at both ends. The pass chance is >= 5/6.
Use |0> on failure. A finite margin persists over a time neighborhood.
Thus the discrete gate restriction can fail if the observer can take
out an intermediate state. The same *population* path is insufficient.
For instance on the trajectory cos(t)|00>+sin(t)|01>, copy the pointer
to a hidden register after an interruption. This leaves precisely the
same populations and a mixture of computational states. The endpoint
gate may still be supplied intact when no interruption occurs. Purity
and access at the intermediate time are material premises.

One direct test uses a fixed unconditional candidate preparation on
fresh trials. Choose Z or X fairly with sign + or - respectively. Score
twice that sign times the observed eigenvalue. Its mean is c. For m
independent identically distributed trials the one-sided lower confidence
limit is the sample mean minus sqrt(8 log(1/alpha)/m) at error alpha by
Hoeffding. Fix the orientation and time before those trials or use fresh
validation data. A limit above 1 suffices under the operational premises.
No finite pass verifies independence, exact purity or unrestricted control.

Context. Clifford and magic-state resources are established by Bravyi
and Kitaev, https://arxiv.org/abs/quant-ph/0403025 . General resource
advantages over discrimination games are studied by Takagi et al.,
https://arxiv.org/abs/1809.01672 . For stabilizer-limited state
discrimination see Stratton et al., https://arxiv.org/abs/2607.27339 .
Here the object is a fixed pair of calibration promises for a channel
and the conversion between its guarantee and a preparation. No priority
claim. The checks below illustrate identities, not physical measurements.
"""

from math import cos, pi, sin, sqrt
import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
D = Z - X
B = D / sqrt(2)


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=2e-12, rtol=0)


def tr(a):
    v = np.trace(a)
    assert abs(v.imag) < 2e-12
    return v.real


def flags(b):
    s, c = sin(2*b), cos(2*b)
    return [(I+s*X+c*Z)/2, (I+c*X+s*Z)/2]


def score_pair(rho, effects):
    sigma = (rho+B@rho@B)/2
    check(sigma, (I+tr(D@rho)*D/2)/2)
    guess_zero = np.array([(tr(e@sigma)+tr((I-e)@Y@sigma@Y))/2
                           for e in effects])
    return np.array([guess_zero[0], 1-guess_zero[1]])


def extraction(rng, k, b):
    # M is the coefficient matrix of a bipartite pure state.
    M = rng.normal(size=(2, k))+1j*rng.normal(size=(2, k))
    M /= np.linalg.norm(M)
    T, post = {}, {}
    for x in (1, -1):
        V = rng.normal(size=(k, k))+1j*rng.normal(size=(k, k))
        V, _ = np.linalg.qr(V)
        post[x] = (V*rng.random(k))@V.conj().T
        T[x, 1] = M@post[x].T@M.conj().T
        T[x, -1] = M@(np.eye(k)-post[x]).T@M.conj().T
    tau = sum(t if x == a else Y@t@Y for (x, a), t in T.items())/2
    assert np.linalg.eigvalsh(tau)[0] >= -2e-12
    check(tr(tau), 1)
    v = M.reshape(-1)
    scores = []
    for e in flags(b):
        p = np.vdot(v, (np.kron(e, post[1])+np.kron(I-e, post[-1]))@v)
        check(p, tr(e@T[1, 1]+(I-e)@T[-1, 1]))
        scores.append(p.real)
    check((1+scores[0]-scores[1])/2,
          .5+(cos(2*b)-sin(2*b))*tr(D@tau)/4)
    retained = (e.T+Y@(I-e.T)@Y)/2
    check(tr(D@retained), tr(D@e))


def steane_check():
    # Direct compression of 128-dimensional states by the logical basis.
    code = [sum(((w & j).bit_count() % 2) << (j-1) for j in range(1, 8))
            for w in range(8)]
    V = np.zeros((128, 2))
    V[code, 0] = 1/sqrt(8)
    V[[127-j for j in code], 1] = 1/sqrt(8)
    for a in [0., .3, .5, .501, .56, .66, 1/sqrt(2)]:
        rho = (I+a*X+a*Z)/2
        copies = np.ones((1, 1))
        for _ in range(7):
            copies = np.kron(copies, rho)
        out = V.T@copies@V
        step = (7*a**3+8*a**7)/(1+14*a**4)
        check(tr(out), (1+14*a**4)/64)
        check(out/tr(out), (I+step*X+step*Z)/2)
        if .5 < a < 1/sqrt(2):
            assert step > a


def stopped_reader(rng):
    # Arbitrary phases and leakage over all three noninitial basis words.
    v = rng.normal(size=3)+1j*rng.normal(size=3)
    v /= 2*np.linalg.norm(v)
    pair = np.array([sqrt(.75), v[np.argmax(abs(v))]])
    prob = np.vdot(pair, pair).real
    rho = np.outer(pair, pair.conj())/prob
    c = tr(Z@rho)+max(abs(tr(X@rho)), abs(tr(Y@rho)))
    assert prob >= 5/6-2e-12 and c >= .5+sqrt(3/8)-2e-12


def main():
    rng = np.random.default_rng(289)
    rotations = []
    for axis in (Z, X):
        P = (I+axis)/2
        V = np.kron(P, X)+np.kron(I-P, I)
        check(V@V, np.eye(4))
        check(V[:, ::2][1::2], P)
        check(V[:, ::2][::2], I-P)
        injection = V@np.kron(I, np.array([[1], [1j]]))
        U = injection[::2]
        check(U, 1j*P+I-P)
        check(U.conj().T@U, I)
        check(axis@injection[1::2], -1j*U)
        rotations.append(U)
    U, T = rotations
    check(U@T@U, np.exp(5j*pi/4)*(Z+X)/sqrt(2))
    psi = np.array([[1, 1], [1, 1j]])/2
    reduced = psi@psi.conj().T
    check(sum(tr(A@reduced)**2 for A in (X, Y, Z)), .5)
    assert max(tr(D@(I+s*A)/2) for A in (X, Y, Z) for s in (1, -1)) == 1
    print("mismatch ceiling     stabilizer      unrestricted")
    for zeta in [0., pi/32, pi/16, pi/8, pi/4]:
        b = min(zeta, pi/8)
        e0, e1 = flags(b)
        check([(1-tr(Z@e0))/2, (1-tr(X@e1))/2], [sin(b)**2]*2)
        values = []
        for rho in [(I+Z)/2, (I+B)/2]:
            p = .5+tr(D@rho)*(cos(2*b)-sin(2*b))/4
            check(score_pair(rho, [e0, e1]), [p, p])
            values.append(p)
        print(f"{sin(zeta)**2:15.9f}    {values[0]:12.9f}      {values[1]:12.9f}")
    for i in range(250):
        extraction(rng, 1+i % 6, rng.uniform(0, pi/8))
        stopped_reader(rng)
    steane_check()
    print("Passed 250 synthetic replays, 250 stopped readers and 7 code compressions.")


if __name__ == "__main__":
    main()
