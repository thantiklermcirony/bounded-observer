# A finite clock, a continuous set of controls, and a message

**Daniel John Murray · Bounded Observer R522 · 31 December 2026 · Local research draft**  
AI-assisted research for review. [Proof inventory](Kernels.md) · [Testing plan](Trial.md)

## The result in one paragraph

Earlier comparison tests can identify a two-level factor with twelve available reversible transformations and a partner that they leave untouched. Now give the instrument one additional operation. Three identical repetitions must produce one tick of its original three-step clock on **every state**, including the partner. In four levels this forces access, in the limit of increasingly long words, to every rotation of the first factor with the second restored. The extra operation can couple the two parts. With three partner levels instead of two, an internal counter can reproduce the full tick identity while having only finitely many transformations. More generally the exact minimum partner dimension for a wholly finite implementation is the largest power of three dividing the number of subdivisions.

[Main theorem](Root.md) · [The hidden counter and explicit words](Witness.md) · [An imperfect-clock guarantee](Margin.md)

## A clock that keeps subdividing

There is a second, independent issue. Even perfect nested refinements need not be the samples of a single continuous motion. [When smaller ticks give a continuous motion](Flow.md) proves a sharp return threshold. In four levels the finer ticks come from one fixed generator exactly when the mean same-state return stays strictly above 70% at every sufficiently fine level. No finite prefix can certify the infinite tail. On the continuous branch, the difference between the two largest control groups persists even while its single-step pair signal falls roughly ninefold per refinement.

## Why a reader might care

It is tempting to assume that a finite collection of records can justify only a finite list of operations unless continuous motion is already supplied. Here a **finite composition law** and a **bound on hidden capacity** do the work. The topology of the calibrated matrix space is still present, and closure is an approximation statement. No continuous time parameter or infinitesimal control is supplied.

This changes the question of how two observers can agree without sharing axes. If the unknown action on the carriers can be any word in the generated operations, an exact reading that survives all those words must survive their closure. We can ask which relationships remain when the readers cannot identify the action or even the order of the carriers.

| Carrier question | Conditional answer |
|---|---|
| [What can act on all four levels?](Closure.md) | The connected groups in the odd-power model have dimensions 3, 6, 10 or 15. The two largest both reach every pure state. |
| [Can another observer distinguish the two largest?](Two.md) | Two four-level carriers experiencing a common unknown action can carry three perfect messages in the symplectic case and two in the full unitary case. |
| [What if the link carries just the active qubits?](Packets.md) | The number of error-free messages survives arbitrary reordering and admits a sharp formula with known loss and corruption budgets. |
| [Who prepares the message?](Source.md) | A restricted invariant writer can use two flying qubits and one retained qubit. Its local state returns, while correlations record the cost. |
| [Who supplies the packet boundaries?](Arrival.md) | Exclusive possession of a conserved batch can replace a shared clock. A separate ordered-stream model uses physical pilots and gives explicit acquisition costs. |

## How the parts fit

R519 identifies a division under strong comparison and clock laws. R520 quantifies certain imperfect returns and the cost of verifying transmission under a stable context. R521 separates establishing stable settings, discovering which labels two readers can recover, and learning a dictionary. R522 identifies an operational change that forces a continuous control closure. It gives ways to carry a dictionary through a specified uncertain link. For an explicit protocol and its assumptions read [Trial](Trial.md).

A qubit code and a two-carrier code on the full four-level system have different contracts. The qubit formula applies when the active factor is delivered as a collective qubit rotation, possibly with the partner isolated. A general entangling operation on all four levels need not do this. The full-carrier result handles the two specified larger groups. None of these protocols grants free entanglement, shared calibration, a guaranteed absence of leakage or a common action at different times.

The central unresolved physical question is why one and the same local device could maintain these calibrated returns, refine its clock, identify a common carrier and exchange a reliable record while paying for its own preparation and reset. Internal qubit rotations provide no derivation of three spatial dimensions or gravitational dynamics. No priority, laboratory validation or theory of everything is claimed.
