"""R279. Exactly four pair phases for a coherent Bell pointer in a
modular dual-rail circuit. Temporary excursions out of the rails are
allowed inside each elementary gate.

Scope
-----
Two signal qubits and two pointer qubits use one fermion per dual rail.
The output is the pure isometry V = sum_i |Bell_i><Bell_i| tensor |i>,
where i is encoded in two bits. The input can be entangled with a reference.
Extra logical wires begin in product states. Allow arbitrary local qubit
operations, relabelings, classical controls and elementary logical unitary
gates on any number of wires. Each elementary gate returns the entire
rail code unitarily to a rail code, possibly in different modes. Inside
such a gate allow arbitrary passive fermionic rotations, temporary Slater
ancillas, single-mode occupation readings with classical feed-forward
and at most one pair phase exp(i theta n_f n_g) on orthogonal modes.

This includes circuits with all intermediate gates acting within the code
and also passive changes of encoding around a phase. The full-code condition
is substantive. An unrestricted circuit with several phases and no
intermediate logical interface need not factor into these gates.

Step 1. One phase per logical gate implies at most two-qubit action
-----------------------------------------------------------------
For any product of logical inputs the initial state is a determinant.
Before the sole phase each refined free branch remains a determinant.
Of its N occupied orbitals, at least N-2 can be chosen orthogonal to f,g.
They remain certainly occupied after the phase. The property of having
at least N-2 certain orbitals survives every refined free operation.
Passive rotations rotate those orbitals. Adding a determinant increases
the certain count by the number added. For an occupation projection,
retain the common occupied orbitals orthogonal to the measured mode.
At worst this loses one. An occupied result replaces it with the measured
orbital, or reduces N by one if the particle is removed. For an empty
result project the entire wedge onto the orthogonal complement. Each
certain orbital is projected too, and these images remain independent
whenever the resulting branch is nonzero. Refine unused outputs in an
occupation basis. A unitary logical channel has only proportional Kraus
maps, so the nonzero refined results yield its specified output.

In a rail code the one-particle covariance is block diagonal with each
block the corresponding one-qubit reduced state (up to convention). A
unit occupation eigenvalue means that qubit is pure. Thus at most two
output qubits can have mixed marginals on any product input. In fact
the same two suffice simultaneously. For each marginal its determinant
is real analytic on the connected manifold of normalized product inputs.
If nonzero anywhere it is nonzero on an open dense set. Three such sets
would have a common point. With no phase, all outputs are pure factors.

To see why each always-pure output factors as a local gate, vary just one
input over its full two-dimensional space, fixing the rest to a product.
The image is a two-dimensional subspace of product vectors across this
output versus the rest. It has either a fixed output or a fixed rest,
since a sum of two products with both factors independent has rank two.
These alternatives cannot switch as the other inputs vary continuously.
For example the output on a maximally mixed varied qubit is pure in the
first case and I/2 in the second. Some input must vary the output, else
surjectivity fails. For that input the unitary acts as

    a tensor w  ->  U_w a tensor h_w

for every normalized product w on the other wires. Preservation of inner
products gives U_w^* U_z <h_w,h_z> = <w,z> I. Connecting via nonorthogonal
product vectors makes U_w independent of w up to phase. Absorb the phase
into h_w and use linearity on a product basis. This splits off the output
as one local unitary up to permutation. Iterate. Each paid gate therefore
costs at most one ordinary two-qubit interaction in a logical description.

Step 2. Three arbitrary two-qubit interactions are insufficient
---------------------------------------------------------------
Feed in two independent maximally entangled reference pairs. The resulting
six-qubit ket is

    (1/2) sum_i |Bell_i^*>_R |Bell_i>_signals |i>_pointer .

Every two-qubit marginal is I/4, by the Bell marginals and orthogonality.
On any triple the density rho has identity and only weight-three Pauli
terms. Spin flip (Y tensor Y tensor Y) rho* (Y tensor Y tensor Y), using
entrywise conjugation here, reverses all weight-three terms. Thus rho
plus its spin flip equals I/4. Positivity bounds every eigenvalue by 1/4.
Every split of two or three qubits from the rest has Schmidt rank at least
four, and single qubits have rank two. In particular the ket has no
nontrivial product cut.

Fix any nonzero refined classical branch, contracting unused outputs
against product bras. Exact coherent output forces the same pure ket.
Absorb all one-wire maps into a network of k two-qubit interaction nodes.
Its six open legs are the two inputs paired with references and the four
outputs. A bypass with no interaction would factor off a state, so all
six must attach to one connected component. Drop disconnected scalars.
Each internal qubit wire uses one outgoing port. The four outputs already
use four, so connectivity demands k-1 <= 2k-4. At k=3 equality forces a
three-node path. The middle node can carry at most two open legs, so
some leaf has two or three. Cutting its only internal wire gives Schmidt
rank at most two, impossible. Fixed-branch classical choices do not add
quantum bonds. The argument even allows arbitrary two-qubit gates.

Step 3. Four suffice
--------------------
Undo Bell preparation, copy each bit to a blank pointer, and redo the
preparation. Each controlled X uses one pi pair phase conjugated by local
Hadamards. Local changes of Bell frame are free. The result applies to
all R278 settings. It requires a coherent two-qubit pointer. A retained
classical outcome permits destructive bit readout between undo and redo,
removing both coherent copy interactions.
"""
from itertools import combinations
import os
for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=0, atol=2.e-12)


def unitary(n, rng):
    return np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))[0]


def coherent(rng):
    H = np.array([[1., 1.], [1., -1.]])/np.sqrt(2)
    Y = np.array([[0., -1j], [1j, 0.]])
    flip = np.kron(Y, np.kron(Y, Y))
    cx = np.eye(4)[[0, 1, 3, 2]]
    bell = cx@np.kron(H, np.eye(2))
    copy0 = np.eye(16)[[i ^ ((i & 8) >> 2) for i in range(16)]]
    copy1 = np.eye(16)[[i ^ ((i & 4) >> 2) for i in range(16)]]
    for k in range(16):
        U = bell if k == 0 else np.kron(unitary(2, rng), unitary(2, rng))@bell
        V = sum(np.kron(np.outer(b, b.conj()), np.eye(4)[:, j:j+1])
                for j, b in enumerate(U.T))
        prep = np.kron(U, np.eye(4))
        close(V, (prep@copy1@copy0@prep.conj().T)[:, ::4])
        state = V.T.reshape((2,)*6)/2
        for count in (2, 3):
            for subset in combinations(range(6), count):
                perm = list(subset)+[i for i in range(6) if i not in subset]
                A = state.transpose(perm).reshape(2**count, -1)
                rho = A@A.conj().T
                if count == 2:
                    close(rho, np.eye(4)/4)
                else:
                    close(rho+flip@rho.conj()@flip, np.eye(8)/4)
                assert np.linalg.matrix_rank(A, tol=1.e-10) >= 4
    print("16 Bell frames. Four-gate amplitudes, 240 pair and 320 triple reductions passed.")


def orbitals(rng):
    # One phase, then arbitrary mode mixing, then two measurements.
    rows = list(combinations(range(8), 4))
    reduced = list(combinations(range(8), 3))
    labels = np.array(rows)
    destroy = np.zeros((8, len(reduced), len(rows)))
    for j, group in enumerate(rows):
        for r, mode in enumerate(group):
            destroy[mode, reduced.index(group[:r]+group[r+1:]), j] = (-1)**r
    for _ in range(24):
        occupied = unitary(8, rng)[:, :4]
        state = np.linalg.det(occupied[labels])
        angle = rng.uniform(0., 2*np.pi)
        state *= np.exp(1j*angle*np.array([0 in g and 1 in g for g in rows]))
        U = unitary(8, rng)
        state = np.linalg.det(U[labels[:, None, :, None],
                                labels[None, :, None, :]])@state
        for result in range(4):
            keep = [int(2 in g)+2*int(4 in g) == result for g in rows]
            z = state*keep
            v = destroy@(z/np.linalg.norm(z))
            close(np.linalg.eigvalsh(v@v.conj().T)[-2:], np.ones(2))
    print("96 projected branches retained at least two certain orbitals out of four.")


if __name__ == "__main__":
    rng = np.random.default_rng(27931)
    coherent(rng)
    orbitals(rng)
