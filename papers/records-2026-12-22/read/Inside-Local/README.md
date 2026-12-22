[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Local/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How far can an observer's action reach?

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Research in progress**

[Interactive experiments](../../collection/00-LOCAL.html) · [Combined Lean theorem](../../collection/Inside-Local/ReachLaw.lean#L45) · [Reproduction](Checks.md) · [Earlier chapter](../Inside-Reuse/README.md) · [Programme map](../../collection/00-EXPLORE.html)

A clock can keep ticking long after the motion it drives has run out of independent directions. Can those repeated ticks eventually send a message across any distance?

**There is a limit that waiting alone cannot overcome.** Start with a stable, uncorrelated reference state. Repeat one fixed unitary pulse. Each pulse can carry an influence at most $n$ links in either time direction. Prepare the two sides one at a time in that very apparatus. Count how many linearly independent states each preparation generates under repetition. Call the counts $r$ and $s$.

If Alice's choice can ever change a reading at Bob's end, the separation $d$ obeys

$$
\boxed{d\le n\left\lfloor (r+s)/2\right\rfloor.}
$$

Compare Bob prepared alone with the same Bob preparation plus Alice’s local input. Bob reads his own site after a chosen number of pulses, with no intervening controls. The counts belong to the evolving system with each preparation. A reader with a small memory can excite a large number of modes in the medium. A link is an allowed local step. There is no assumed metric in metres.

The counts can be certified by a finite sequence of complex return amplitudes. This gives a precise connection between **what comes back to a preparation** and **how far it could affect another observer**. The proof uses stationarity, locality in both directions, disjoint support and factorization of reference expectations. A finite memory limit alone would give no such statement.

## The most useful example

A seven-state cycle at each end can carry a perfect bit across seven links at pulse seven. Give the same cycles one extra link of separation and no permitted interaction completing those isolated motions can send that bit to the far end, however long it runs. [Try the loops](../../collection/00-LOCAL.html). The example attains the theorem for every equal cycle size in the abstract one-link update model.

In the [previous experiment](../Inside-Reuse/Travel.md), a real first amplitude and a saturated second return certify just two directions for each changing input. Adding the stable component of the receiver's superposition raises its count to at most three. The rounded half-sum is still two. The previous timing result required a signal by pulse two under the joint law. The [new theorem](../../collection/Inside-Local/FiniteRange.lean#L63) rules out **any later signal as well** at $d>2n$ if the two isolated readings remain exact, even without imposing the joint law.

## What happens to speed as a selection principle?

| Condition | Result | Evidence |
|---|---|---|
| Interactions unrestricted | Optimizing repeated speed under the specified spread budget selects a joint return for a positive nonzero first matrix. | [Previous optimization](../Inside-Reuse/Principle.md) |
| Two binary labs beyond $2n$, cost centered on the clean input | Every optimum gives independent rotations on the preparations. | [Analytical proof and stability](Centered.md) |
| Forward cost on the first two uses | The same conclusion holds for $d\ge4n$ in the binary case and in some closer devices. The general case $`2n<d<4n`$ remains open. | [Analytical proof](Speed.md) |
| Two adjacent tags with the specified order of gates | Calibration leaves one phase. Paying only for the isolated motion favours zero interaction. Requiring a message changes the choice. | [Cost and phase test](Interaction.md) |

**The common lesson is that selecting a clock and selecting an interaction are linked.** In this family a fastest joint update cannot simply be applied as a universal local rule at every separation. A theory that requires long-range influence has to make space for more independent modes, a longer elementary update, or a change in the other hypotheses. The selection result concerns the return on a prepared sector. The wider dynamics can differ.

## Three ways to get this wrong

1. **Correlations can precede communication.** A nine-layer circuit correlates the joint return across eleven links without carrying a local message. See the [counterexample](Shield.md).
2. **An almost exact reading can hide a slow channel.** In one eleven-link simulation the first reading is exact and the second misses by about eight ten-millionths. The last site receives the excitation with probability above 99.999999% at pulse 8,192. The [error calculation](Precision.md) bounds how soon it could happen. It also gives an estimate for two imperfect preparations at the same rounded distance threshold, with a penalty when the measured states are nearly dependent. Exact and finite-precision statements have different time horizons.
3. **A hidden memory can imitate classical uncertainty.** Under the controlled interaction in [the phase experiment](Interaction.md), a quantum memory and a phase drawn once at the start can agree on every accessible experiment. The experiment identifies a range of possible mechanisms.

## Follow the proof

1. [The input law](../../collection/One-Proof/InsideKernel/Law.lean#L107) assumes a composition with reversal, complex weights, multiplicative disjoint loops and positivity under finite exchanges. It is [equivalent to a finite trace representation](../../collection/One-Proof/InsideKernel/Law.lean#L257). Two such nonzero laws give the sizes used in the comparison.
2. [The calibrated architecture](../Inside-Reuse/Mirror.md) uses unequal dimensions to construct two modes for each specified finite nonempty graph. [SiteLaw](../../collection/Inside-Local/SiteLaw.lean#L51) checks the isolated readings of the joint apparatus and the consequence if those readings hold in a localized realization.
3. [The general distance theorem](Range.md) works for arbitrary qualifying finite pulses. It also stands on its own. [LagTest](../../collection/Inside-Local/LagTest.lean#L59) derives the bound from observable complex lags.
4. [ReachLaw.joint](../../collection/Inside-Local/ReachLaw.lean#L45) gathers the preceding results and the new implications in one theorem. It keeps the same dimension witnesses. Putting statements together does not equate the assumptions of one experiment with the deductions of another. The distance theorem does not need the exchange law once the finite unitary and support structure are given.

The 33 new Lean statements cover the algebraic reach and calibration claims. The speed bounds, interaction classification, sharp construction and robustness calculations are written arguments with separate computations. There are no hardware data in this chapter. [Checks and transcripts](Checks.md) distinguish the levels of verification.

## What would advance the programme most?

The graph here is supplied. A stronger physical derivation would infer which local operations and times are possible from records, then predict a withheld observation without selecting the interaction from that observation. The phase disk provides a concrete test. Calibrate the isolated amplitudes, fix a candidate interaction independently, and predict both receiver axes. A reproducible value outside its allowed region would defeat the model under those calibrations.

The work narrows admissible dynamics. It leaves the physical substrate, Hamiltonian, particle content, constants, emergence of spacetime and gravity, cosmological history, life and subjective experience open. The framework still needs a physical reason for the energy and time convention and independent empirical tests.
