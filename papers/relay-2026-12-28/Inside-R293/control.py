"""R293. Paying for an optimal private qubit reader in a finite controller.

Operational task
----------------
At each of L contacts a fresh qubit arrives. Perform a private binary
rank-one Lueders measurement and return the same qubit. Settings may
depend on earlier outcomes and private classical choices. The device
can keep all returns. For a small family of tests it sends a product
of pure qubits and at the end asks if EVERY return passes the projector
onto its input ray. No readout would pass with certainty. Require
pass probability at least (2/3)^L for every test in the family below.
This requirement follows from attaining the Rank paper's uniform
lamp lower bound for k=1. We study faithful implementations of this
reading procedure, not arbitrary ways of estimating an unknown number.
Coherent bypass of a compulsory measurement would change the problem.

The finite tests force the product of the optimal averaged channels,
even for classically adaptive settings. Count a pure controller, initially
independent, with no discarded system, incoming randomness, or uncounted
purification. Its private dimension after L contacts must be at least

     4^L          for the averaged channel alone,
     6*4^(L-1)    for a readable current setting and answer,
     6^L          for permanent records of all prechosen settings and answers.

All three bounds are attained in their stated models. In the middle
case, the latest setting and answer must realize their joint instrument
on arbitrary inputs. Only earlier records that have never been copied
out may undergo coherent compression. No durable history is promised
in that case. The third case fixes the random schedule before the
inputs arrive. Its proof does not charge that same cost to arbitrary
adaptive schedules.

Adding a distinct, reusable L-phase clock with equal private dimension
under each reading multiplies these dimensions by L. Include a further
factor two for the active qubit port. This counts the controller and
port, not the source or the registers returned to it. The phase factor
is exact under this clock requirement. It is not a proof that an
external phase reading is always necessary. We price a fixed discrete
unitary tick, with no range, bandwidth or continuous-generator promise.

The finite probe family
-----------------------
Use Bloch vectors v on the six signed coordinate axes and eight cube
vertices (signs divided by sqrt(3)). Weight the axes together by 2/5
and vertices by 3/5, uniformly inside each group. The second moment
is I/3. Odd coordinate products vanish. Fourth moments are 1/5 on a
single coordinate and 1/15 on two squared distinct coordinates.

Take independent choices from these fourteen rays at each slot. For
a policy history write x_i for the signed Bloch vector of the projector
actually selected by the outcome, and use as history weights the
probabilities on independent maximally mixed inputs. Thus each fixed
setting gives its two signs equal probability on this reference. Full
history probabilities include the setting policy. If f_x(v)=(1+x.v)^2/2,
the probability that all returns pass for the specified product input is

    F(v_1,...,v_L) = E_history product_i f_{x_i}(v_i).

Indeed the outcome and the subsequent pass each have probability
(1+x.v)/2, giving their product divided by the reference outcome mass 1/2.
For every x, E_v f_x(v)=2/3. Therefore the average of F across the
finite tests is always (2/3)^L. Uniform success forces equality at
every one of the 14^L settings. Uniform independent Pauli bases attain it.

Why the entire channel is forced
--------------------------------
Use normalized Choi states, obtained with independent normalized Bell
inputs. In the orthonormal vectorized Pauli basis the pure normalized
Choi state for one selected projector has matrix

    C(x) = [1,x]^T [1,x]/2.

The product-channel Choi state J of the process with records ignored
is the history expectation of the tensor product of the C(x_i). This
parallel-input description stores exactly the ordered input-output
coefficients of the causal instrument. Define a four-by-four kernel
by its scalar, mixed, and spatial blocks

    K_00=3/4,  K_0j=K_j0=3 v_j/2,
    K_spatial=I/4+(15/2)(v v^T - I/3).

The finite moments above give E_v f_x(v) K(v)=C(x). Thus

    J = E_v F(v) tensor_i K(v_i).

Constant F forces J=Omega^tensor L, Omega=diag(1/2,1/6,1/6,1/6).
This reconstructs the full averaged channel from just the pass tests.
The test states are product states. Entangled inputs are used as a
mathematical rank witness, not a premise of the operational test.
For a finite-error variant, ||K|| <= 3+3 sqrt(13)/4 < 6 by its
two-dimensional block along v and two transverse eigenvalues -9/4.
If every F is at least (2/3)^L-epsilon, its average absolute deviation
is at most 2 epsilon. Hence ||J-Omega^tensor L|| <= 2 epsilon 6^L.
For epsilon < 1/(2*36^L) this still forces full rank.

Counting the room
-----------------
For a pure implementation feed Bell halves and retain all references.
The controller purifies J. Schmidt rank gives the 4^L bound directly.
One four-level blank per contact suffices for just the averaged action
by the Kraus operators I/sqrt(2), X/sqrt(6), Y/sqrt(6), Z/sqrt(6).
This first implementation alone need not produce any measurement label.

For a sharp current record take the last slot. Let a range over its
distinguishable settings. A continuous exact sharp label would require
infinite dimension. Define Z_a as the subnormalized prefix Choi mixture
for histories selecting a, before learning the sign. The terminal pair
of record blocks has Choi matrices

    (1/2) Z_a tensor C(+a),    (1/2) Z_a tensor C(-a).

The weights are fair on the last Bell half regardless of the prefix.
Orthogonal record subspaces must separately purify these blocks. Their
total dimension is at least 2 sum_a rank Z_a. Project J onto the last
traceless Pauli subspace. Its rank there is 3*4^(L-1), whereas the
contribution of each a is Z_a tensor (a a^T)/2, of rank rank Z_a.
Rank subadditivity proves the current-record bound. This uses the
actual labeled instrument, not an arbitrary label attached afterwards.

For a prechosen random schedule retaining the complete history, project
onto the traceless subspace of every factor. Its rank is 3^L. Each
schedule contributes rank one because its two signs give the same
projected direction at every step. At least 3^L schedules are required.
Each has 2^L nonzero outcome strings on the Bell inputs. All must
have orthogonal record spaces. Distinct Pauli schedules with independent
uniform settings and the usual binary records attain the bound. The
schedules can be prepared coherently before any test and left untouched.

A single autonomous tick attaining the middle bound
---------------------------------------------------
Use a head with six basis labels (Pauli axis a, sign s) and L-1 blank
four-level cells. Starting in head label zero, a fixed unitary implements

    |psi> -> sum_{a,s} |a,s> P_{a,s}|psi>/sqrt(3).

It first prepares the axis uniformly, then coherently writes the
projective outcome. Private settings can be kept coherent while unused
by outsiders. At this boundary both labels are readable in orthogonal
subspaces. The head support is spanned by just four orthonormal vectors
u_0 = sum_{a,s}|a,s>/sqrt(6) and u_a=(|a,+>-|a,->)/sqrt(2).
The signal coefficients are precisely the four Kraus operators above.
At the next contact map u_j tensor |blank> to |head zero> tensor |j>
unitarily on head and a fresh counted cell, then use the same reader.
This works on arbitrary entangled returns. It fails if an earlier
record is independently copied or dephased. In that case the external
copy or its environment is a further resource. The proof never treats
irreversible erasure as a unitary.

Let V_t be this compression on cell t followed by the head reader,
with the compression omitted at phase zero. The fixed unitary

    W = sum_t |t+1 mod L><t| tensor V_t

returns the clock exactly, for all input states at phase zero, after
L contacts. The same cyclic construction works for the other bounds.
The clock resets, but the tape does not. Without renewed blanks there
is no unlimited independent repetition. To restore the private state
to its original pure blank, an initially pure sink must have dimension
at least 4^L by the Bell rank witness. This suffices if only the averaged
channel is retained, by compressing the final unused head and swapping
the support into the sink. For B independent blocks the corresponding
bound is 4^(LB) on the total discarded space. It assumes no reaccess
to outputs or their references and includes any reset apparatus.
"""

from itertools import product
from math import sqrt

import numpy as np


I = np.eye(2, dtype=complex)
PAULI = (np.array([[0, 1], [1, 0]], complex),
         np.array([[0, -1j], [1j, 0]], complex),
         np.diag([1., -1.]).astype(complex))
OMEGA = np.diag([.5, 1/6, 1/6, 1/6])


def close(a, b):
    assert np.max(abs(a-b)) < 2e-12


def kernel(v):
    x = np.empty((4, 4))
    x[0, 0] = .75
    x[0, 1:] = x[1:, 0] = 1.5*v
    x[1:, 1:] = np.eye(3)/4 + 7.5*(np.outer(v, v)-np.eye(3)/3)
    return x


def C(x):
    y = np.r_[1., x]
    return np.outer(y, y)/2


def probes():
    axes = np.vstack((np.eye(3), -np.eye(3)))
    cube = np.array(list(product((-1, 1), repeat=3)))/sqrt(3)
    rays = np.vstack((axes, cube))
    w = np.array([.4/6]*6+[.6/8]*8)
    kernels = np.array([kernel(x) for x in rays])
    close(np.max(abs(np.linalg.eigvalsh(kernels))), 3+3*sqrt(13)/4)
    rng = np.random.default_rng(293)
    for x in rng.normal(size=(16, 3)):
        x /= np.linalg.norm(x)
        f = (1+rays@x)**2/2
        close(w@f, 2/3)
        close(np.einsum('i,ijk->jk', w*f, kernels), C(x))

    for adaptive in (False, True):
        # A nonoptimal adaptive reader chooses a second axis from the
        # earlier axis AND answer. Its reference history weights are 1/12.
        F = np.zeros((14, 14))
        J = np.zeros((16, 16))
        for i, x in enumerate(axes):
            values = ((i+(i >= 3)) % 3,) if adaptive else range(3)
            for j in values:
                for y in (axes[j], -axes[j]):
                    weight = 1/(12*len(values))
                    F += weight*np.outer((1+rays@x)**2, (1+rays@y)**2)/4
                    J += weight*np.kron(C(x), C(y))
        rebuilt = sum(w[i]*w[j]*F[i, j]*np.kron(kernels[i], kernels[j])
                      for i, j in product(range(14), repeat=2))
        close(rebuilt, J)
        close(w@F@w, 4/9)
        if adaptive:
            assert F.min() < 4/9-1e-3
        else:
            close(F, 4/9)
            close(J, np.kron(OMEGA, OMEGA))
        print("Adaptive" if adaptive else "Pauli", "196 tests, min %.8f, mean %.8f"
              % (F.min(), w@F@w))


def reader():
    # Basis order is head axis, sign, then signal. Reflect the first
    # axis basis vector into the uniform superposition.
    x = np.array([1., 0, 0])-np.ones(3)/sqrt(3)
    prepare = np.eye(3)-2*np.outer(x, x)/(x@x)
    write = np.zeros((12, 12), complex)
    for a, sigma in enumerate(PAULI):
        write[4*a:4*a+4, 4*a:4*a+4] = (
            np.kron(I, (I+sigma)/2)+np.kron(PAULI[0], (I-sigma)/2))
    V = write@np.kron(prepare, np.eye(4))
    close(V.conj().T@V, np.eye(12))
    for a in range(6):
        close(V[2*a:2*a+2, :2], (I+(-1)**a*PAULI[a//2])/(2*sqrt(3)))
    return V


def compression():
    basis = np.zeros((6, 6))
    basis[0] = 1/sqrt(6)
    for a in range(3):
        basis[1+a, 2*a:2*a+2] = np.array([1., -1.])/sqrt(2)
    basis[4] = np.array([1, 1, -1, -1, 0, 0])/2
    basis[5] = np.array([1, 1, 1, 1, -2, -2])/sqrt(12)
    swap = np.arange(24).reshape(6, 4)
    swap[:4] = swap[:4].T.copy()
    unitary = np.kron(basis, np.eye(4))[swap.ravel()]
    close(unitary.T@unitary, np.eye(24))
    for j in range(4):
        close(unitary@np.kron(basis[j], np.eye(4)[0]), np.eye(24)[j])
    return unitary


def autonomy():
    # Two contacts. Exact full clock x head x cell x active qubit tick.
    v = reader()
    read = np.kron(v, np.eye(4)).reshape(6, 2, 4, 6, 2, 4)
    read = read.transpose(0, 2, 1, 3, 5, 4).reshape(48, 48)
    W = np.zeros((96, 96), complex)
    W[48:, :48] = read
    W[:48, 48:] = read@np.kron(compression(), I)
    close(W.conj().T@W, np.eye(96))
    # Each input basis column is propagated without any resets. Only
    # which arriving signal occupies the port changes between calls.
    X = np.zeros((2, 24, 2, 2, 4), complex)
    X[0, 0] = np.eye(4).reshape(2, 2, 4)
    for time in (0, 1):
        X = X.swapaxes(2, 2+time)
        X = (W@X.reshape(96, -1)).reshape(2, 24, 2, 2, 4)
        X = X.swapaxes(2, 2+time)
        close(X[time], 0.)
    K = X[0].reshape(6, 4, 4, 4)
    past = [I/sqrt(2)] + [s/sqrt(6) for s in PAULI]
    for a, t in product(range(6), range(4)):
        close(K[a, t], np.kron(past[t], v[2*a:2*a+2, :2]))
    # The controller reduced density on Bell input has the same nonzero
    # spectrum as the Choi matrix. Each readable head block has rank four.
    Y = K.reshape(24, 16)/2
    rho = Y@Y.conj().T
    spectrum = np.linalg.eigvalsh(rho)
    close(spectrum, np.sort(np.r_[np.zeros(8), np.diag(np.kron(OMEGA, OMEGA))]))
    ranks = [int(np.linalg.matrix_rank(Y[4*a:4*a+4], tol=1e-10)) for a in range(6)]
    assert ranks == [4]*6
    print("Same 96-dimensional tick twice, clock returned, rank %d, labeled ranks %s"
          % (np.count_nonzero(spectrum > 1e-10), ranks))


if __name__ == "__main__":
    probes()
    autonomy()
    print("Contacts   averaged   latest   full prechosen records   clock plus latest and port")
    for n in (1, 2, 3, 4, 8):
        print(f"{n:8} {4**n:10} {6*4**(n-1):8} {6**n:24} {2*n*6*4**(n-1):26}")
