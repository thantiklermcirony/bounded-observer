# Eight questions checked separately from their solutions

**Daniel John Murray · R484 · Local verification record · 31 December 2026**

[Specification](Questions.in) · [Target list](comparator.json) · [Replay](compare.py) · [Main paper](Main.md) · [Previous comparison](../Draft-R483/Kernels.md)

The [anonymous Langlands project](../Draft-R483/Langlands.md) offered a useful way to separate what was asked from what was proved. This is a second local exercise inspired by [Andrew Sutherland's verification record](https://math.mit.edu/~drew/gln/). These questions were transcribed from this study's own declarations. They are retrospective specifications. The eight targets form a subset of the 24 R484 theorem statements.

| Target | Precise scope |
|---|---|
| [Gate484.two](Gate.lean) | Starting with identity on two copies of the same sector, two signs and an unnormalized sweep leave the multiplicity times identity after discarding one copy. |
| [Gate484.three](Gate.lean) | Three signs and two unnormalized sweeps instead leave identity. |
| [Filter484.project](Filter.lean) | Given the invariant maps, a fixed vector, a vector in the image of the other summand, and the nonzero normalization, the polynomial returns the fixed vector. |
| [Label484.unique](Label.lean) | The real tag separates pairs of natural sizes in the specified range. |
| [Label484.histogram](Label.lean) | On a specified finite set of distinct real values, equal power sums weighted by two weight functions through degree one less than the size force equal weights. |
| [Barrier484.capacity](Barrier.lean) | The sector sum is positive exactly when a multiplicity reaches the threshold. |
| [Ledger484.measured](Ledger.lean) | Random-block iteration, with the sector response functions given, has the stated moments. |
| [Ledger484.decision](Ledger.lean) | The normalized iterative threshold test with those inputs is positive exactly when a multiplicity reaches the requested size. |

## Results and a rejected comparison

Lean compiled all five modules with warnings as errors. Every theorem reported only the standard axioms propext, Classical.choice and Quot.sound. The separate specification imports Mathlib and supplies its own definitions. Each marker is replaced with a placeholder **only in the temporary question module**. The compiled solution never imports that module. The replay exports the named statements and their dependencies twice, then checks both exports against one another.

An initial comparison failed on the definition used by Ledger484.measured. Inspecting the elaborated terms showed that the two modules had reused different generated names for the proof supporting the real numeral 2. The ordinary source builds had both passed. We gave the recurrence explicitly using Nat.rec and wrote the offset as $1+1$ in both places. The algebraic recurrence and the requested threshold are unchanged. The exports are now reproducible in the pinned environment.

* **con-leche** in verified comparison mode accepted all eight targets.
* **con-ron** in verified comparison mode accepted all eight targets.
* **Negative control.** Changing the last threshold from $j+1$ to $j+2$ only in the question caused con-leche to reject Ledger484.decision. A sector of multiplicity exactly $j+1$ distinguishes these conditions.

These are separate programs on one local machine with a common toolchain. The checks give no independent human assessment. In particular they leave the implementation of the experimental model, the reduction to central components, the Newton reconstruction, the channel extension, the Bell experiment, the clock bounds and complete device identification as written arguments. No claim of physical closure follows from the theorem count.
