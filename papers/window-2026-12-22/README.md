# Can a memory tell what wrote it?

**Daniel John Murray · Bounded Observer · R15 · 22 December 2026 · Working paper**

[Open the interactive test](index.html) · [Read the nine-page paper](Which-law.pdf) · [See the experiment](Trial.md) · [Inspect all 72 Lean statements](Checks.md) · [Read the combined theorem](WindowLaw.lean#L75)

Three machines can copy a bit and reset on the same schedule. Looking at the completed copy cannot tell you which mechanism did the work. Change the initial state, wait **one third of a tick**, and look for all three signs to flip.

| Model or control | Chance of all three minus signs | Why it matters |
|---|---:|---|
| Direct writer from [R13](https://github.com/thantiklermcirony/bounded-observer/tree/96ec35beb45ce45d06a6e10cb73a6d289471be88/papers/records-2026-12-22/collection/Inside-Relay) | 18.75% | A specific prediction |
| Either of R13’s two pair writers | 0% | The clock keeps its sign |
| Any fixed one- and two-qubit Hamiltonian at the stated width | At most 6.25% | A class of alternatives is excluded above this line |
| Wider pair control, 1.371678 times the width | 18.75% | Calibration is essential |

These are model probabilities under a fixed split into qubits, coherent preparation, isolated dynamics and a known bound on the full energy range. The wider control only imitates the new reading. It need not copy a bit. No hardware data have been collected.

## Follow the argument

1. **Detect a direct step.** Pages 2–3 give a sharp speed bound from the missing matrix element between the input and output. Page 3 maximizes the gap by choosing the observation time. The [three-port inequality](PortLimit.lean#L64) and [comparison](ThirdTick.lean#L51) are formalized.
2. **Test a boundary from the inside.** Page 4 uses complex two-time measurements in a lab. [Two exact returns](TwoWaits.lean#L57) with an irrational ratio of waits settle factorization at every time under continuous group evolution and a faithful state. Near-returns can be misleading. Page 5 replaces two times with an average over a window for stationary states.
3. **Ask which regions interact.** Page 6 shows how seven cuts yield the total squared strength of terms spanning four regions at the maximally mixed state. No assumed coordinate distance enters the calculation. A specified tensor decomposition still enters.
4. **Return to the starting law.** Page 7 connects [R14](https://github.com/thantiklermcirony/bounded-observer/tree/96ec35beb45ce45d06a6e10cb73a6d289471be88/papers/witness-2026-12-22) to a [short-wait test](WindowRead.lean#L56). Under the stated thermal conditions, zero score predicts that a reading can only rotate by a single phase. It cannot acquire a new difference between initially agreeing inputs.
5. **Find the limit.** Pages 8–9 give two different Hamiltonians that write and protect the same record, and prove which part of the dynamics can be uniquely inferred from all complex local history moments. The counterexample preserves every local history in equilibrium, even with adaptive interventions. The additional writing trials allow preparation of the exterior sign.

## What this establishes

[WindowLaw.one](WindowLaw.lean#L75) keeps the earlier return-law result and its assumptions intact. Its [report](WindowLaw.lean#L69) combines two general matrix results with a conditional inference inside the reconstructed representation. The general tests need their own physical preparations, timing and access. Putting these statements in one theorem does not establish that the return law chooses those inputs.

The finite theory now has a specific way to distinguish some interactions and a proof of why other distinctions are inaccessible. Selection of the physical mark, the operational boundaries and the actual dynamics remains open. This test alone cannot establish the origin of our particle spectrum, gravity, life or subjective experience.

See [Checks.md](Checks.md) for the exact division between written arguments, computer proofs and numerical illustrations. The [manuscript](Paper.tex), [print builder](print_paper.py), [numerical readout](trial.txt), [boundary checks](echo.txt) and [checksums](SHA256SUMS.txt) are included. The [previous research edition](https://github.com/thantiklermcirony/bounded-observer/tree/96ec35beb45ce45d06a6e10cb73a6d289471be88) is pinned separately.
