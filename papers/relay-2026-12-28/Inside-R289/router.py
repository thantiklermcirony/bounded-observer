"""R289. The cost of a returned phase register.

Premises
--------
An actual reversible reader V is supplied. On a blank answer register
E, the answer-one projector Z obeys Z V E = V E P for a projector P.
The apparatus, including every disturbance needed to reverse V, remains
accessible. Apply V, then a relative phase exp(i alpha) on the joint
answer-one and control-one branch, then V^*. The blank returns and the
object gets I+(exp(i alpha)-1)P on control one only. No controlled V
and no undisturbed object after V are needed. For a conserved charge,
assume these ports are compatible with it and use degenerate auxiliary
levels. This premise does not follow from two overlap measurements.

The intermediate phase will use only reversible permutations and an
initially supplied M-position neutral state returned exactly, uncorrelated
with the object and the two bits. Precision and preparation are resources.
The result concerns this routing step. A special reader might itself
supply additional operations or prepare a nonclassical state.

Exact space
-----------
For one setting let q be the order of exp(i alpha), infinite for an
irrational multiple of 2 pi. For a finite menu let q be the least common
multiple of the orders, using the SAME returned state throughout.

   Permutation controlled by both bits together           M_min = q
   Each permutation sees at most one untouched bit       M_min = q     (q odd)
                                                          M_min = q+2   (q even)

The second line allows arbitrary many permutations of these M positions,
without additional mutable workspace. The controls are read-only. It
does not apply to a reversible circuit with a free conjunction ancilla.
The first bound permits a joint lookup. Both count positions, not bits.

Proof. For a setting write U_ac for the total permutation in the sector
with answer a and control c. If sigma is the returned state, exact action
on all coherences gives U_ac sigma U_00^* = exp(i alpha a c) sigma.
Then U_00 sigma U_00^*=sigma, so V_ac=U_ac U_00^* acts by the specified
scalar on the support of sigma. Products and inverses of the V_11 over
the menu must realize a primitive q-th root there. A permutation has
only roots of unity as eigenvalues, and a primitive q-th root needs a
cycle of length divisible by q. Hence M>=q. The bound is attained by
conditional shifts by p for angles 2 pi p/q on the state

   gamma = sum_{j=0}^{q-1} exp(-2 pi i j/q) |j> / sqrt(q).

Every nonzero amplitude in a primitive eigenvector belongs to such a
cycle. For a mixed exact register the projector onto that eigenspace
has diagonal entries at most 1/q, one Fourier mode per contributing
cycle. Thus trace distance to any diagonal state is at least 1-1/q.
The bound is attained by gamma versus the uniform diagonal on its cycle.
Classical randomization alone cannot supply a nontrivial exact phase.
Real gates, permutations and real initial amplitudes alone cannot make
a primitive eigenstate of order above two in this basis.

With one-bit controls the product of the four permutation signs is +1.
Each gate appears in either two or four of the sectors. For q even and
M=q or q+1 the primitive eigenvector has q distinct nonzero entries and
at most one zero. Its permutation stabilizer is trivial. Thus V_01 and
V_10 are identities for every setting. V_11 must always be even. Their
product giving the primitive root would have to be a single q-cycle
with at most one spare position, an odd permutation. This is impossible.

Construction. On q positions set A(j)=-j and B(j)=-j-p modulo q.
Both are involutions. For q odd they each have one fixed point.
For q even and p even both have two fixed points. For q even and p odd
only A has two, so exchange the two spare positions in A and fix both
in B. Otherwise leave any spares fixed. Now A and B have the same cycle
type. Choose T matching their cycles, so B=T A T^-1. Perform

   A^a T^c A^a T^(-c)                         (rightmost first).

This is identity unless a=c=1, when it shifts the active cycle by p.
The spares can be occupied during the sequence. They return empty.
For q=2 a single control and an answer jointly need four positions
in this restricted model, versus two with joint control.

Physical accounting
-------------------
Use one particle in M degenerate orbitals. A permutation costs at most
M-1 transpositions. For an active control occupation n, a transposition
of orbitals x,y is generated in unit time by

   (pi/2) n (n_x+n_y - c_x^* c_y - c_y^* c_x).

On one particle this is exactly the conditional swap, including its sign.
It has only one- and two-body terms. Four conditional permutations suffice.
This version assumes an ordered and timed pulse schedule.

Alternatively price a static four-step clock explicitly. Give the same
particle five layers of M orbitals each. In each forward link use the
controlled permutation F_j=(1-n_j)I+n_j T_j as the hopping matrix, with
T_j the appropriate programmed permutation. In units hbar=1 take

   H = (pi/(2 tau)) sum_{j=0}^3 sqrt((j+1)(4-j))
          ( |j+1><j| tensor F_j + adjoint ).

This still uses at most two-body interactions. Conjugating by cumulative
products in the layers leaves the symmetric four-qubit restriction of
(pi/(2 tau)) sum X_i. Its transfer at tau is exact with phase (-i)^4=1.
An endpoint timing error dt costs at most 2 pi |dt|/tau in operator
norm. The logical phase state returns at layer four. The clock particle
can traverse backwards to implement the inverse, or one must route it
back to layer zero. This clock is not silently counted as M orbitals.
Selection of the program, port V and its inverse, input preparation,
timed handoff and final readout are still supplied.

Approximation and calibration
-----------------------------
The exact menu on one returned state is contained in a cyclic group.
For M positions its maximum order Q is M with joint controls and the
largest odd integer <=M with single controls. The full Q-grid therefore
gives the sharp worst-angle rounding radius pi/Q for this exact-return
model. A circle with Q distinct points must have a gap at least 2 pi/Q.
For angle error delta in [-pi,pi], the maximum output trace distance
including any retained reference is |sin(delta/2)|. The overlap on a
pure input is a convex combination of 1 and exp(i delta), minimized in
modulus at equal weights. Rounding n programmed gates thus costs at most
n sin(pi/(2Q)) in final outcome probability by successive replacement.
This bound is for the same prepared history. If a protocol selects its
input or calibration promise anew after tuning, verify that promise too.

If the initial state has population f on gamma and all complete programs
preserve its ray, its initial imperfection costs at most 1-f on external
outcomes even over repeated or classically selected uses. The orthogonal
subspace stays orthogonal, so tracing the register removes cross terms.
This does not give independent per-use errors or exact return of a faulty
state. For a pure approximation to gamma the joint output including the
register is within sqrt(1-f) of ideal by contractivity.

For an imperfect port with its actual inverse still available, on an
input x let p=||Z V E (I-P)x||^2 + ||(I-Z)V E P x||^2. The norm of
the controlled-on branch error after uncomputation is exactly
2 |sin(alpha/2)| sqrt(p). The two mismatches lie in orthogonal outputs.
An inverse error of operator norm kappa costs at most kappa more.
An average mismatch on unrelated inputs cannot bound a worst-case gate.
"""

from itertools import permutations, product
from math import pi, sin

import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=3e-12)


def parts(perm):
    fixed = [i for i, j in enumerate(perm) if i == j]
    pairs = [(i, j) for i, j in enumerate(perm) if i < j]
    assert all(perm[j] == i for i, j in pairs)
    return fixed + [v for pair in pairs for v in pair]


def schedule(q, p):
    n = q+2 if q % 2 == 0 else q
    a = np.arange(n)
    b = a.copy()
    a[:q] = -a[:q] % q
    b[:q] = (-b[:q]-p) % q
    if q % 2 == 0 and p % 2:
        a[q:] = a[q:][::-1]
    t = np.empty(n, dtype=int)
    t[parts(a)] = parts(b)
    assert np.array_equal(t[a[np.argsort(t)]], b)
    gamma = np.zeros(n, dtype=complex)
    gamma[:q] = np.exp(-2j*pi*np.arange(q)/q)/np.sqrt(q)
    return gamma, ((1, np.argsort(t)), (0, a), (1, t), (0, a))


def route(gamma, gates, bits):
    perm = np.arange(len(gamma))
    for wire, step in gates:
        if bits[wire]:
            perm = step[perm]
    return np.eye(len(gamma))[:, perm]


def clock(q, p):
    gamma, links = schedule(q, p)
    n = len(gamma)
    for bits in product(range(2), repeat=2):
        h = np.zeros((5*n, 5*n))
        for j, (wire, perm) in enumerate(links):
            mat = np.eye(n)[:, perm] if bits[wire] else np.eye(n)
            h[(j+1)*n:(j+2)*n, j*n:(j+1)*n] = pi/2*np.sqrt((j+1)*(4-j))*mat
        vals, basis = np.linalg.eigh(h+h.T)
        end = (basis*np.exp(-1j*vals)) @ basis[:n].T
        close(end[:-n], 0)
        close(end[-n:], route(gamma, links, bits))


def port(q, p, rng):
    # Full blank-answer test, including a disturbance after recording.
    n = 5
    def random_unitary():
        return np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))[0]
    basis = random_unitary()
    proj = basis[:, :2] @ basis[:, :2].conj().T
    eye = np.eye(n)
    zero = np.zeros_like(eye)
    v = np.block([[random_unitary(), zero], [zero, random_unitary()]])
    v = v @ np.block([[eye-proj, proj], [proj, eye-proj]])
    blank = np.vstack((eye, zero))
    gamma, gates = schedule(q, p)
    phase = np.exp(2j*pi*p/q)
    for control in (0, 1):
        states = v @ blank
        joint = np.vstack([np.kron(states[a*n:(a+1)*n],
                                   (route(gamma, gates, (a, control)) @ gamma)[:, None])
                           for a in (0, 1)])
        back = np.kron(v.conj().T, np.eye(len(gamma))) @ joint
        target = blank @ (eye + control*(phase-1)*proj)
        close(back, np.kron(target, gamma[:, None]))
    # Mismatch with a different intended P and exact inverse for V.
    other = random_unitary()[:, :2]
    intended = other @ other.conj().T
    x = random_unitary()[:, 0]
    miss = np.linalg.norm((v @ blank @ (eye-intended) @ x)[n:])**2
    miss += np.linalg.norm((v @ blank @ intended @ x)[:n])**2
    actual = v.conj().T @ np.diag([1]*n+[phase]*n) @ v @ blank @ x
    goal = blank @ (eye + (phase-1)*intended) @ x
    close(np.linalg.norm(actual-goal), abs(phase-1)*np.sqrt(miss))


def even_orders(n):
    # Every two-permutation commutator is even. Enumerate possible cycle
    # lengths of even permutations as an independent small-size check.
    got = set()
    for perm in permutations(range(n)):
        live = set(range(n))
        lengths = []
        while live:
            j = next(iter(live))
            r = 0
            while j in live:
                live.remove(j)
                j = perm[j]
                r += 1
            lengths.append(r)
        if (n-len(lengths)) % 2 == 0:
            got.update(lengths)
    assert got == {q for q in range(1, n+1) if q % 2 or q+2 <= n}


def reuse(q, rng):
    gamma = schedule(q, 1)[0]
    # A coherent preparation error, with support even on the spare modes.
    v = rng.normal(size=len(gamma))+1j*rng.normal(size=len(gamma))
    v -= gamma*np.vdot(gamma, v)
    faulty = np.sqrt(0.98)*gamma + np.sqrt(0.02)*v/np.linalg.norm(v)
    actual = np.stack((faulty, faulty))/np.sqrt(2)
    ideal = np.ones(2, complex)/np.sqrt(2)
    for tick in range(24):
        p = (3*tick+1) % q
        _, gates = schedule(q, p)
        actual[1] = route(gamma, gates, (1, 1)) @ actual[1]
        ideal[1] *= np.exp(2j*pi*p/q)
        rotate = np.linalg.qr(rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2)))[0]
        actual, ideal = rotate @ actual, rotate @ ideal
        diff = actual @ actual.conj().T - np.outer(ideal, ideal.conj())
        assert np.linalg.eigvalsh(diff)[-1] <= 0.02 + 3e-12


if __name__ == "__main__":
    rng = np.random.default_rng(289)
    count = 0
    for order in range(1, 33):
        for number in range(order):
            ref, program = schedule(order, number)
            for labels in product(range(2), repeat=2):
                m = route(ref, program, labels)
                close(m @ ref, np.exp(2j*pi*number*labels[0]*labels[1]/order)*ref)
                if labels != (1, 1):
                    close(m, np.eye(len(ref)))
                count += 1
    for size in range(1, 9):
        even_orders(size)
    for order, number in ((2, 1), (3, 1), (4, 3), (6, 2), (7, 4), (10, 7)):
        clock(order, number)
        port(order, number, rng)
        reuse(order, rng)
    print(count, "routing sectors. All settings through denominator 32 passed.")
    print("Even cycle check up to 8 positions, 24 clock transfers and 6 port tests passed.")
    print("Six faulty registers used 24 times each, external error stayed within 0.02.")
    print(" q   joint   one-bit   clock modes    worst single-use error on q-grid")
    for order in (2, 3, 4, 8, 15, 16, 255, 256):
        positions = order + 2*int(order % 2 == 0)
        print(f"{order:3} {order:7} {positions:9} {5*positions:13} {sin(pi/(2*order)):20.9f}")
