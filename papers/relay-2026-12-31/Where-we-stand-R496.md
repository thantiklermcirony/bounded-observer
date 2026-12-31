# A reference can hide a small disturbance

**R496 · Daniel John Murray · 31 December 2026 · Local research edition**

[Try the short test](Draft-R496/Window.html) · [Read the study](Draft-R496/README.md) · [Check the proof scope](Draft-R496/Kernels.md)

Imagine a signal whose clock ticks twice per cycle. Can a borrowed reference give it a once-per-cycle component while returning almost unchanged? The answer depends on what “almost” means and what the apparatus is allowed to do.

For a finite quantum signal and reference, exact return rules out the new component under the stated time symmetry. Lai and Zhang also [proved that it disappears as the disturbance tends to zero](https://arxiv.org/pdf/2612.29838#page=19) for a fixed input signal and Hamiltonian. Their [discussion](https://arxiv.org/pdf/2612.29838#page=5) asks how fast it must disappear.

[The new estimate](Draft-R496/Uniform.md) supplies a power of the disturbance which works uniformly at fixed dimensions. The inputs may be mixed, the energy levels may vary and the output may be correlated. Even for two qubits the guaranteed power is so weak that it offers no useful laboratory tolerance.

There is a more immediate lesson about testing. A device can look almost perfectly symmetric throughout any fixed observation window and still produce the largest forbidden signal possible. [The counterexample](Draft-R496/Tolerance.md) shows precisely how slowing the clock hides the violation. The guarantee needs symmetry across all times or additional information to control what happens beyond the observation window.

This is a mathematical result within a quantum model. The ten checked Lean statements cover parts of the derivation. The remaining steps and the cited antecedent are identified in the study.
